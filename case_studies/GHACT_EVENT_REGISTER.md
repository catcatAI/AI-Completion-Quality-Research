# GHACT-01 事件級資料登錄表

**版本：** 0.1.0  
**資料擷取基準日：** 2026-12-11（本輪即時重核）  
**狀態：** 探索性登錄；非統計樣本；每列仍需追蹤後續結果  
**目前盤點：** 4 repositories、12 events；不代表每個事件均已完成重新核驗或可計算成功率。

## 編碼說明

- **H/A/HA/B/U**：分別代表可證實人類主導、AI 主導、人機共同、自動化／Bot、不明。U 不代表人類。
- **E1**：直接 AI 披露或可核對 AI 身分／session。**E2**：工作流程或 bot 證據。**E0**：未取得來源證據。
- 「事件狀態」區分提案、測試證據、已合併交付、持續維護及尚不可判定。
- 「完成判定」只針對該列事件的明確範圍，不外推整個專案或原始使用者目的。

| Event ID | Repository / Source | Event type | Source classification | Evidence | Event status | Completion judgment | Key missing evidence |
|---|---|---|---|---|---|---|---|
| GHACT-MERIT-001 | dmprav/merit Issue #1004 | Provider accounting defect proposal | A/HA unresolved | E1 Claude Code disclosure; linked Claude commit | Created 2026-12-09; Open; 0 comments; agent:ready; no implementation PR identified in targeted search/latest PR inventory | gap_confirmed at current-main source level: current provider-request.server.ts blob `69f92fae` still calls `attempt.record(metadata)` directly (lines 61–69), without normalizing cachedInputTokens when total input is missing; the linked Claude branch commit adds a failing integration test, not the fix | Fix implementation PR, passing regression test, settled-row evidence and post-merge verification |
| GHACT-MERIT-002 | dmprav/merit Issue #1005 | PDF authorization test-gap proposal | A/HA unresolved | E1 Claude Code disclosure; surviving mutation evidence | Created 2026-12-10; Open; 0 comments; agent:ready; no implementation PR identified in targeted search/latest PR inventory | gap_confirmed at current-main source/test-coverage level: current application-pdf.ts blob `1197d961` still uses `work_on_grants` at both read and upload access queries (lines 45–78); issue's surviving mutation shows the existing 56 integration tests pass under the permission mutation while the target non-manager case is untested. This is a test-coverage gap, not proof of an active PDF authorization leak | Committed regression tests for member/reviewer read and upload denial, mutation rerun, CI and merge |
| GHACT-MERIT-003 | dmprav/merit Issue #219 | Recurring agent scout state | A/B/HA unresolved | E1 Claude Code disclosure; E2 Antigravity for GitHub app attribution; 298 comments with structured scout-state snapshots | Ongoing maintenance record; 298 sequenced comments (seq 1–298, no gaps): 116 start, 181 advance, 1 rollback; 75 start transitions carry unique claim IDs; 41 start transitions (seq 1–167, legacy/multi-area format) have no per-target claim/startedAt; snapshots also carry per-area lastRunAt and selected lastCommitSha/lastPrNumber fields | 尚不可判定：這比單純留言數多出可稽核的狀態中繼資料，部分 advance comments 也記錄掃描發現及略過理由；但 state transitions 仍不是 298 independent runs，startedAt/claim snapshots 也不能替代 scheduler／agent raw execution trace。seq 125 明示 Haiku dispatcher runs rollback for Opus re-audit，僅能證明記錄了回退要求，不能證明 Opus 獨立重審結果 | Run-to-PR mapping, scheduler/agent logs, raw model/tool traces, actual artifact/PR outcomes, human oversight and rollback disposition |
| GHACT-MERIT-004 | dmprav/merit PR #64 | Documentation maintenance | HA provisional | E1 Claude Code session/co-author; E2 Verify workflow | Merged 2026-11-13; 2 docs files, +6/-4; Verify success; Deferred verification full-ready failed | Package tests, build, static checks, tooling self-tests, security checks and source-modifying probes succeeded; Runtime suites failed with 20 Storybook/browser cases. Docs PR itself merged, but broader full-ready verification was not green; no basis to attribute browser failures to docs-only diff | Post-merge docs defects; baseline/re-run evidence to determine whether browser failures pre-existed |
| GHACT-MERIT-005 | dmprav/merit PR #65 | Authorization test maintenance | HA provisional | E1 Claude Code session/co-author; E2 Verify workflow and source-modifying probes | Merged 2026-11-13; 2 test files, +110/-132; Verify success; Deferred verification full-ready failed | Package tests/build/static checks/tooling/security/source-modifying probes succeeded; five manual mutations each fail an access test; author explicitly says persisted integration suites were not run. Runtime suites failed with 19 Storybook/browser cases. Do not call full-ready CI green or infer all persisted authorization paths were tested | Persisted integration suite follow-up; baseline/re-run evidence for browser failures; owner decision on duplicated organization tests |
| GHACT-GOOSE-001 | aaif-goose/goose PR #13673 | Gemini 4 thinking-level provider fix | HA provisional | E1 Claude Code + Claude co-author; E2 Codex review and maintainer approval | Merged 2026-11-20; CI, unused-dependency and MCP conformance checks success; Live Provider Tests skipped | Codex review 提出 P2：Neon catalog 缺失，後由 #13684 補上；另提出 P1：PR 缺 Ready issue／明確 maintainer direction，現有可見紀錄未找到明確處置。PR 自述 unit tests/fmt/clippy 通過；Live Provider Tests skipped；後續 Databricks placeholder path 仍有缺口（#13736） | Raw CI logs; live Google provider request; P1 process finding disposition |
| GHACT-GOOSE-002 | aaif-goose/goose PR #13684 | Gemini 4 Neon catalog addition | HA provisional | E1 Claude Code + co-author; E2 Codex review; human approval | Merged 2026-11-20; CI, MCP conformance and Live Provider Tests success | Catalog entry and Databricks model-name mapping tests added; Codex review reported no findings; this addresses #13673's catalog P2 but not its separate Ready-issue process finding; later #13736 identifies a separate placeholder-path defect not covered by this PR | Raw live Databricks workspace verification; follow-up #13736 outcome |
| GHACT-GOOSE-003 | aaif-goose/goose PR #12105 | GCP ADC credential continuity | HA provisional | E1 Claude Fable co-author; E2 Codex review; human approval | Merged 2026-12-02; CI, Live Provider Tests, MCP conformance and docs preview success | PR 範圍有 focused tests/build/lint 與 Live Provider Tests 證據；不能外推所有 ADC／workspace 情境 | Raw CI logs, post-release identity regressions |
| GHACT-GOOSE-004 | aaif-goose/goose Issue #14143 | ACP steering interoperability proposal | U (undisclosed) | E0 AI-use disclosure not found; human account and maintainer response only | Open proposal | 尚不可判定來源；不得列為 H 對照 | Authoring provenance, implementation outcome, related PR |
| GHACT-GOOSE-005 | aaif-goose/goose Issue #13736 | Databricks Gemini 4 Neon Max→xhigh routing | HA provisional (AI use in linked PR chain; issue author provenance not independently established) | E1 linked prior AI-assisted PRs #13673/#13684; issue contains source-level reproduction; E2 current main blob `8dcb05b7` still replaces service model with `model-service` in `databricks_v2.rs` (lines 400–408) | Open; assigned to michaelneale; one volunteer comment (Luxe7) offers to implement after Ready; no implementation PR found; no Databricks workspace validation | T is explicit and source-level cause remains present in current main; no A that implements fix, so current issue target gap_confirmed at repository-source level; live Databricks runtime effect remains unverified. Volunteer scope explicitly includes a local gateway request test and preserving explicit user `thinking_config` overrides, while stating workspace verification has not been done | Implementation PR, gateway request regression test, preserved explicit user overrides, live Databricks workspace verification, maintainer Ready decision |
| GHACT-QWEN-001 | QwenLM/qwen-code Issue #11929 → PR #16669 | Windows Terminal streaming flicker | HA provisional | E1 Claude Sonnet co-author; E2 multi-round Qwen review bot, maintainer review, exact-head CI | PR merged 2026-12-02; final diff docs-only (+6/−0); released v0.29.3; Linux CI success, Windows test skipped; original Issue remains Open (last issue update 2026-11-08) | PR-local documentation T↔A is supported as aligned, but exact-final-head human review is not established: human approval reviewed prior docs-only head 90db7875; final head 6715ef1 added Risk & Scope/merged main, and exact-head Qwen Pull Request Review run 46857800851 failed in review-pr. Exact-head Qwen Code CI and Managed Agent gate succeeded. Original user symptom T↔A remains unknown/unverified. The reporter's 2026-09-15 comment says conhost also flickers, but the WT 1.24.11911.0 result is literally left as `〔闪屏消失 / 闪屏依旧——按实际结果二选一〕`; this is an unfilled template, not a retest result. PR #16669 itself states flicker was not verified on real Windows Terminal. Intermediate code attempt had reviewer-confirmed OS-build/terminal-version mismatch, WSL detection errors and duplicate DECSET wrapper; those changes were removed before merge. | A completed WT 1.24 result (not a placeholder), real Windows Terminal reproduction, post-release symptom report, independent user confirmation and Issue disposition |
| GHACT-QALGO-001 | alinademi/quantum-algos Issue #536 | Map control boundary accessibility fix | HA (GPT implementation; Claude sync; Claude Fable observer) | E1 ChatGPT Codex Connector Lock/Unlock comments and commit; Claude Fable observer report (self-reported); E2 exact-SHA GitHub Actions | Closed; merged into main via `55ede65...`; exact-SHA CI success | 限定 T↔A 支持 aligned：WCAG boundary contrast、focus/state、4 widths × 2 themes；8 regression tests；negative control | No independent human/accessibility expert or end-user validation; no long-term regression data; AI observer independence is procedural, not external validity |

## 初步可比群組

目前不能計算 AI vs human 成功率。只能先建立以下候選對照：

1. **提案品質 vs 實際完成**：MERIT-001/002 與 MERIT-004/005。
2. **AI coder → AI reviewer → follow-up repair**：GOOSE-001 → GOOSE-002。
3. **功能修復與多路徑覆蓋**：GOOSE-001/002 與 Issue #13736。
4. **局部交付 vs 原始目的**：QWEN-001 與原始 Issue #11929。
5. **上游能力補齊 vs 整合路徑缺口**：GOOSE-001/002 的 Gemini 4 thinking level 與 catalog 變更，仍未覆蓋 Databricks v2 placeholder 路徑（GOOSE-005）。
6. **持續性 Agent 維護**：MERIT-003，需將 298 comments 聚合成獨立 scout run，而非按留言計數。
7. **有界 UI 可及性目標的完整 T↔A 鏈**：QALGO-001，具明確量化準則、negative control、exact-SHA AI observer review 與 CI；但仍缺獨立人類專家及使用者驗收。

## 不可做的推論

- 不得將 U／未披露事件算成人類主導。
- 不得將所有 Claude co-author 事件都視為 AI 主導；co-author 只證明 AI 參與，不證明決策權與工作比例。
- 不得把 Bot review 的無 findings 等同沒有缺陷。
- 不得把 PR merged、release、CI success 或 coverage 100% 單獨視為原始目的完成。
- 不得將同一事件鏈的 Issue、PR、Commit、review 分別計成獨立成功案例。
- 不得由這四個專案推論整體 AI coding 水準或因果效果。

## 下一輪資料補齊優先序

1. QWEN #11929：追蹤回報者是否補上 WT 1.24 實際重測及原始 Issue 是否關閉。
2. GOOSE #13736：追蹤是否轉 Ready、建立 implementation PR、加入 gateway request regression test，並取得 Databricks workspace 驗證。
3. MERIT #1004/#1005：追蹤 implementation PR、修復測試及 mutation rerun。
4. MERIT #219：將 298 state transitions 映射至可識別的 scout runs、PR／commit 產物及人類監督。
5. 逐筆重核尚未直接重讀的 GOOSE／QWEN 事件，避免將舊登錄當作已重新驗證。
6. 建立可直接證實人類主導的對照事件；未披露不是人類證據。


## 2026-12-11 即時重核補充

本節記錄本輪對 GitHub 現況及原始資料的重新讀取；不覆蓋前述歷史快照。

### QWEN #11929 → #16669
- 重新讀取 Issue #11929 的兩則留言。第一則（2026-09-15）雖稱已由 Windows Terminal 1.12 升級至 1.24.11911.0，但結果欄仍保留「〔閃屏消失 / 閃屏依舊——按實際結果二選一〕」模板文字，沒有實際選項或結果。因此不能把它編碼成已完成 WT 1.24 重測。
- 同一留言新增 conhost 對照：回報者稱 conhost 也有閃屏。這是回報者自述的對照結果，尚無原始錄影、環境重現或獨立確認；可作機制線索，不足以單獨證明根因。
- 第二則留言（2026-11-08）連結 PR #16669，明確說 flicker 本身未在真實 Windows Terminal 驗證。PR 已合併並釋出文件，但原始使用者症狀 T 仍 unknown/unverified，Issue 仍 Open。
- 研究修正：不能只寫「WT 1.24 retest placeholder」而略過具體原因；應記錄這是留言中的未填模板，而非負向或正向測試結果。

### GOOSE #13736
- 重新讀取 Issue、全部留言及 current-main 檔案。Issue 仍 Open，指派給 michaelneale；唯一留言由 Luxe7 提出待 Ready 後接手，計畫加入 Neon Max local gateway request test 並保留明確 user thinking_config override，且明示尚未在 Databricks workspace 驗證。
- Current-main databricks_v2.rs blob SHA 8dcb05b7a0fc3ccc2620f3567122329a4faae494；stream_mlflow_chat_completions 仍將 model-service 的 format_config.model_name 改成 "model-service"，之後再建立 request payload。這支持 repository-source 層級的缺口仍存在；不等於已觀察到真實 workspace 的 runtime 行為。
- 本輪沒有找到 implementation PR；維持 gap_confirmed（source-level），runtime unknown。

### MERIT #1004 / #1005
- #1004 於 2026-12-09 建立，#1005 於 2026-12-10 建立；兩者目前均 Open、0 comments、帶 agent:ready 標籤。
- #1004 current-main provider-request.server.ts blob SHA 69f92fae99c6bfa163521a1630a035163272ad40；recordReplyMetadata 仍直接呼叫 attempt.record(metadata)，尚未依 issue 提案將 cached input count 在 total input 缺失時正規化。
- #1005 current-main application-pdf.ts blob SHA 1197d961538c19ae10180bb084ae25d1b2043118；read 與 round-upload access query 仍以 work_on_grants 作為 authority。Issue 附的 surviving mutation 顯示既有 56 tests 在權限字串被改弱時仍通過，但目標非 manager probe 失敗。
- 本輪 targeted issue/PR search 與最新 PR inventory 未找到這兩個任務的 implementation PR。#1005 僅是測試覆蓋缺口證據，不得改寫成已證實的生產資料外洩。

### MERIT #219 scout state trace
- 重新讀取全部 298 則留言；seq 1–298 連續，沒有缺號。事件類型計數仍為 116 start、181 advance、1 rollback。這些是 state transition/comment counts，不是獨立 run 數。
- state v2 JSON 除 cursor／target 外，部分記錄含 startedAt、claim、lastRunAt、lastCommitSha、lastPrNumber；advance comment 也有掃描發現及 skipped/minor 理由。這表示它不是純粹無內容的游標流水帳，已保存部分結構化執行狀態及結果摘要。
- 但 snapshots 會重複包含多個 area 的舊狀態，claim／commit／PR 欄位並非每則 comment 都代表新 run；不能從 298 則留言或欄位數量反推獨立執行次數，也不能一對一還原 run→artifact。
- seq 125 的 rollback 明示「runs from a Haiku dispatcher, re-audit on Opus」。它能證明系統記錄了一次要求回退／重新審查的決策，不能證明 Opus 實際完成獨立重審或其判定正確。
- 目前 T↔A 仍 unknown：durable scout-state 更新與部分掃描結果摘要可觀察，但實際 run trace、工具呼叫、完整產物關聯及人類監督鏈仍不足。

### 本輪方法性收斂
- QWEN：文件 PR 的 T 與原始 flicker 症狀 T 分開；WT 1.24 測試沒有可用結果。
- GOOSE：source-level 缺口可確認，workspace runtime 尚未驗證。
- MERIT #1004：provider settlement behavior 尚未修復；#1005：明確的 regression-test coverage gap，不等於當前 access leak。
- MERIT #219：state transitions、run、artifact、human oversight 是不同觀察層；只有有界 T↔A 能承擔結果判定。
