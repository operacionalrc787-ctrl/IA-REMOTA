"""Read-only loopback preview server for generated static sites."""
from __future__ import annotations

import argparse
import mimetypes
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent / "outputs" / "sites"
ALLOWED = {"index.html", "styles.css", "script.js", "README.md"}


class PreviewHandler(BaseHTTPRequestHandler):
    server_version = "AgendaSitePreview/1.0"

    def do_GET(self) -> None:  # noqa: N802
        parts = [part for part in unquote(urlsplit(self.path).path).split("/") if part]
        if parts == ["health"]:
            data = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)
            return
        if not parts or len(parts) > 2 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", parts[0]):
            self.send_error(404)
            return
        filename = parts[1] if len(parts) == 2 else "index.html"
        if filename not in ALLOWED:
            self.send_error(404)
            return
        base = ROOT.resolve()
        target = (ROOT / parts[0] / filename).resolve()
        if base not in target.parents or not target.is_file():
            self.send_error(404)
            return
        data = target.read_bytes()
        content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
        if filename.endswith(".js"):
            content_type = "text/javascript; charset=utf-8"
        elif filename.endswith(".css"):
            content_type = "text/css; charset=utf-8"
        elif filename.endswith(".html"):
            content_type = "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self' data: https:; img-src 'self' data: https:; style-src 'self' 'unsafe-inline' https:; script-src 'self' 'unsafe-inline' https:; connect-src 'self' https: http://127.0.0.1:8765; object-src 'none'; base-uri 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self) -> None:  # noqa: N802
        self.send_error(405)

    def do_PUT(self) -> None:  # noqa: N802
        self.send_error(405)

    def log_message(self, format: str, *args: object) -> None:
        pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    ThreadingHTTPServer((args.host, args.port), PreviewHandler).serve_forever()


if __name__ == "__main__":
    main()
