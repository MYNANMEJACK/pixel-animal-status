# 像素動物 AI 工作室 — Antigravity 插件

這是一個原生 **Antigravity Plugin**，透過 `hooks.json` 監聽 Agent 的真實生命週期事件（思考、讀檔、搜尋、寫程式、測試、錯誤、完成），自動更新 `status.json` 並即時驅動像素卡通動物網頁。

![像素動物 AI 工作室即時畫面](./assets/preview.png)

## 安裝方式

### 方式一：全域安裝（所有專案生效）
把整個 `pixel-animal-status` 資料夾放到：
- **macOS / Linux**：`~/.gemini/config/plugins/pixel-animal-status/`
- **Windows**：`%USERPROFILE%\.gemini\config\plugins\pixel-animal-status\`

或直接透過 Git 下載：
```bash
git clone https://github.com/MYNANMEJACK/pixel-animal-status.git ~/.gemini/config/plugins/pixel-animal-status
```

### 方式二：單一專案安裝
把整個 `pixel-animal-status` 資料夾放到專案根目錄的：
```text
.agents/plugins/pixel-animal-status/
```

## 啟動即時網頁

```bash
cd ~/.gemini/config/plugins/pixel-animal-status
python3 server.py 8787
```

瀏覽器打開 `http://127.0.0.1:8787`，右上角會顯示 **● 实时同步**。之後你在 Antigravity 本機版裡對話與寫程式時，像素小動物就會自動切換狀態！

## 自動事件對應表

| Antigravity 事件 | 像素動物 | 狀態 |
| :--- | :--- | :--- |
| `SessionStart` | 水豚柚子 | `idle` 待機準備 |
| `PreInvocation` | 橘貓米米 | `thinking` 思考規劃 |
| `PreToolUse`（讀檔 / 搜尋 / 瀏覽器） | 小兔書書 | `researching` 搜尋資料 |
| `PreToolUse`（寫檔 / 改程式） | 柴犬阿碼 | `coding` 撰寫程式 |
| `PreToolUse`（執行測試 / 檢查指令） | 企鵝嘟嘟 | `testing` 測試除錯 |
| `PostToolUse`（有錯誤） | 企鵝嘟嘟 | `error` 需要幫忙 |
| `Stop`（正常完成） | 狐狸總監 | `done` 任務完成放紙花 |
