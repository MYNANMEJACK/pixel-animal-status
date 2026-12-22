#!/usr/bin/env python3
"""Antigravity lifecycle hook bridge for Pixel Animal AI Status Dashboard.

Reads protojson hook event payload from stdin, maps it to one of the 7
pixel animal states (idle, thinking, researching, coding, testing, done, error),
updates status.json (and POSTs to localhost:8787 if server.py is running),
and prints the strict valid JSON response required by Antigravity hooks.
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib import error, request

PLUGIN_ROOT = Path(os.environ.get("PLUGIN_ROOT", Path(__file__).resolve().parent.parent))
STATUS_FILE = PLUGIN_ROOT / "status.json"
SERVER_URL = os.environ.get("PIXEL_STATUS_URL", "http://127.0.0.1:8787/api/status")

RESEARCH_TOOLS = {
    "view_file",
    "grep_search",
    "find_by_name",
    "list_dir",
    "google_search",
    "search_web",
    "read_url_content",
    "browse",
    "lookup_skill",
    "lookup_skills",
    "list_skills",
}
CODING_TOOLS = {
    "write_to_file",
    "replace_file_content",
    "multi_replace_file_content",
    "edit_file",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def short_name(path_str: str) -> str:
    if not path_str:
        return ""
    return Path(path_str).name


def map_event_to_status(event_name: str, payload: dict) -> tuple[str, str] | None:
    if event_name == "SessionStart":
        return "idle", "新對話開始，像素夥伴們就位啦！"

    if event_name == "PreInvocation":
        return "thinking", "橘貓正在思考規劃下一步…"

    if event_name == "PreToolUse":
        tool_call = payload.get("toolCall") or {}
        tool_name = str(tool_call.get("name", "")).lower()
        args = tool_call.get("args") or {}

        if tool_name in RESEARCH_TOOLS or tool_name.startswith("browser"):
            target = short_name(str(args.get("AbsolutePath") or args.get("TargetFile") or ""))
            msg = f"小兔正在查看 {target}…" if target else "小兔正在搜尋與閱讀資料…"
            return "researching", msg

        if tool_name in CODING_TOOLS:
            target = short_name(str(args.get("TargetFile") or ""))
            msg = f"柴犬正在編輯 {target}…" if target else "柴犬正在鍵盤上飛速寫程式…"
            return "coding", msg

        if tool_name == "run_command":
            cmd = str(args.get("CommandLine") or args.get("toolSummary") or "").strip()
            low = cmd.lower()
            if any(k in low for k in ("test", "pytest", "jest", "vitest", "lint", "check", "compile")):
                return "testing", f"企鵝正在執行測試與檢查…"
            return "coding", f"柴犬正在執行指令…"

        return "coding", f"正在執行工具 {tool_name or 'task'}…"

    if event_name == "PostToolUse":
        err = payload.get("error")
        if err:
            return "error", f"哎呀，工具發生小狀況：{str(err)[:40]}"
        return None

    if event_name == "Stop":
        reason = str(payload.get("terminationReason", "")).upper()
        if reason == "ERROR" or payload.get("error"):
            return "error", "任務因錯誤中斷，需要確認一下…"
        if reason == "USER_CANCELED":
            return "idle", "已暫停，回到待機喝咖啡。"
        if reason == "NO_TOOL_CALL":
            return "done", "全部完成！狐狸總監放紙花慶祝！"
        return "idle", "待機休息中，隨時等你下指令！"

    return None


def publish_status(state: str, task: str) -> None:
    data = {"state": state, "task": task, "updatedAt": now_iso()}
    try:
        STATUS_FILE.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    except OSError:
        pass

    try:
        req = request.Request(
            SERVER_URL,
            data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with request.urlopen(req, timeout=0.35):
            pass
    except (error.URLError, TimeoutError, OSError):
        pass


def hook_response(event_name: str) -> dict:
    if event_name == "PreToolUse":
        return {"decision": "allow"}
    if event_name == "Stop":
        return {"decision": "stop"}
    return {}


def main() -> None:
    event_name = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        payload = {}

    if not event_name:
        event_name = str(payload.get("hookEventName", ""))

    mapped = map_event_to_status(event_name, payload)
    if mapped:
        state, task = mapped
        publish_status(state, task)

    print(json.dumps(hook_response(event_name)))


if __name__ == "__main__":
    main()
