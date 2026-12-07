import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


HOME_PAGE = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Todo App</title>
</head>
<body>
  <h1>Todo App</h1>
  <p>La aplicación está funcionando en Kubernetes.</p>
</body>
</html>
""".encode("utf-8")


class TodoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/":
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(HOME_PAGE)))
        self.end_headers()
        self.wfile.write(HOME_PAGE)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8081"))
    with HTTPServer(("0.0.0.0", port), TodoHandler) as server:
        print(f"Server started in port {port}", flush=True)
        server.serve_forever()