#!/usr/bin/env python3
"""Zero-dependency HTTP server for the Pixel Animal AI Status Dashboard.

Usage:
    python3 server.py [port]

Endpoints:
    GET  /api/status   -> returns current status.json
    POST /api/status   -> updates status.json with {"state": "...", "task": "..."}
    GET  /*            -> serves static files from this directory
"""
import json
import sys
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
STATUS_FILE = BASE_DIR / "status.json"
VALID_STATES = {"idle", "thinking", "researching", "coding", "testing", "done", "error"}


def read_status():
    if STATUS_FILE.exists():
        try:
            return json.loads(STATUS_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"state": "idle", "task": "待命休息中", "updatedAt": now_iso()}


def write_status(state: str, task: str | None = None):
    if state not in VALID_STATES:
        raise ValueError(f"Invalid state '{state}'. Must be one of: {sorted(VALID_STATES)}")
    payload = {
        "state": state,
        "task": (task or "").strip(),
        "updatedAt": now_iso(),
    }
    STATUS_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return payload


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class StatusHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def _send_json(self, code: int, data: dict):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(200, {"ok": True})

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/api/status":
            self._send_json(200, read_status())
            return
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/api/status":
            self._send_json(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            data = json.loads(raw.decode("utf-8"))
            state = str(data.get("state", "")).strip()
            task = data.get("task")
            updated = write_status(state, str(task) if task is not None else None)
            self._send_json(200, updated)
        except ValueError as e:
            self._send_json(400, {"error": str(e)})
        except Exception as e:
            self._send_json(500, {"error": f"Failed to update status: {e}"})

    def log_message(self, fmt, *args):
        first = str(args[0]) if args else ""
        if "/api/status" in first and "GET" in first:
            return
        super().log_message(fmt, *args)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    server = ThreadingHTTPServer(("127.0.0.1", port), StatusHandler)
    print(f"Pixel Animal AI Status Server running on http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
