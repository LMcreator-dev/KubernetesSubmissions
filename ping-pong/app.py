from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit


COUNTER_FILE = Path("/data/ping-count.txt")
TEMP_FILE = COUNTER_FILE.with_suffix(".tmp")


def read_count():
    try:
        return int(COUNTER_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0


class PingPongHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/pingpong":
            self.send_error(404)
            return

        count = read_count()
        TEMP_FILE.write_text(f"{count + 1}\n", encoding="utf-8")
        TEMP_FILE.replace(COUNTER_FILE)

        body = f"pong {count}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with HTTPServer(("0.0.0.0", 8080), PingPongHandler) as server:
        server.serve_forever()