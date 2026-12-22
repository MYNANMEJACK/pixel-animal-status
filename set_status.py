#!/usr/bin/env python3
"""Update the Pixel Animal AI working status from CLI, scripts, or agent hooks.

Usage:
    python3 set_status.py <state> [task message]

States:
    idle | thinking | researching | coding | testing | done | error
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib import request, error

STATUS_FILE = Path(__file__).resolve().parent / "status.json"
VALID_STATES = {"idle", "thinking", "researching", "coding", "testing", "done", "error"}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in VALID_STATES:
        print("Usage: python3 set_status.py <state> [task message]")
        print(f"Valid states: {', '.join(sorted(VALID_STATES))}")
        sys.exit(1)

    state = sys.argv[1]
    task = " ".join(sys.argv[2:]).strip()
    payload = {
        "state": state,
        "task": task,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

    # Try pushing to running server first; always persist to status.json as well
    STATUS_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    try:
        req = request.Request(
            "http://127.0.0.1:8787/api/status",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with request.urlopen(req, timeout=1.0):
            pass
    except error.URLError:
        pass

    print(f"[status] {state}: {task or '(default)'}")


if __name__ == "__main__":
    main()
