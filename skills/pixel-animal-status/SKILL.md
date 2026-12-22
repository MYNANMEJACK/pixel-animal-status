---
name: pixel-animal-status
description: Start or inspect the Pixel Animal AI Status dashboard that shows the agent's real-time working state via pixel-art cartoon animals.
---
# Pixel Animal Status Plugin

This plugin tracks Antigravity's real-time lifecycle events (`SessionStart`, `PreInvocation`, `PreToolUse`, `PostToolUse`, `Stop`) via `hooks.json` and updates `status.json` automatically.

## Starting the Dashboard

Run the bundled zero-dependency Python server from the plugin directory:

```bash
python3 server.py 8787
```

Then open `http://127.0.0.1:8787` in a browser. The top-right badge shows `● 实时同步` when connected.

## Manual Status Update

```bash
python3 set_status.py <idle|thinking|researching|coding|testing|done|error> "訊息"
```
