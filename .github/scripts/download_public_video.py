#!/usr/bin/env python3
"""Download one public HTTPS video with bounded streaming and no redirects."""
from __future__ import annotations

import ipaddress
import socket
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

MAX_BYTES = 200 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024
TIMEOUT_SECONDS = 20


class NoRedirectHandler(HTTPRedirectHandler):
    """Do not allow a supplied URL to redirect the runner to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def validate_public_https_url(url: str) -> None:
    try:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not parsed.hostname:
            raise ValueError("Only absolute HTTPS URLs are accepted.")
        if parsed.username is not None or parsed.password is not None:
            raise ValueError("URLs containing embedded credentials are not accepted.")
        if parsed.port not in (None, 443):
            raise ValueError("Only the standard HTTPS port 443 is accepted.")
        host = parsed.hostname.rstrip(".")
        if not host or host.lower() == "localhost" or host.lower().endswith(".localhost"):
            raise ValueError("Local hostnames are not accepted.")
        try:
            addresses = [ipaddress.ip_address(host)]
        except ValueError:
            records = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
            addresses = [ipaddress.ip_address(record[4][0]) for record in records]
        if not addresses:
            raise ValueError("The URL hostname did not resolve to an address.")
        if any(not address.is_global for address in addresses):
            raise ValueError("The URL must resolve only to public internet addresses.")
    except (ValueError, UnicodeError, OSError) as exc:
        raise ValueError(f"Unsafe or invalid video URL: {exc}") from exc


def download(url: str, destination: Path) -> int:
    validate_public_https_url(url)
    opener = build_opener(NoRedirectHandler())
    request = Request(url, headers={"User-Agent": "series-production-video-qa/1.0"})
    total = 0
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            if response.status < 200 or response.status >= 300:
                raise ValueError(f"Video server returned HTTP {response.status}; redirects are not followed.")
            content_length = response.headers.get("Content-Length")
            if content_length:
                try:
                    if int(content_length) > MAX_BYTES:
                        raise ValueError("Video exceeds the 200 MiB download limit.")
                except ValueError as exc:
                    if str(exc) == "Video exceeds the 200 MiB download limit.":
                        raise
                    raise ValueError("Invalid Content-Length header.") from exc
            with destination.open("wb") as output:
                while True:
                    chunk = response.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > MAX_BYTES:
                        raise ValueError("Video exceeds the 200 MiB download limit.")
                    output.write(chunk)
        if total == 0:
            raise ValueError("The URL returned an empty file.")
        return total
    except (HTTPError, URLError, TimeoutError, OSError, ValueError):
        destination.unlink(missing_ok=True)
        raise


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: download_public_video.py HTTPS_URL OUTPUT_PATH", file=sys.stderr)
        return 2
    destination = Path(argv[2])
    try:
        size = download(argv[1], destination)
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as exc:
        print(f"ERROR: video download rejected or failed: {exc}", file=sys.stderr)
        return 1
    print(f"Downloaded {size} bytes to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
