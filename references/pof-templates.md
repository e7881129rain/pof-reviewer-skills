# 📦 PoF Reviewer Templates (`references/pof-templates.md`)

本檔案僅於 `pof-reviewer` 進入 **Phase 2（報告生成階段）** 時隨需加載。

---

## 1. `pof-report.html` 標準單檔骨架

Agent `MUST` 產出具備以下結構與完整前端互動腳本的單一 HTML 檔案（將 `{{PLACEHOLDER}}` 替換為實際內容）：

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PoF Report - {{PROJECT_NAME}}</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --border: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --high: #ef4444;
      --med: #f59e0b;
      --low: #10b981;
    }
    * { box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      max-width: 920px;
      margin: 0 auto;
      padding: 2rem 1rem;
    }
    header {
      border-bottom: 1px solid var(--border);
      padding-bottom: 1.25rem;
      margin-bottom: 1.5rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .badge {
      background: rgba(16, 185, 129, 0.15);
      color: var(--low);
      border: 1px solid var(--low);
      padding: 0.25rem 0.75rem;
      border-radius: 999px;
      font-size: 0.85rem;
      font-weight: 600;
    }
    details {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1rem 1.25rem;
      margin-bottom: 1rem;
    }
    summary {
      font-weight: 700;
      font-size: 1.05rem;
      cursor: pointer;
      color: var(--accent);
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 0.75rem;
      font-size: 0.95rem;
    }
    th, td {
      border: 1px solid var(--border);
      padding: 0.65rem 0.85rem;
      text-align: left;
    }
    th { background: rgba(15, 23, 42, 0.6); }
    .risk-high { color: var(--high); font-weight: 700; }
    .risk-med  { color: var(--med); font-weight: 700; }
    .risk-low  { color: var(--low); font-weight: 700; }
    .actions {
      margin-top: 2rem;
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
    }
    button {
      background: var(--accent);
      color: #0f172a;
      border: none;
      padding: 0.65rem 1.2rem;
      border-radius: 6px;
      font-weight: 700;
      cursor: pointer;
    }
    button.secondary {
      background: var(--card);
      color: var(--text);
      border: 1px solid var(--border);
    }
    button:hover { opacity: 0.9; }
    #toast {
      margin-top: 0.75rem;
      color: var(--low);
      font-size: 0.9rem;
      min-height: 1.4em;
    }
  </style>
</head>
<body>
  <header>
    <div>
      <h1 style="margin:0; font-size:1.5rem;">🧠 Proof of Understanding (PoF)</h1>
      <p style="margin:0.25rem 0 0; color:var(--muted);">專案/模組：{{PROJECT_NAME}} ｜ 驗證時間：{{TIMESTAMP}}</p>
    </div>
    <span class="badge">✅ Human Verified</span>
  </header>

  <details open>
    <summary>🎯 1. 功能定義 (What did you build?)</summary>
    <div style="margin-top:0.75rem;">{{Q1_CONTENT_HTML}}</div>
  </details>

  <details open>
    <summary>⚖️ 2. 架構取捨 (Why this approach & Trade-offs)</summary>
    <table>
      <thead>
        <tr>
          <th>選擇方案 (Chosen)</th>
          <th>棄用方案 (Rejected)</th>
          <th>決策關鍵理由 (Rationale)</th>
        </tr>
      </thead>
      <tbody>
        {{Q2_TRADEOFF_ROWS_HTML}}
      </tbody>
    </table>
  </details>

  <details open>
    <summary>⚠️ 3. 失敗模式 (Conditions to Break / Failure Modes)</summary>
    <table>
      <thead>
        <tr>
          <th>風險等級</th>
          <th>極限觸發條件</th>
          <th>影響範疇與緩解策略</th>
        </tr>
      </thead>
      <tbody>
        {{Q3_FAILURE_ROWS_HTML}}
      </tbody>
    </table>
  </details>

  <details open>
    <summary>💡 4. 經驗累積 (Key Implementation Learnings)</summary>
    <div style="margin-top:0.75rem;">{{Q4_CONTENT_HTML}}</div>
  </details>

  <div class="actions">
    <button onclick="copyText('pr-template', '已複製 GitHub PR Description 模組！')">📋 一鍵複製 GitHub PR 模組</button>
    <button class="secondary" onclick="copyText('commit-template', '已複製 Commit Prompt 摘要！')">🔖 一鍵複製 Commit 摘要</button>
  </div>
  <div id="toast"></div>

  <textarea id="pr-template" style="display:none;">{{PR_MARKDOWN_CONTENT}}</textarea>
  <textarea id="commit-template" style="display:none;">{{COMMIT_SUMMARY_CONTENT}}</textarea>

  <script>
    function copyText(elementId, message) {
      const text = document.getElementById(elementId).value;
      navigator.clipboard.writeText(text).then(() => {
        document.getElementById('toast').textContent = '✅ ' + message;
        setTimeout(() => { document.getElementById('toast').textContent = ''; }, 3000);
      });
    }
  </script>
</body>
</html>
```

---

## 2. GitHub PR Description 輸出範本 (`{{PR_MARKDOWN_CONTENT}}`)

```markdown
## 📜 Proof of Understanding (PoF)

### 🎯 1. What did you build?
- [簡短描述產出的功能、解決的痛點與明確功能邊界]

### ⚖️ 2. Why this approach & Trade-offs
| 選擇方案 (Chosen) | 棄用方案 (Rejected) | 決策關鍵理由 (Rationale) |
|---|---|---|
| [方案 A] | [方案 B] | [Trade-off 考量] |

### ⚠️ 3. Conditions to Break (Failure Modes)
- 🔴 **[極限情境 1]**: [壞掉條件與影響範疇]
- 🟡 **[極限情境 2]**: [預期邊界與潛在瓶頸]
- 🟢 **[低風險邊界 3]**: [已知限制與容錯機制]

### 💡 4. Key Implementation Learnings
- [從本次實作與 AI 協作中學到的架構知識/除錯技巧]
```

---

## 3. Commit 摘要範本 (`{{COMMIT_SUMMARY_CONTENT}}`)

```text
feat({{SCOPE}}): {{SHORT_SUMMARY}}

[PoF Verified]
- Core: {{ONE_LINE_WHAT}}
- Trade-off: {{ONE_LINE_TRADEOFF}}
- Risk Boundary: {{ONE_LINE_RISK}}
```
