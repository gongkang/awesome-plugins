"""Local sample service. No persistence or external dependencies."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/items":
            self.send_error(404)
            return

        params = parse_qs(request.query, keep_blank_values=True)
        shop = params.get("shop", [""])[0]
        if not shop:
            status, data = 400, {"error": "shop required"}
        else:
            status, data = 200, {"items": ["tea"] if shop == "east" else []}

        payload = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
