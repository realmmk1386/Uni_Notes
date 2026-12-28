"""Loopback-only writing pad. Serve just the app and accept new snapshots."""
import json
import re
import struct
import threading
import uuid
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import build_opener, ProxyHandler

HERE = Path(__file__).resolve().parent
BOARDS = HERE.parents[1] / "Boards"
HOST = "127.0.0.1"
PORT = 18761
MARKER = "UniNotes-Board-v1"


class Pad(BaseHTTPRequestHandler):
    def reply(self, status, data=b"", mime="text/plain"):
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
                         "connect-src 'self'; img-src data: blob:; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("X-Board", MARKER)
        self.end_headers()
        self.wfile.write(data)

    def valid_host(self):
        return self.headers.get("Host") == f"{HOST}:{self.server.server_port}"

    def do_GET(self):
        assets = {"/": ("index.html", "text/html"), "/pad.js": ("pad.js", "text/javascript")}
        if not self.valid_host() or self.path not in assets:
            return self.reply(404)
        name, mime = assets[self.path]
        self.reply(200, (HERE / name).read_bytes(), mime)

    def do_POST(self):
        if (not self.valid_host() or self.path != "/snapshot"
                or self.headers.get("Origin") != f"http://{HOST}:{self.server.server_port}"
                or self.headers.get("Content-Type") != "image/png"
                or self.headers.get("X-Board") != MARKER):
            return self.reply(403)
        size = self.headers.get("Content-Length", "")
        if not re.fullmatch(r"[0-9]{1,8}", size) or not 45 <= int(size) <= 12000000:
            return self.reply(413)
        self.connection.settimeout(15)
        data = self.rfile.read(int(size))
        if (len(data) != int(size) or not data.startswith(
                b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + struct.pack(">II", 2400, 1500))
                or not data.endswith(b"IEND\xaeB`\x82")):
            return self.reply(400)
        try:
            folder = self.server.folder
            folder.mkdir(exist_ok=True)
            if folder.resolve() != folder:
                return self.reply(403)
            path = folder / (datetime.now().strftime("board-%Y%m%d-%H%M%S-")
                             + uuid.uuid4().hex[:10] + ".png")
            with path.open("xb") as target:
                target.write(data)
        except OSError:
            return self.reply(500)
        self.reply(201, json.dumps({"link": path.as_uri()}).encode(), "application/json")


class Server(ThreadingHTTPServer):
    allow_reuse_address = False


def main():
    url = f"http://{HOST}:{PORT}/"
    try:
        server = Server((HOST, PORT), Pad)
    except OSError:
        with build_opener(ProxyHandler({})).open(url, timeout=2) as response:
            if response.headers.get("X-Board") != MARKER:
                raise RuntimeError("Board port busy")
        webbrowser.open(url)
        return
    with server:
        server.folder = BOARDS
        print(f"Uni_Notes | {url} | Ctrl+C to stop")
        threading.Timer(0.4, webbrowser.open, args=(url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
