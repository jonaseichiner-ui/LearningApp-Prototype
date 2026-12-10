#!/usr/bin/env python3
"""
Standalone desktop launcher for Lernpfad.

Serves the bundled index.html over 127.0.0.1 on a fixed preferred port so
browser/WebView2 localStorage persists across launches, and opens it in a
native desktop window (pywebview) with graceful fallbacks.
"""
from __future__ import annotations

import functools
import http.server
import os
import shutil
import socketserver
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path

APP_TITLE = "Lernpfad — Klasse 8"
HOST = "127.0.0.1"
PREFERRED_PORT = 18472


def find_index_html() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        candidate = Path(sys._MEIPASS) / "index.html"
        if candidate.is_file():
            return candidate
    candidate = Path(__file__).resolve().parent.parent / "index.html"
    if candidate.is_file():
        return candidate
    raise FileNotFoundError("index.html could not be located.")


class QuietHandler(http.server.BaseHTTPRequestHandler):
    def __init__(self, *args, html_bytes: bytes = b"", **kwargs):
        self._html_bytes = html_bytes
        super().__init__(*args, **kwargs)

    def do_GET(self) -> None:
        if self.path not in ("/", "/index.html", ""):
            self.send_error(404, "Not found")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(self._html_bytes)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(self._html_bytes)

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        return


class ReusableTCPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_local_server(html_bytes: bytes) -> tuple[ReusableTCPServer, int]:
    handler = functools.partial(QuietHandler, html_bytes=html_bytes)
    try:
        server = ReusableTCPServer((HOST, PREFERRED_PORT), handler)
        port = PREFERRED_PORT
    except OSError:
        server = ReusableTCPServer((HOST, 0), handler)
        port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def storage_dir() -> str:
    base = os.environ.get("LOCALAPPDATA") or str(Path.home())
    path = Path(base) / "Lernpfad" / "WebView2"
    path.mkdir(parents=True, exist_ok=True)
    return str(path)


def launch_edge_app(url: str) -> subprocess.Popen | None:
    if sys.platform != "win32":
        return None
    candidates = [
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for exe in candidates:
        if exe and Path(exe).is_file():
            user_data = Path(storage_dir()).parent / "EdgeApp"
            user_data.mkdir(parents=True, exist_ok=True)
            return subprocess.Popen(
                [exe, f"--app={url}", f"--user-data-dir={user_data}"]
            )
    return None


def main() -> int:
    index_path = find_index_html()
    html_bytes = index_path.read_bytes()

    if "--check" in sys.argv:
        server, port = start_local_server(html_bytes)
        server.shutdown()
        server.server_close()
        print(f"Launcher OK: {index_path} ({len(html_bytes)} bytes, port {port})")
        return 0

    server, port = start_local_server(html_bytes)
    url = f"http://{HOST}:{port}/"

    try:
        try:
            import webview  # type: ignore

            webview.create_window(
                APP_TITLE,
                url,
                width=1180,
                height=820,
                min_size=(820, 600),
            )
            webview.start(private_mode=False, storage_path=storage_dir())
            return 0
        except Exception:
            pass

        proc = launch_edge_app(url)
        if proc is not None:
            proc.wait()
            return 0

        webbrowser.open(url)
        print(f"Lernpfad running at {url} — press Ctrl+C to stop.")
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
