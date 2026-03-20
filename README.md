# HackMD Publisher AI Skill 🚀

這是一個給 AI Agent（例如 Claude Code、Antigravity 等支援 Skill 擴充的代理）使用的專屬技能包，讓 AI 能夠「一鍵」將產生的文件（如會議記錄、技術文件、簡報大綱）打包上傳至您的 HackMD 帳戶，並直接產生一個**免登入即可閱讀的完美公開分享連結**！

## 🌟 特色
- 零設定：只需提供個人的 HackMD Token，即開即用。
- 原生支援 Mermaid 流程圖表：完美渲染所有 Markdown 複雜語法。
- 專屬短網址：立刻獲得一篇可以直接丟進在群組分享的公開雲端筆記！

## 📦 安裝方式

只要將這個技能直接透過 Terminal 克隆到您的 AI 代理技能庫資料夾中即可：

```bash
mkdir -p ~/.agents/skills/hackmd-publisher
git clone git@github.com:miou1107/hackmd-publisher-skill.git ~/.agents/skills/hackmd-publisher
```

或者是，**直接叫您的 AI 幫您裝！** 複製以下指令丟給您的 AI 對話框：
> 「HI AI！請幫我將 `https://github.com/miou1107/hackmd-publisher-skill` Clone 下來並裝在我的 `~/.agents/skills/hackmd-publisher` 目錄。」

## 💻 如何使用 (Usage)
安裝完畢後，下次只要你請 AI 整理或撰寫任何文件後，只要說：

🗣️ **「請把剛才整理好的文件 發MD 給我」**

AI 就會：
1. 自動排版 Markdown
2. 透過 HackMD API 自動寫入（預設為訪客可閱讀權限）
3. 把超連結端到你的面前！ `PUBLISH_LINK: https://hackmd.io/...`

## 🔑 環境設定
你可以設定一個環境變數讓腳本讀取（強烈建議）：
```bash
export HACKMD_API_TOKEN="你的專屬_Token"
```
（或者你可以直接修改 `scripts/publish.py` 將您的 Token 寫死做預設值。）
