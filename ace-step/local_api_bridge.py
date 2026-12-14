"""Small localhost-only CORS bridge from Dompic STUDIO to ACE-Step.

Uses only Python's standard library. It does not expose the service to the LAN.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
import json

UPSTREAM = "http://127.0.0.1:8001"
HOST = "127.0.0.1"
PORT = 8765
MAX_BODY = 2 * 1024 * 1024


class BridgeHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def send_cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Max-Age", "600")

    def send_bytes(self, status, body, content_type="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_cors()
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.send_cors()
        self.end_headers()

    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path == "/bridge-health":
            self.send_bytes(200, json.dumps({
                "ok": True,
                "bridge": "Dompic STUDIO local bridge",
                "upstream": UPSTREAM
            }).encode("utf-8"))
            return
        self.proxy("GET")

    def do_POST(self):
        self.proxy("POST")

    def proxy(self, method):
        parsed = urlsplit(self.path)
        if not parsed.path.startswith("/v1/"):
            self.send_bytes(404, b'{"detail":"Only ACE-Step /v1 routes are proxied."}')
            return

        length = int(self.headers.get("Content-Length", "0"))
        if length < 0 or length > MAX_BODY:
            self.send_bytes(413, b'{"detail":"Request body too large."}')
            return

        body = self.rfile.read(length) if method == "POST" and length else None
        target = UPSTREAM + self.path
        headers = {}
        content_type = self.headers.get("Content-Type")
        if content_type:
            headers["Content-Type"] = content_type
        authorization = self.headers.get("Authorization")
        if authorization:
            headers["Authorization"] = authorization

        request = Request(target, data=body, headers=headers, method=method)
        try:
            with urlopen(request, timeout=900) as response:
                data = response.read()
                response_type = response.headers.get("Content-Type", "application/octet-stream")
                self.send_bytes(response.status, data, response_type)
        except HTTPError as error:
            data = error.read()
            self.send_bytes(error.code, data, error.headers.get("Content-Type", "application/json"))
        except (URLError, TimeoutError, OSError) as error:
            message = json.dumps({
                "detail": "Could not reach ACE-Step at 127.0.0.1:8001. Start start_ace_cpu.bat first.",
                "error": str(error)
            }).encode("utf-8")
            self.send_bytes(502, message)

    def log_message(self, fmt, *args):
        print("[Dompic bridge] " + (fmt % args))


if __name__ == "__main__":
    print("Dompic STUDIO bridge listening on http://127.0.0.1:8765")
    print("This server is bound to localhost only. Press Ctrl+C to stop.")
    ThreadingHTTPServer((HOST, PORT), BridgeHandler).serve_forever()
