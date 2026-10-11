from __future__ import annotations

import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import download_public_video as downloader


class FakeResponse(io.BytesIO):
    status = 200

    def __init__(self, payload: bytes, headers: dict[str, str] | None = None):
        super().__init__(payload)
        self.headers = headers or {}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class FakeOpener:
    def __init__(self, response):
        self.response = response

    def open(self, request, timeout):
        return self.response


class DownloadPublicVideoTests(unittest.TestCase):
    def test_rejects_non_https_and_embedded_credentials(self):
        for url in ("http://example.com/video.mp4", "https://user:pass@example.com/video.mp4"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                downloader.validate_public_https_url(url)

    def test_rejects_private_ip_literal(self):
        with self.assertRaisesRegex(ValueError, "public internet"):
            downloader.validate_public_https_url("https://127.0.0.1/video.mp4")

    @patch.object(downloader.socket, "getaddrinfo")
    def test_rejects_hostname_resolving_to_private_address(self, getaddrinfo):
        getaddrinfo.return_value = [(None, None, None, None, ("10.0.0.7", 443))]
        with self.assertRaisesRegex(ValueError, "public internet"):
            downloader.validate_public_https_url("https://video.example/video.mp4")

    def test_download_enforces_streaming_limit_and_removes_partial_file(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "video.mp4"
            response = FakeResponse(b"123456789")
            with patch.object(downloader, "validate_public_https_url"), \
                 patch.object(downloader, "MAX_BYTES", 5), \
                 patch.object(downloader, "CHUNK_SIZE", 3), \
                 patch.object(downloader, "build_opener", return_value=FakeOpener(response)):
                with self.assertRaisesRegex(ValueError, "200 MiB"):
                    downloader.download("https://video.example/video.mp4", destination)
            self.assertFalse(destination.exists())

    def test_no_redirect_handler_refuses_redirects(self):
        handler = downloader.NoRedirectHandler()
        request = __import__("urllib.request", fromlist=["Request"]).Request(
            "https://video.example/video.mp4"
        )
        self.assertIsNone(
            handler.redirect_request(request, None, 302, "Found", {}, "https://other.example/video.mp4")
        )


if __name__ == "__main__":
    unittest.main()
