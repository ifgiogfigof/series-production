# Video QA without an AI API

The technical video checker is `.github/scripts/video_qa.py`. It uses FFmpeg/ffprobe, installed in the GitHub Actions runner, and makes no model/API calls.

## Checks

- File exists, is non-empty, and is within the configured size limit.
- Container can be probed and duration is positive.
- Video stream exists; width, height, frame rate, frame count, and codec are reported where available.
- Audio stream presence and codec are reported.
- FFmpeg black-frame and freeze-frame detectors identify potential issues. These are flags for review, not proof of a defect.
- Optional reference JSON can specify minimum/maximum duration, minimum width/height, expected audio presence, and expected video codec.
- A Markdown and JSON report is uploaded as a GitHub Actions artifact.

## How to run

Open **Actions → Studio Video QA → Run workflow**. Supply either:
- a repository-relative path to a video already committed to the repo, or
- a direct HTTPS download URL accessible without authentication.

The URL must point directly to the media file. Downloads are limited to 200 MB and HTTPS redirects only. Do not put private tokens or signed secret URLs in workflow inputs. For private media, use a repository-relative file or a separately approved private storage integration.

## Limits

This is technical QA, not semantic review. It cannot confirm identity, facial consistency, whether the correct character speaks, whether spoken dialogue matches the script, story logic, or whether a scene matches a visual prompt. It does not transcribe speech. Those checks require a human reviewer or a suitable vision/audio model, which is not included in this no-API path.
