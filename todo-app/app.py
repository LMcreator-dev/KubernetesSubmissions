import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

port = int(os.getenv("PORT", "8080"))

with HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler) as server:
    print(f"Server started in port {server.server_port}", flush=True)
    server.serve_forever()