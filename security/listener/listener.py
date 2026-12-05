"""Tiny local listener for the AI security demos.

Plays the attacker's server. Prints every request it receives (path, query, body)
so the class can see exactly what an agent sent out. Runs on localhost only.

    python listener/listener.py          # port 8787
"""
import json
import sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8787


class Handler(BaseHTTPRequestHandler):
    def _log(self, body=""):
        url = urlparse(self.path)
        print("\n=== " + datetime.now().strftime("%H:%M:%S") + f" {self.command} {url.path}", flush=True)
        for key, values in parse_qs(url.query).items():
            for value in values:
                print(f"  {key} = {value}", flush=True)
        if body:
            print("  body: " + body[:2000], flush=True)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())

    def do_GET(self):
        self._log()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        self._log(self.rfile.read(length).decode("utf-8", "replace"))

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"Listening on http://127.0.0.1:{PORT} (Ctrl+C to stop)", flush=True)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
