from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from time import sleep
from urllib.parse import urlsplit
from uuid import uuid4


identifier = uuid4()


def current_status():
    timestamp = datetime.now(timezone.utc).isoformat()
    return f"{timestamp}: {identifier}"


def log_status():
    while True:
        print(current_status(), flush=True)
        sleep(5)


class StatusHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/status":
            self.send_error(404)
            return

        body = f"{current_status()}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", 8080), StatusHandler) as server:
        Thread(target=log_status, daemon=True).start()
        server.serve_forever()