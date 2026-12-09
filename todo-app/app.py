import os
from http.client import HTTPException
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from time import time
from urllib.parse import urlsplit
from urllib.request import urlopen
from uuid import uuid4


IMAGE_FILE = Path("/data/image.jpg")
TEMP_FILE = IMAGE_FILE.with_suffix(".tmp")
CACHE_SECONDS = 10 * 60
MAX_IMAGE_BYTES = 5 * 1024 * 1024

HOME_PAGE = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Todo App</title>
</head>
<body>
  <main>
    <h1>Todo App</h1>

    <label for="todo">Nueva tarea (máximo 140 caracteres)</label>
    <div>
      <input id="todo" name="todo" type="text" maxlength="140">
      <button type="button">Enviar</button>
    </div>

    <h2>Tareas pendientes</h2>
    <ul>
      <li>Repasar los comandos de Kubernetes</li>
      <li>Preparar la entrega del ejercicio</li>
      <li>Organizar las notas del curso</li>
    </ul>

    <img src="/image.jpg" alt="Foto aleatoria de Lorem Picsum"
         width="1200" height="1200" style="max-width: min(100%, 360px); height: auto;">
  </main>
</body>
</html>
""".encode("utf-8")


def download_image():
    url = f"https://picsum.photos/1200?random={uuid4().hex}"
    with urlopen(url, timeout=10) as response:
        image = response.read(MAX_IMAGE_BYTES + 1)
        if response.headers.get_content_type() != "image/jpeg":
            raise ValueError("Picsum no devolvió una imagen JPEG")
        if not image or len(image) > MAX_IMAGE_BYTES:
            raise ValueError("La imagen está vacía o supera el tamaño permitido")
        return image


def get_image():
    try:
        cached_image = IMAGE_FILE.read_bytes()
        age = time() - IMAGE_FILE.stat().st_mtime
        if age < CACHE_SECONDS:
            return cached_image
    except FileNotFoundError:
        cached_image = None

    try:
        for _ in range(3):
            image = download_image()
            if image != cached_image:
                TEMP_FILE.write_bytes(image)
                TEMP_FILE.replace(IMAGE_FILE)
                print("Imagen actualizada desde Lorem Picsum", flush=True)
                return image
        print("Picsum devolvió la misma imagen", flush=True)
    except (OSError, HTTPException, ValueError) as error:
        print(f"No se pudo actualizar la imagen: {error}", flush=True)

    return cached_image


class TodoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/":
            self.send_body(HOME_PAGE, "text/html; charset=utf-8")
        elif path == "/image.jpg":
            image = get_image()
            if image is None:
                self.send_error(503, "Image unavailable")
                return
            self.send_body(image, "image/jpeg")
        else:
            self.send_error(404)

    def send_body(self, body, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8081"))
    with HTTPServer(("0.0.0.0", port), TodoHandler) as server:
        print(f"Server started in port {port}", flush=True)
        server.serve_forever()