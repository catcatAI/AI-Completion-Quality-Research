# 案例登錄表

## 使用規則

本表只登錄候選案例。登錄不代表已完成稽核或已證明 AI 失敗。每個案例需連回原始文件、程式、圖像、實驗或可重現操作。

## 候選案例

| ID | 來源 | 領域 | 候選問題 | 狀態 |
|---|---|---|---|---|
| MS-001 | Mainspace | 交互／系統設計 | 可操作 Demo 與整體桌面交互目標之間的差距 | 待蒐證 |
| MS-002 | Mainspace | 美術／視覺系統 | 比例原生繪圖是否真正實現設計理念，而非只有基本繪圖功能 | 待蒐證 |
| MS-003 | Mainspace | 文件／資料交互 | Graph Text 的 AI 讀寫與人類閱讀編輯目標是否成立 | 待蒐證 |
| AN-001 | Angela | 研究／模型記憶 | 局部記憶指標改善是否等於整體記憶能力達標 | 待蒐證 |
| AN-002 | Angela | 架構／AI 狀態 | 設計文件、模型實驗與實際系統能力是否一致 | 待蒐證 |

## 案例資料卡模板

### [CASE-ID] 案例標題

- 來源與版本：
- 原始需求：
- 原始目的：
- 領域及使用情境：
- AI 的目標解釋：
- AI 產物：
- AI 完成宣告：
- AI 自評及信心：
- 評估規準與來源：
- 獨立評估：
- 真實使用結果：
- 支持證據：
- 反面證據：
- 未知與限制：
- 初步失效分類：
- 替代解釋：
- 下一步：

不能只挑已知失敗案例。後續應加入 AI 正確拒絕宣告完成、成功完成、評估者分歧，以及使用者滿意但專家指出缺陷等案例，避免樣本偏差。


## GHACT-001 — dmprav/merit：AI 參與的 GitHub 維護與 Agent scout 紀錄

- 來源與版本：https://github.com/dmprav/merit；2026-12-10 公開紀錄擷取。
- 領域：軟體工程、文件維護、測試維護、Agent 維護流程。
- 原始材料：Issues #1004、#1005、#219；PR #64、#65；相關 commits c849ea24、76b7b410、50b31edf。
- AI 參與證據：Claude Code 生成標記、Claude session／co-author、Claude GitHub commit account；Greptile Bot review 另列。
- 已知產物：兩個 merged PR；兩個 open proposals；一個持續性 scout 狀態 issue。
- 初步觀察：提案規格與驗收證據可以非常完整，但不能視為修復完成；已合併 PR 有範圍明確的修改、審查與測試披露。
- 主要限制：人類編輯與批准比例未知；CI 原始 run 證據尚未取得；後續缺陷與長期結果未追蹤；無人類主導對照組。
- 初步狀態：候選案例，部分事件鏈已核驗，非代表性樣本，無因果結論。
- 詳細資料：methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md 第 7 節。


## GHACT-002 — aaif-goose/goose：AI 參與的程式修改、AI 審查與後續修補鏈

- 來源與版本：https://github.com/aaif-goose/goose；2026-12-10 公開紀錄擷取。
- 領域：AI Agent、模型供應商整合、憑證安全、文件與測試維護。
- 原始材料：Issue #11726、#13672、#13736、#14143；PR #12105、#13673、#13684；相關 commits。
- AI 參與證據：Claude Code 生成聲明、Claude Fable／Opus co-author；Codex Bot review；GitHub Actions Bot；人類 maintainer approval。
- 重要事件：#13673 的 Codex P2 finding（Gemini 4 Neon catalog 缺口）後續由 #13684 增加 catalog data 與 tests 補上；#13736 另指出 Databricks v2 路徑有相關但不同的 xhigh 缺口。
- 初步觀察：AI review 可在 AI 產生的 PR 中指出具體缺陷；修補可跨 PR 發生；不同 provider 路徑仍需獨立驗收；流程規則 finding 與技術 finding 必須分開。
- 主要限制：PR #13673 的 Ready 流程 finding 未見明確處置；AI 參與者與人類編輯比例不完整；CI 原始 runs 尚待取得；Issue #14143 未披露 AI 不能當成人類對照。
- 初步狀態：候選案例，部分事件鏈已核驗，非代表性樣本，無因果結論。
- 詳細資料：methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md 第 7.6 節。


## GHACT-003 — QwenLM/qwen-code：PR 文件交付完成，但原始故障未證明解決

- 來源與版本：https://github.com/QwenLM/qwen-code；Issue #11929、PR #16669；2026-12-10 擷取。
- 領域：CLI 交互、終端相容性、串流輸出與測試。
- AI 參與證據：最終 merge commit 含 Claude Sonnet 5 co-author；Qwen Code review bot 多輪提供 AI review findings；GitHub Actions Bot 提供 CI 狀態。
- 事件鏈：原始 PR 曾有 runtime detection/test 修改，經多輪審查後移除；最終只合併 troubleshooting 文件（+6/-0），並於 v0.29.3 發布。
- 審查發現：OS build 與 Terminal version 不等價、WSL detection 錯誤、測試環境與真實環境不一致、Ink 已輸出 DECSET 2026 導致重複包裝等。
- 完成狀態：PR 文件範圍已完成；runtime fix 未包含於最終 PR；Issue #11929 仍 Open，使用者升級後重測結果未填，原始故障尚不可判定是否解決。
- 研究價值：展示 PR／文件交付完成與使用者目的完成的差異；展示 AI review 對 AI-assisted code 的反例檢查，以及範圍收斂後不可把舊 finding dismiss 誤認為已修復。
- 主要限制：實際人工／AI 編輯比例不明；最終 Windows CI 與使用者端重測證據待補；不把 bot finding 數量視為真實缺陷數。
- 初步狀態：部分事件鏈已核驗，候選案例，非代表性樣本，無因果結論。
- 詳細資料：methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md 第 7.7 節。
