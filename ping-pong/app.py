from http.server import BaseHTTPRequestHandler, HTTPServer
from itertools import count
from urllib.parse import urlsplit


request_counter = count()


class PingPongHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/pingpong":
            self.send_error(404)
            return

        body = f"pong {next(request_counter)}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with HTTPServer(("0.0.0.0", 8080), PingPongHandler) as server:
        server.serve_forever()