#!/usr/bin/env python3
"""Technical video QA using ffprobe and ffmpeg; no AI/API calls."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, capture_output=True, text=True, check=False)


def parse_rate(value: str | None) -> float | None:
    if not value or value in {"0/0", "N/A"}:
        return None
    try:
        numerator, denominator = value.split("/", 1)
        denominator_value = float(denominator)
        return float(numerator) / denominator_value if denominator_value else None
    except (ValueError, ZeroDivisionError):
        try:
            return float(value)
        except ValueError:
            return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--video", required=True, help="Path to the video file")
    parser.add_argument("--output-dir", default="video-qa-report")
    parser.add_argument("--reference-json", help="Optional JSON acceptance thresholds")
    parser.add_argument("--max-size-mb", type=float, default=200.0)
    args = parser.parse_args()

    video = Path(args.video).resolve()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    warnings: list[str] = []

    for binary in ("ffprobe", "ffmpeg"):
        if shutil.which(binary) is None:
            print(f"ERROR: required executable not found: {binary}", file=sys.stderr)
            return 2

    if not video.is_file():
        print(f"ERROR: video file does not exist: {video}", file=sys.stderr)
        return 2
    size_bytes = video.stat().st_size
    if size_bytes == 0:
        print("ERROR: video file is empty.", file=sys.stderr)
        return 2
    if size_bytes > args.max_size_mb * 1024 * 1024:
        print(f"ERROR: file exceeds size limit ({args.max_size_mb:g} MB).", file=sys.stderr)
        return 2

    probe = run([
        "ffprobe", "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(video),
    ])
    if probe.returncode != 0:
        print(f"ERROR: ffprobe failed: {probe.stderr.strip()}", file=sys.stderr)
        return 2
    try:
        metadata: dict[str, Any] = json.loads(probe.stdout)
    except json.JSONDecodeError as exc:
        print(f"ERROR: ffprobe returned invalid JSON: {exc}", file=sys.stderr)
        return 2

    streams = metadata.get("streams", [])
    video_streams = [stream for stream in streams if stream.get("codec_type") == "video"]
    audio_streams = [stream for stream in streams if stream.get("codec_type") == "audio"]
    if not video_streams:
        errors.append("No video stream was found.")
        video_stream: dict[str, Any] = {}
    else:
        video_stream = video_streams[0]
    duration_raw = metadata.get("format", {}).get("duration")
    try:
        duration = float(duration_raw)
    except (TypeError, ValueError):
        duration = 0.0
    if duration <= 0:
        errors.append("Duration is missing or not positive.")

    width = video_stream.get("width")
    height = video_stream.get("height")
    frame_rate = parse_rate(video_stream.get("avg_frame_rate") or video_stream.get("r_frame_rate"))
    codec = video_stream.get("codec_name")
    audio_codec = audio_streams[0].get("codec_name") if audio_streams else None
    if width and height and (width < 320 or height < 240):
        warnings.append(f"Low frame dimensions: {width}x{height}.")
    if not audio_streams:
        warnings.append("No audio stream detected.")

    # Detectors report candidates for review. They are not definitive judgements.
    filters = "blackdetect=d=0.10:pix_th=0.10,freezedetect=n=-60dB:d=1.0"
    scan = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(video),
        "-vf", filters, "-an", "-f", "null", "-",
    ])
    scan_text = scan.stderr
    black_events = re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)", scan_text)
    freeze_events = re.findall(r"freeze_start:([0-9.]+)", scan_text)
    freeze_end_events = re.findall(r"freeze_end:([0-9.]+)", scan_text)
    if scan.returncode != 0:
        warnings.append("FFmpeg scan returned a non-zero status; inspect the log before trusting detector results.")
    if black_events:
        warnings.append(f"Potential black-frame intervals detected: {len(black_events)}.")
    if freeze_events:
        warnings.append(f"Potential freeze-frame starts detected: {len(freeze_events)}.")

    reference: dict[str, Any] = {}
    if args.reference_json:
        try:
            reference = json.loads(Path(args.reference_json).read_text(encoding="utf-8"))
            if not isinstance(reference, dict):
                raise ValueError("reference JSON must contain an object")
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            errors.append(f"Could not read reference JSON: {exc}")
    if reference:
        checks = [
            ("min_duration_seconds", duration, lambda actual, target: actual >= target, "duration is below minimum"),
            ("max_duration_seconds", duration, lambda actual, target: actual <= target, "duration exceeds maximum"),
            ("min_width", width, lambda actual, target: actual is not None and actual >= target, "width is below minimum"),
            ("min_height", height, lambda actual, target: actual is not None and actual >= target, "height is below minimum"),
        ]
        for key, actual, predicate, message in checks:
            if key in reference and not predicate(actual, reference[key]):
                errors.append(f"Reference check failed: {message} ({key}={reference[key]!r}, actual={actual!r}).")
        if reference.get("audio_required") is True and not audio_streams:
            errors.append("Reference check failed: audio stream is required.")
        if reference.get("audio_required") is False and audio_streams:
            warnings.append("Reference note: audio was present but was not required.")
        expected_codec = reference.get("expected_video_codec")
        if expected_codec and codec != expected_codec:
            errors.append(f"Reference check failed: expected video codec {expected_codec!r}, got {codec!r}.")

    status = "FAIL" if errors else ("REVIEW" if warnings else "PASS")
    report = {
        "status": status,
        "video_file": video.name,
        "file_size_bytes": size_bytes,
        "duration_seconds": round(duration, 3),
        "video": {
            "codec": codec, "width": width, "height": height,
            "frame_rate": round(frame_rate, 3) if frame_rate is not None else None,
            "frame_count": video_stream.get("nb_frames"),
        },
        "audio": {
            "present": bool(audio_streams),
            "codec": audio_codec,
            "stream_count": len(audio_streams),
        },
        "potential_black_intervals": black_events,
        "potential_freeze_starts": freeze_events,
        "potential_freeze_ends": freeze_end_events,
        "errors": errors,
        "warnings": warnings,
        "semantic_review": "NOT PERFORMED: no-AI technical checker cannot verify identity, dialogue, acting, story continuity, or prompt adherence.",
    }
    (output_dir / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Video QA report", "",
        f"- **Status:** {status}",
        f"- **File:** `{video.name}`",
        f"- **Size:** {size_bytes / (1024 * 1024):.2f} MiB",
        f"- **Duration:** {duration:.3f} s",
        f"- **Video:** {codec or 'unknown'} · {width or '?'}×{height or '?'} · {frame_rate or 'unknown'} fps",
        f"- **Audio:** {'present (' + str(audio_codec or 'unknown codec') + ')' if audio_streams else 'not detected'}",
        f"- **Potential black intervals:** {len(black_events)}",
        f"- **Potential freeze starts:** {len(freeze_events)}", "",
        "## Errors", "",
    ]
    lines.extend([f"- {item}" for item in errors] or ["- None"])
    lines.extend(["", "## Warnings", ""])
    lines.extend([f"- {item}" for item in warnings] or ["- None"])
    lines.extend([
        "", "## Not checked", "",
        "Character identity, facial consistency, correct speaker attribution, spoken dialogue accuracy, story continuity, acting quality, and prompt adherence require a separate human or multimodal review.",
        "", "Black/freeze detections are candidates for inspection, not automatic proof of a defect.", "",
    ])
    (output_dir / "report.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Video QA status: {status}")
    print(f"Report: {output_dir / 'report.md'}")
    print(f"JSON: {output_dir / 'report.json'}")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
