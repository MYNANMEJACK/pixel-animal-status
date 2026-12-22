# 像素動物 AI 工作室（Antigravity 插件）

用可愛的像素卡通動物，即時顯示 **Antigravity 本機版（CLI / 本機對話）** 的真實運作狀態！
裝好後，Agent 在思考、找資料、寫程式、跑測試、出錯或完成任務時，對應的小動物就會自動換班演出。

![像素動物 AI 工作室 — 任務完成](./assets/state-done.png)

## 7 種動物狀態一覽

一眼看懂現在誰在上班：

| 狀態 | 值班動物 | 觸發時機 | 畫面預覽 |
| :--- | :--- | :--- | :--- |
| ☕ **待機休息** (`idle`) | 水豚柚子 | `SessionStart` 新對話開始 / 閒置待命 | <img src="./assets/state-idle.png" width="320" alt="待機休息 — 水豚柚子" /> |
| 💡 **思考規劃** (`thinking`) | 橘貓米米 | `PreInvocation` 收到指令開始思考 | <img src="./assets/state-thinking.png" width="320" alt="思考規劃 — 橘貓米米" /> |
| 📖 **搜尋資料** (`researching`) | 小兔書書 | `PreToolUse` 讀檔、搜尋網頁、操作瀏覽器 | <img src="./assets/state-researching.png" width="320" alt="搜尋資料 — 小兔書書" /> |
| ⌨️ **撰寫程式** (`coding`) | 柴犬阿碼 | `PreToolUse` 新增或修改檔案、執行指令 | <img src="./assets/state-coding.png" width="320" alt="撰寫程式 — 柴犬阿碼" /> |
| 🔧 **測試除錯** (`testing`) | 企鵝嘟嘟 | `PreToolUse` 跑測試、檢查、編譯指令 | <img src="./assets/state-testing.png" width="320" alt="測試除錯 — 企鵝嘟嘟" /> |
| ⚠️ **遇到錯誤** (`error`) | 企鵝嘟嘟 | `PostToolUse` 工具執行發生錯誤 | <img src="./assets/state-error.png" width="320" alt="遇到錯誤 — 企鵝嘟嘟" /> |
| 🎉 **任務完成** (`done`) | 狐狸總監 | `Stop` 任務正常結束，全體跳躍灑紙花 | <img src="./assets/state-done.png" width="320" alt="任務完成 — 狐狸總監" /> |

## 3 步快速安裝

### 1. 下載到 Antigravity 插件資料夾

- **macOS / Linux**：
  ```bash
  git clone https://github.com/MYNANMEJACK/pixel-animal-status.git ~/.gemini/config/plugins/pixel-animal-status
  ```
- **Windows（PowerShell）**：
  ```powershell
  git clone https://github.com/MYNANMEJACK/pixel-animal-status.git "$env:USERPROFILE\.gemini\config\plugins\pixel-animal-status"
  ```

### 2. 啟動即時狀態網頁

```bash
cd ~/.gemini/config/plugins/pixel-animal-status
python server.py 8787
```
（macOS / Linux 若沒有 `python` 指令，請改用 `python3 server.py 8787`。）

用瀏覽器打開 `http://127.0.0.1:8787`，右上角出現 **● 实时同步** 就代表連線成功！

### 3. 在本機 Antigravity 下指令

```bash
agy -p "幫我尋找美國的新聞"
```
你就會看到 **橘貓思考 → 小兔找資料 → 狐狸放紙花慶祝**！

> **小提醒**：這個插件是透過 `hooks.json` 監聽**你電腦本機**的 Antigravity 事件（`agy` CLI 或本機對話）；純雲端遠端對話不會觸發本機 Hook。
> 如果你在 macOS / Linux 上只有 `python3`，把 `hooks.json` 裡的 `python` 改成 `python3` 即可。

## 手動測試 / 客製狀態

也可以用內建小工具手動切換任何動物狀態：

```bash
python set_status.py coding "正在重構首頁…"
python set_status.py done "全部完成！"
```

網頁上也可以直接點擊**小動物**（跳躍冒愛心）、**咖啡機**（煮咖啡冒熱氣）、**窗戶**（切換白天 / 黃昏 / 夜晚）互動。
