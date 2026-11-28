#!/usr/bin/env python3
"""
Zero-dependency HTTP server for the SECOND CHOICE 9:16 Vertical Cinema Screening Player.
Binds to 0.0.0.0:8080, serves /cinema_player/index.html at /, and serves repo assets (/MASTER_SHOT_LIST.json,
/series/..., /locations/..., /characters/...) with permissive CORS and iframe-friendly headers.
"""
import http.server
import mimetypes
import os
import socketserver
from urllib.parse import unquote, urlparse

PORT = int(os.environ.get("PORT", "8080"))
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class CinemaHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=REPO_ROOT, **kwargs)

    def _rewrite_root(self):
        parsed = urlparse(self.path)
        clean_path = unquote(parsed.path)
        if clean_path in ("/", "/index.html"):
            self.path = "/cinema_player/index.html"
        return clean_path

    def do_HEAD(self):
        if self._rewrite_root() == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            return
        return super().do_HEAD()

    def do_GET(self):
        if self._rewrite_root() == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
            return
        return super().do_GET()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "public, max-age=300")
        super().end_headers()

    def log_message(self, fmt, *args):
        print(f"[cinema-player] {self.address_string()} - {fmt % args}", flush=True)


class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    mimetypes.add_type("application/json", ".json")
    with ThreadedTCPServer(("0.0.0.0", PORT), CinemaHandler) as httpd:
        print(f"SECOND CHOICE 9:16 Cinema Player listening on http://0.0.0.0:{PORT}", flush=True)
        httpd.serve_forever()
