---
name: pof-reviewer
description: >-
  當完成階段性功能開發、架構重構，或使用者輸入 `/pof` 要求進行理解力驗證（Proof of Understanding）與交付審核時調用。
  強制引導開發者回答核心四問（Human-in-the-Loop），並產出互動式 `pof-report.html` 與 GitHub PR 敘述模組。
  不適用於純文字錯字修正、單純檔案搬移或小型 Hotfix。
---

# 🧠 Proof of Understanding (PoF) Reviewer Skill

## 📌 1. 觸發時機與目標 (Trigger & Objective)
* **適用情境**：完成新功能開發、系統架構重構、核心模組實作後，或使用者明確輸入 `/pof` 時。
* **不適用情境**：純文書/註解修改、單純格式化、無架構決策的微小 Bugfix（< 10 行變動）。
* **核心目標**：透過強制人類問答驗證開發者對程式碼的「深層理解」與「邊界判斷」，避免盲目交付 AI 產物。

## ⚙️ 2. 輸入參數與隨需加載 (Parameters & Progressive Disclosure)
* **`MAY` 傳入參數**：
  * `scope`: 本次審查的目標模組、Commit 範圍或功能名稱（若未提供，Agent `MUST` 自動從當前 Git diff 或對話脈絡推斷）。
* **`MUST` 隨需加載資源**：
  * 進入 **Phase 2（報告生成）** 時，方加載 `references/pof-templates.md` 取得 HTML 骨架與 PR Markdown 範本（Phase 1 禁止預先載入以節省 Token）。

## 🔄 3. 執行步驟與自主性規範 (Execution & Autonomy)

### Phase 1: 核心四問引導 (Low Autonomy / Human-in-the-Loop)
1. Agent `SHOULD` 先快速檢視近期程式碼異動（如 `git status` / `git diff` 或對話上下文），掌握本次交付脈絡。
2. Agent `MUST` 向使用者提出以下 4 個維度的具體問題（可結合本次專案實作細節微調措辭）：
   - **1. 功能定義 (What did you build?)**：這個模組解決了什麼核心痛點？功能邊界與明確不做的範疇（Non-goals）為何？
   - **2. 架構取捨 (Why this approach & Trade-offs)**：為什麼採用目前的實作方式？過程中放棄了哪些替代方案（Rejected Alternatives）及其代價？
   - **3. 失敗模式 (Under what conditions will it break?)**：系統在哪些極限邊界（如高併發、異常輸入、外部依賴中斷、記憶體/資料量上限）會失效？
   - **4. 經驗累積 (What did you learn?)**：這次實作與 AI 協作過程中，學到了哪些新的架構模式、技術概念或除錯關鍵？
3. **強制確認斷點**：Agent `MUST` 在此步驟完全暫停，等待人類開發者親自回覆上述四問。Agent `MUST NOT` 自行腦補代答或直接跳至 Phase 2。

### Phase 2: 結構化驗證報告產出 (Medium Autonomy)
1. 收到使用者針對四問的回覆後，Agent `MUST` 讀取 `references/pof-templates.md`。
2. 若使用者的回答存在明顯邏輯盲點或過度簡略（例如「不會壞掉」），Agent `SHOULD` 給予精準技術反饋並協助補全 Failure Modes 風險評估，但仍保留使用者的核心原意。
3. Agent `MUST` 依據 `references/pof-templates.md` 規範，在專案目錄生成單一獨立、無外部依賴的 `pof-report.html` 檔案，包含：
   - 專案概述、驗證時間戳記與通過標章
   - 核心四問動態折疊面板（`<details>`）
   - Side-by-side Trade-off 對照表
   - 高/中/低風險分級的 Failure Modes 矩陣
   - 一鍵複製「GitHub PR Description」與「Commit Prompt」的互動按鈕

## 🏁 4. 完成標準 (Definition of Done)
滿足以下所有條件方可結束任務：
- [ ] 1. 已完成 Phase 1 提問並取得人類開發者的實際回覆（未發生 AI 代答）。
- [ ] 2. `pof-report.html` 已成功寫入磁碟，且為單一獨立檔案（無外部 CSS/JS 依賴）。
- [ ] 3. HTML 內的「複製 GitHub PR 模組」與「複製 Commit Prompt」按鈕功能與格式皆符合 `references/pof-templates.md` 規範。
- [ ] 4. 向使用者簡報 `pof-report.html` 產出位置與關鍵風險摘要（不輸出冗長內部指令）。
