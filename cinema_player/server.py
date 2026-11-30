#!/usr/bin/env python3
"""
Live Studio Preview Server for SECOND CHOICE — Pure-Reference Veo 3.1 Production Deck.
Binds to 0.0.0.0 and serves root repository assets + /cinema_player/ UI cleanly.
"""
import http.server
import os
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(os.environ.get("PORT", "8080"))


class StudioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/cinema_player/index.html"
        return super().do_GET()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    with ReusableTCPServer(("0.0.0.0", PORT), StudioHandler) as httpd:
        print(f"SECOND CHOICE Pure-Reference Studio running on http://0.0.0.0:{PORT}", flush=True)
        httpd.serve_forever()
