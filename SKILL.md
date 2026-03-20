---
name: hackmd-publisher
description: Automatically publish Markdown reports/documents to HackMD and generate a public shareable URL. Use this skill when the user asks to "發md", "publish to HackMD", or generate a HackMD link.
---

# HackMD Publisher 技能指南

此技能讓 AI Agent 能夠一鍵將產生的 Markdown 內容上傳至使用者的 HackMD 帳戶，並直接產生所有人皆可免登入閱讀的超連結。

## 🚨 觸發時機 (Trigger)
當使用者下達以下關鍵字或意圖時，**必須**啟動此技能：
- 說出「發md」或「發MD」
- 要求「幫我把這段發布到 HackMD」
- 要求「產生 HackMD 的分享連結」

## 🛠️ 執行步驟 (Execution Steps)

當使用者觸發此技能時，請嚴格按照以下步驟執行：

1. **確認要發布的內容**：
   - 確定目前對話中剛產生的 Markdown 內容，或指定要上傳的本地 `.md` 檔案。
   - 若內容還沒有存成獨立檔案，請先使用 `write_to_file` 將其寫入 `/tmp/hackmd_temp.md` 中。

2. **執行上傳腳本**：
   - 此技能資料夾內附帶了一個封裝好的 Python 上傳腳本。
   - 請呼叫 `run_command` 工具執行以下指令，將檔案路徑作為第一個參數傳入：
   
   ```bash
   python3 /Users/vincentkao/SourceCode/.agents/skills/hackmd-publisher/scripts/publish.py "<你要上傳的_md_檔案絕對路徑>"
   ```

3. **回報使用者結果**：
   - 腳本執行成功後，會在終端機中印出以 `PUBLISH_LINK:` 開頭的網址（例如：`PUBLISH_LINK: https://hackmd.io/@abc/xyz`）。
   - 請將取得的 URL 透過完整的 markdown 連結格式直接回覆給使用者（例如：`[點此檢視 HackMD 報告](https://hackmd.io/...)`），並用歡愉的語氣告知已發布完畢。

## 🔑 環境變數與 Token 說明
- 腳本預設已經綁定了使用者本次提供的專屬 Token `4RVF691WPS333CO59Q68VTT2LVZR2YT6QIL75MLZYON83JVQBP` 作為預設發布環境。
- 腳本會強制設定新筆記的權限為 `"readPermission": "guest"`，確保網址對外公開。
