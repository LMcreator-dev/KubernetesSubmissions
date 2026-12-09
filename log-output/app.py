from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


STATUS_FILE = Path("/shared/status.txt")
COUNTER_FILE = Path("/data/ping-count.txt")


def read_ping_count():
    try:
        return int(COUNTER_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0


class StatusHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/status":
            self.send_error(404)
            return

        try:
            status = STATUS_FILE.read_text(encoding="utf-8").rstrip("\n")
        except FileNotFoundError:
            self.send_error(503, "Status file is not ready")
            return

        body = f"{status}\nPing / Pongs: {read_ping_count()}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", 8080), StatusHandler) as server:
        server.serve_forever()