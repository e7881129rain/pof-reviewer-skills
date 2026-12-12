# 🧠 Proof of Understanding (PoF) Reviewer Suite

專為 **AI 工程師** 與 **Vibe Coding 開發者** 打造的跨平台理解力驗證套件。在 AI 極速產出程式碼的開發工作流中，強制引導開發者完成核心四問（Human-in-the-Loop），將「深層理解」與「風險判斷」綁定至每次交付，並自動產出互動式 HTML 驗證報告與 GitHub PR 敘述模組。

---

## 📁 專案結構

```text
.
├── README.md                          ← 專案說明與跨平台部署指南
├── LICENSE                            ← MIT 授權條款
├── claude-code-skill.md               ← Claude Code CLI 專用 Skill 定義檔
├── chat-skill.md                      ← 對話型 AI（Gem / Projects / 網頁對話）精煉版主檔
├── references/                        ← 隨需加載參考資源
│   └── pof-templates.md               ← pof-report.html 單檔骨架、PR 與 Commit 範本
└── google-adk/                        ← Google ADK Python 代理人模組
    ├── requirements.txt
    ├── agent.py
    └── tools.py
```

---

## 🔒 核心驗證憲法 (PoF Invariants)

1. **人類驗證斷點 (Human-in-the-Loop Gate)**：Agent `MUST` 在提出核心四問後完全暫停，嚴禁自行腦補代答，確保開發者真正掌握系統邊界。
2. **漸進式揭露 (Progressive Disclosure)**：HTML 骨架與 PR/Commit 範本抽離至 `references/pof-templates.md`，僅在進入 Phase 2 報告生成階段時隨需加載，降低常駐 Token 消耗。
3. **單檔零依賴報告 (Zero-Dependency Artifact)**：產出的 `pof-report.html` 為單一獨立檔案，內建折疊面板、Trade-off 對照表、Failure Modes 風險矩陣與一鍵複製按鈕。
4. **雙向交付整合 (PR & Commit Ready)**：一鍵匯出結構化 Markdown 供填入 GitHub PR Description 與 Git Commit Message。

---

## 🚀 各平台快速部署指南

### 1. Claude Code CLI 環境
為避免 GitHub 網頁版阻擋隱藏資料夾，本儲存庫將定義檔攤平為 `claude-code-skill.md`。請在專案根目錄建立對應資料夾並複製檔案：

```bash
mkdir -p .claude/skills/pof-reviewer/references
cp claude-code-skill.md .claude/skills/pof-reviewer/SKILL.md
cp references/pof-templates.md .claude/skills/pof-reviewer/references/pof-templates.md
```

**常用指令**：
- `/pof`：啟動階段性交付審查，回答核心四問並生成 `pof-report.html`
- `/pof auth-module`：針對指定模組進行理解力驗證

---

### 2. 對話型 AI 環境（網頁版 Gemini / Gem / Claude Projects / ChatGPT）
1. 將 `chat-skill.md` 的內容貼入對話框或自訂系統指令（System Instructions）。
2. 回答完核心四問進入報告產出階段時，一併上傳或貼入 `references/pof-templates.md`。
3. 說明本次完成的功能或貼上 `git diff`，AI 將依序執行四問引導並產出 `pof-report.html`。

---

### 3. Google ADK (Agent Development Kit) 環境
將 `google-adk/` 資料夾複製到您的 Python 專案中，安裝依賴並設定 `GEMINI_API_KEY` 環境變數：

```bash
pip install -r google-adk/requirements.txt
export GEMINI_API_KEY="your_gemini_api_key_here"
```

```python
from google_adk.agent import root_agent

result = root_agent.run("我剛重構完 API 快取層，請啟動 PoF 審查")
print(result)
```

---

## 📄 授權條款 (License)

本專案採用 **MIT License** 授權釋出，詳見 [LICENSE](LICENSE)。
