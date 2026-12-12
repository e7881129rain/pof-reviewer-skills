from datetime import datetime
from pathlib import Path
from typing import Dict, List


def load_pof_templates() -> str:
    """隨需加載 references/pof-templates.md 範本內容（僅於 Phase 2 調用）。"""
    template_path = Path(__file__).resolve().parent.parent / "references" / "pof-templates.md"
    if not template_path.exists():
        return "Error: references/pof-templates.md not found."
    return template_path.read_text(encoding="utf-8")


def generate_pof_report_file(
    project_name: str,
    scope: str,
    what_built: str,
    tradeoffs: List[Dict[str, str]],
    failure_modes: List[Dict[str, str]],
    learnings: str,
    output_path: str = "pof-report.html",
) -> str:
    """依據人類開發者回答的核心四問，生成單一獨立的 pof-report.html 驗證報告。

    Args:
        project_name: 專案或模組名稱。
        scope: Commit scope 標籤（例如 auth, api, ui）。
        what_built: 第一問（功能定義與邊界）。
        tradeoffs: 第二問列表，每項包含 chosen, rejected, rationale。
        failure_modes: 第三問列表，每項包含 level (high/med/low), condition, impact。
        learnings: 第四問（實作與協作心得）。
        output_path: 輸出的 HTML 檔案路徑，預設為 pof-report.html。
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    tradeoff_rows_html = ""
    tradeoff_md_rows = ""
    for item in tradeoffs:
        chosen = item.get("chosen", "")
        rejected = item.get("rejected", "")
        rationale = item.get("rationale", "")
        tradeoff_rows_html += (
            f"<tr><td>{chosen}</td><td>{rejected}</td><td>{rationale}</td></tr>\n"
        )
        tradeoff_md_rows += f"| {chosen} | {rejected} | {rationale} |\n"

    failure_rows_html = ""
    failure_md_lines = ""
    level_map = {
        "high": ("risk-high", "🔴 高風險"),
        "med": ("risk-med", "🟡 中風險"),
        "low": ("risk-low", "🟢 低風險"),
    }
    for fm in failure_modes:
        lvl = fm.get("level", "med").lower()
        css_cls, label = level_map.get(lvl, ("risk-med", "🟡 中風險"))
        cond = fm.get("condition", "")
        impact = fm.get("impact", "")
        failure_rows_html += (
            f'<tr><td class="{css_cls}">{label}</td><td>{cond}</td><td>{impact}</td></tr>\n'
        )
        emoji = label.split()[0]
        failure_md_lines += f"- {emoji} **{cond}**: {impact}\n"

    pr_markdown = (
        f"## 📜 Proof of Understanding (PoF)\n\n"
        f"### 🎯 1. What did you build?\n"
        f"- {what_built}\n\n"
        f"### ⚖️ 2. Why this approach & Trade-offs\n"
        f"| 選擇方案 (Chosen) | 棄用方案 (Rejected) | 決策關鍵理由 (Rationale) |\n"
        f"|---|---|---|\n"
        f"{tradeoff_md_rows.strip()}\n\n"
        f"### ⚠️ 3. Conditions to Break (Failure Modes)\n"
        f"{failure_md_lines.strip()}\n\n"
        f"### 💡 4. Key Implementation Learnings\n"
        f"- {learnings}"
    )

    first_tradeoff = tradeoffs[0]["chosen"] if tradeoffs else "N/A"
    first_risk = failure_modes[0]["condition"] if failure_modes else "N/A"
    commit_summary = (
        f"feat({scope}): implement {project_name}\n\n"
        f"[PoF Verified]\n"
        f"- Core: {what_built[:80]}\n"
        f"- Trade-off: {first_tradeoff}\n"
        f"- Risk Boundary: {first_risk}"
    )

    html_content = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PoF Report - {project_name}</title>
  <style>
    :root {{
      --bg: #0f172a; --card: #1e293b; --border: #334155;
      --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8;
      --high: #ef4444; --med: #f59e0b; --low: #10b981;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg); color: var(--text); line-height: 1.6;
      max-width: 920px; margin: 0 auto; padding: 2rem 1rem;
    }}
    header {{
      border-bottom: 1px solid var(--border); padding-bottom: 1.25rem;
      margin-bottom: 1.5rem; display: flex; justify-content: space-between;
      align-items: center; flex-wrap: wrap; gap: 1rem;
    }}
    .badge {{
      background: rgba(16, 185, 129, 0.15); color: var(--low);
      border: 1px solid var(--low); padding: 0.25rem 0.75rem;
      border-radius: 999px; font-size: 0.85rem; font-weight: 600;
    }}
    details {{
      background: var(--card); border: 1px solid var(--border);
      border-radius: 8px; padding: 1rem 1.25rem; margin-bottom: 1rem;
    }}
    summary {{ font-weight: 700; font-size: 1.05rem; cursor: pointer; color: var(--accent); }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 0.75rem; font-size: 0.95rem; }}
    th, td {{ border: 1px solid var(--border); padding: 0.65rem 0.85rem; text-align: left; }}
    th {{ background: rgba(15, 23, 42, 0.6); }}
    .risk-high {{ color: var(--high); font-weight: 700; }}
    .risk-med  {{ color: var(--med); font-weight: 700; }}
    .risk-low  {{ color: var(--low); font-weight: 700; }}
    .actions {{ margin-top: 2rem; display: flex; gap: 1rem; flex-wrap: wrap; }}
    button {{
      background: var(--accent); color: #0f172a; border: none;
      padding: 0.65rem 1.2rem; border-radius: 6px; font-weight: 700; cursor: pointer;
    }}
    button.secondary {{ background: var(--card); color: var(--text); border: 1px solid var(--border); }}
    #toast {{ margin-top: 0.75rem; color: var(--low); font-size: 0.9rem; min-height: 1.4em; }}
  </style>
</head>
<body>
  <header>
    <div>
      <h1 style="margin:0; font-size:1.5rem;">🧠 Proof of Understanding (PoF)</h1>
      <p style="margin:0.25rem 0 0; color:var(--muted);">專案/模組：{project_name} ｜ 驗證時間：{timestamp}</p>
    </div>
    <span class="badge">✅ Human Verified</span>
  </header>
  <details open>
    <summary>🎯 1. 功能定義 (What did you build?)</summary>
    <div style="margin-top:0.75rem;"><p>{what_built}</p></div>
  </details>
  <details open>
    <summary>⚖️ 2. 架構取捨 (Why this approach & Trade-offs)</summary>
    <table>
      <thead><tr><th>選擇方案 (Chosen)</th><th>棄用方案 (Rejected)</th><th>決策關鍵理由 (Rationale)</th></tr></thead>
      <tbody>{tradeoff_rows_html}</tbody>
    </table>
  </details>
  <details open>
    <summary>⚠️ 3. 失敗模式 (Conditions to Break / Failure Modes)</summary>
    <table>
      <thead><tr><th>風險等級</th><th>極限觸發條件</th><th>影響範疇與緩解策略</th></tr></thead>
      <tbody>{failure_rows_html}</tbody>
    </table>
  </details>
  <details open>
    <summary>💡 4. 經驗累積 (Key Implementation Learnings)</summary>
    <div style="margin-top:0.75rem;"><p>{learnings}</p></div>
  </details>
  <div class="actions">
    <button onclick="copyText('pr-template', '已複製 GitHub PR Description 模組！')">📋 一鍵複製 GitHub PR 模組</button>
    <button class="secondary" onclick="copyText('commit-template', '已複製 Commit Prompt 摘要！')">🔖 一鍵複製 Commit 摘要</button>
  </div>
  <div id="toast"></div>
  <textarea id="pr-template" style="display:none;">{pr_markdown}</textarea>
  <textarea id="commit-template" style="display:none;">{commit_summary}</textarea>
  <script>
    function copyText(elementId, message) {{
      const text = document.getElementById(elementId).value;
      navigator.clipboard.writeText(text).then(() => {{
        document.getElementById('toast').textContent = '✅ ' + message;
        setTimeout(() => {{ document.getElementById('toast').textContent = ''; }}, 3000);
      }});
    }}
  </script>
</body>
</html>"""

    out = Path(output_path)
    out.write_text(html_content, encoding="utf-8")
    return f"Successfully generated PoF report at: {out.resolve()}"
