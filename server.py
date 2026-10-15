"""A tiny web server. Run `python3 server.py`, then open http://localhost:8000 in Simple Browser."""

from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000
visits = 0


class Hello(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        global visits
        visits += 1
        body = f"""<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<body style="font-family: -apple-system, sans-serif; padding: 2rem">
  <h1>Hello from Cove</h1>
  <p>This page is served by Python running on your device.</p>
  <p>Visits: {visits}</p>
</body>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == "__main__":
    print(f"Serving on http://localhost:{PORT} (press Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", PORT), Hello).serve_forever()
