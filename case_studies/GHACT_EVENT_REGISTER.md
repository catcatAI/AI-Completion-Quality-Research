# GHACT-01 事件級資料登錄表

**版本：** 0.1.0  
**資料擷取基準日：** 2026-12-11  
**狀態：** 探索性登錄；非統計樣本；每列仍需追蹤後續結果  
**目前盤點：** 4 repositories、12 events；不代表每個事件均已完成重新核驗或可計算成功率。

## 編碼說明

- **H/A/HA/B/U**：分別代表可證實人類主導、AI 主導、人機共同、自動化／Bot、不明。U 不代表人類。
- **E1**：直接 AI 披露或可核對 AI 身分／session。**E2**：工作流程或 bot 證據。**E0**：未取得來源證據。
- 「事件狀態」區分提案、測試證據、已合併交付、持續維護及尚不可判定。
- 「完成判定」只針對該列事件的明確範圍，不外推整個專案或原始使用者目的。

| Event ID | Repository / Source | Event type | Source classification | Evidence | Event status | Completion judgment | Key missing evidence |
|---|---|---|---|---|---|---|---|
| GHACT-MERIT-001 | dmprav/merit Issue #1004 | Provider accounting defect proposal | A/HA unresolved | E1 Claude Code disclosure; linked Claude commit | Open; agent:ready; Claude-authored failing-test-only commit c849ea24 exists on feature branch, no fix/implementation PR | gap_confirmed at current-main source level: current provider-request.server.ts still records partial metadata without normalizing cachedInputTokens when total input is missing; branch commit adds only failing integration test, not fix | Fix implementation PR, passing regression test, settled-row evidence and post-merge verification |
| GHACT-MERIT-002 | dmprav/merit Issue #1005 | PDF authorization test-gap proposal | A/HA unresolved | E1 Claude Code disclosure; surviving mutation evidence | Open; agent:ready; no implementation PR found | gap_confirmed at current-main source/test-coverage level: both PDF access queries still require work_on_grants; issue's surviving mutation shows existing integration suite passes while the target non-manager case is untested | Committed regression tests for member/reviewer read and upload denial, mutation rerun, CI and merge |
| GHACT-MERIT-003 | dmprav/merit Issue #219 | Recurring agent scout state | A/B/HA unresolved | E1 Claude Code disclosure; 298 comments with scout state | Ongoing maintenance record; 298 sequenced state comments (seq 1–298, no gaps): 116 start, 181 advance, 1 rollback; not 298 independent runs | 尚不可判定：持續 scout state／cursor 更新可觀察，但不能把留言數或 state transitions 當成完成產物數；seq 125 records rollback from Haiku-dispatched runs for Opus re-audit | Run-to-PR mapping, scheduler/agent logs, actual artifact/PR outcomes, human oversight and rollback rationale |
| GHACT-MERIT-004 | dmprav/merit PR #64 | Documentation maintenance | HA provisional | E1 Claude Code session/co-author; E2 Verify workflow | Merged 2026-11-13; 2 docs files, +6/-4; Verify success; Deferred verification full-ready failed | Package tests, build, static checks, tooling self-tests, security checks and source-modifying probes succeeded; Runtime suites failed with 20 Storybook/browser cases. Docs PR itself merged, but broader full-ready verification was not green; no basis to attribute browser failures to docs-only diff | Post-merge docs defects; baseline/re-run evidence to determine whether browser failures pre-existed |
| GHACT-MERIT-005 | dmprav/merit PR #65 | Authorization test maintenance | HA provisional | E1 Claude Code session/co-author; E2 Verify workflow and source-modifying probes | Merged 2026-11-13; 2 test files, +110/-132; Verify success; Deferred verification full-ready failed | Package tests/build/static checks/tooling/security/source-modifying probes succeeded; five manual mutations each fail an access test; author explicitly says persisted integration suites were not run. Runtime suites failed with 19 Storybook/browser cases. Do not call full-ready CI green or infer all persisted authorization paths were tested | Persisted integration suite follow-up; baseline/re-run evidence for browser failures; owner decision on duplicated organization tests |
| GHACT-GOOSE-001 | aaif-goose/goose PR #13673 | Gemini 4 thinking-level provider fix | HA provisional | E1 Claude Code + Claude co-author; E2 Codex review and maintainer approval | Merged 2026-11-20; CI, unused-dependency and MCP conformance checks success; Live Provider Tests skipped | Codex review 提出 P2：Neon catalog 缺失，後由 #13684 補上；另提出 P1：PR 缺 Ready issue／明確 maintainer direction，現有可見紀錄未找到明確處置。PR 自述 unit tests/fmt/clippy 通過；Live Provider Tests skipped；後續 Databricks placeholder path 仍有缺口（#13736） | Raw CI logs; live Google provider request; P1 process finding disposition |
| GHACT-GOOSE-002 | aaif-goose/goose PR #13684 | Gemini 4 Neon catalog addition | HA provisional | E1 Claude Code + co-author; E2 Codex review; human approval | Merged 2026-11-20; CI, MCP conformance and Live Provider Tests success | Catalog entry and Databricks model-name mapping tests added; Codex review reported no findings; this addresses #13673's catalog P2 but not its separate Ready-issue process finding; later #13736 identifies a separate placeholder-path defect not covered by this PR | Raw live Databricks workspace verification; follow-up #13736 outcome |
| GHACT-GOOSE-003 | aaif-goose/goose PR #12105 | GCP ADC credential continuity | HA provisional | E1 Claude Fable co-author; E2 Codex review; human approval | Merged 2026-12-02; CI, Live Provider Tests, MCP conformance and docs preview success | PR 範圍有 focused tests/build/lint 與 Live Provider Tests 證據；不能外推所有 ADC／workspace 情境 | Raw CI logs, post-release identity regressions |
| GHACT-GOOSE-004 | aaif-goose/goose Issue #14143 | ACP steering interoperability proposal | U (undisclosed) | E0 AI-use disclosure not found; human account and maintainer response only | Open proposal | 尚不可判定來源；不得列為 H 對照 | Authoring provenance, implementation outcome, related PR |
| GHACT-GOOSE-005 | aaif-goose/goose Issue #13736 | Databricks Gemini 4 Neon Max→xhigh routing | HA provisional (AI use in linked PR chain; issue author provenance not independently established) | E1 linked prior AI-assisted PRs #13673/#13684; issue contains source-level reproduction; E2 current main source still replaces service model with `model-service` before formatting | Open; no implementation PR; only one volunteer comment offering a future local gateway request test; no Databricks workspace validation | T is explicit and source-level cause remains present in current main (`databricks_v2.rs` placeholder at line 404); no A that implements fix, so current issue target gap_confirmed at repository-source level; live Databricks runtime effect remains unverified | Implementation PR, gateway request regression test, preserved explicit user overrides, live Databricks workspace verification, maintainer Ready decision |
| GHACT-QWEN-001 | QwenLM/qwen-code Issue #11929 → PR #16669 | Windows Terminal streaming flicker | HA provisional | E1 Claude Sonnet co-author; E2 multi-round Qwen review bot, maintainer review, exact-head CI | PR merged 2026-12-02; final diff docs-only (+6/−0); released v0.29.3; Linux CI success, Windows test skipped | PR-local documentation T↔A is supported as aligned, but exact-final-head human review is not established: human approval reviewed prior docs-only head 90db7875; final head 6715ef1 added Risk & Scope/merged main, and exact-head Qwen Pull Request Review run 46857800851 failed in review-pr. Exact-head Qwen Code CI and Managed Agent gate succeeded. Original user symptom T↔A remains unknown/unverified because Issue #11929 stays open, reporter's WT 1.24 retest is a placeholder, and no runtime fix shipped in PR. Intermediate code attempt had reviewer-confirmed OS-build/terminal-version mismatch, WSL detection errors and duplicate DECSET wrapper; those changes were removed before merge. | Reporter retest and issue closure; real Windows Terminal reproduction; post-release symptom report; independent user confirmation |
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
