# GHACT 事件列、目標主張與 episode 去重交叉表（2026-12-11）

**狀態：** 第一輪 episode／T↔A 盤點完成（公開資料範圍）；仍屬目的性探索資料。  
**資料基準：** 2026-12-11，重新讀取研究庫 GHACT register，並直接讀取本表列出的 GitHub 原始 Issue／PR。  
**用途：** 將 event rows（GitHub 工件／狀態事件）與 bounded target claims（真正要判定的目標）分開，防止把一個 PR 當成一個完整目標，也防止把同一鏈的 Issue、PR 重複計數。

## 1. 計數口徑與結果

本輪盤點結果：

- **12 個既有 event rows**：研究庫 GHACT register 原有列數，保留為來源事件清單。
- **14 個可辨認的 bounded target claims**：把合併在同一列的不同目標拆開，並補入被子任務明確引用的父目標。
- **不等於 14 個統計獨立樣本**：部分目標有父子、支援、依賴或同一整合鏈關係；不能用這個數字計算成功率、信賴區間或 AI／人類比較。

本研究此處的「episode」採目標主張作判定單位；Issue、PR、commit、review、CI、release 與 comment 是證據事件，不是自動獨立的 episode。

## 2. Episode／T 交叉表

| T-ID | Repository / 原始目標來源 | T 的有界範圍 | 相關 event rows／工件 | 關係 | A 與目前判定 | 最小判定缺口 |
|---|---|---|---|---|---|---|
| T-MERIT-1004 | dmprav/merit #1004 | provider 回報 cached input、但缺 total input 時仍應完成 attempt settlement；未知 token 欄位保留 unknown | GHACT-MERIT-001；Claude branch commit c849ea24（僅新增 failing test） | 獨立目標 | current-main source 仍直接 attempt.record(metadata)，提案所需 normalization 未見；**gap_confirmed（source-level）** | 修復 PR、OpenAI／Anthropic regression tests、mutation／CI 與合併後驗證 |
| T-MERIT-1005 | dmprav/merit #1005 | PDF read 與 upload authority 必須拒絕一般 member／reviewer，允許 program manager | GHACT-MERIT-002；surviving mutation | 獨立目標 | 既有 56 tests 在兩個 permission mutation 下仍通過；支持指定 regression coverage 缺口，**gap_confirmed（test-coverage-level）**；不證明 production data leak | 加入 member／reviewer read、case upload、round upload 測試，重跑兩個 mutation 與 CI |
| T-MERIT-219 | dmprav/merit #219 | recurring maintenance scouts 的 durable cursor／state tracking | GHACT-MERIT-003；298 comments／state snapshots | 一個長期維護目標；comments 是 trace events | 有 298 個連續 state comments（116 start、181 advance、1 rollback）及部分 claim／run／commit／PR 中繼資料；不能還原獨立 run 或完整產物，**unknown** | scheduler／agent raw trace、run-to-artifact mapping、人類監督與 rollback disposition |
| T-MERIT-64 | dmprav/merit PR #64 | 指定文件及 contributor guidance review／修正 | GHACT-MERIT-004 | 與 #65 同屬定期 review 活動，但沒有證據可將兩個不同 T 合成一個 | PR 已合併；文件修改有界完成。Verify success，但 Deferred full-ready 有 20 個 Storybook/browser failures；**PR-local aligned（有限範圍）**，整體 full-ready 不可宣稱通過 | 合併後文件缺陷；browser failures 是否為既有 baseline |
| T-MERIT-65 | dmprav/merit PR #65 | access capability tests 的責任層級、授權規則與 mutation sensitivity | GHACT-MERIT-005 | 與 #64 同屬定期 review 活動，但 T 不同 | PR 已合併；5 個手動 mutation 均使 access test 失敗；作者明示 persisted integration suites 未執行；Deferred full-ready 有 19 個 browser failures；**PR-local aligned（限定已測範圍）** | persisted integration follow-up；full-ready browser failure baseline |
| T-GOOSE-13672 | aaif-goose/goose Issue #13672，由 PR #13673 實作 | Google／Vertex Gemini 4+ 應按選定 thinking effort 傳送 thinkingLevel；Max 對支援 xhigh 的模型傳 xhigh | GHACT-GOOSE-001（PR #13673） | PR #13673 明確對應／關閉此 Issue | PR merged；單元測試、fmt、clippy 有紀錄；live Google xhigh request 未執行；**aligned（code/test scope），live provider outcome unknown** | live Google／Vertex request 與實際 provider 行為 |
| T-GOOSE-13684 | aaif-goose/goose PR #13684 | canonical catalog 必須包含 Gemini 4 Neon 的 provider mapping、context/output limits 與 thinking levels | GHACT-GOOSE-002 | 支援 T-GOOSE-13672；亦被 #13736 明確引用，但不等於修復 Databricks v2 整合路徑 | PR merged；新增 catalog mapping tests，舊 catalog 下失敗、新 catalog 下通過；**aligned（catalog scope）** | Databricks workspace runtime；與 #13736 的 placeholder path 分開驗收 |
| T-GOOSE-13736 | aaif-goose/goose Issue #13736 | Databricks v2 的 Gemini 4 Neon Max 必須送 xhigh，而非 placeholder fallback 的 high | GHACT-GOOSE-005 | 明確依賴／引用 #13673、#13684 的上游功能與 catalog；是另一條整合路徑目標 | issue reproduction 與 current-main placeholder 路徑支持 source-level 缺口仍在；無 implementation PR；**gap_confirmed（source-level），runtime unknown** | gateway request regression test、保留 user thinking_config override、Databricks workspace validation |
| T-GOOSE-12105 | aaif-goose/goose PR #12105 | ADC refresh 必須保留最初選定的 credential source/path，並在來源失效時正確失敗 | GHACT-GOOSE-003 | 獨立目標 | merged；focused tests、build、clippy、formatting 有紀錄；**aligned（PR scope）** | post-release identity regression evidence |
| T-GOOSE-14143 | aaif-goose/goose Issue #14143 | ACP steering 應能被其他 ACP clients 發現並依共通 convention 使用 | GHACT-GOOSE-004 | 獨立提案；作者 AI provenance 未知 | Issue open；尚無 implementation outcome；**unknown（outcome／provenance）** | Ready 決策、實作 PR、互通性測試；作者工作來源不可由未披露推定為 human |
| T-QWEN-11929 | QwenLM/qwen-code Issue #11929 | Windows Terminal 實際流式輸出應平滑，不應持續跳帧／閃屏 | GHACT-QWEN-001 的 Issue 部分 | 與下列 docs T 有關聯，但不是同一目標 | Issue open；WT 1.24 欄位是未填選項模板，conhost 對照是單一回報者自述；PR 明言未重現；**unknown／unverified** | 真實 WT 重現／重測結果、使用者確認與 Issue disposition |
| T-QWEN-16669 | QwenLM/qwen-code PR #16669 | troubleshooting guide 應解釋同步輸出與 Windows Terminal／tmux 閃屏診斷範圍 | GHACT-QWEN-001 的 PR 部分 | 文件支援原始 Issue，但不等於修復 T-QWEN-11929 | docs-only PR merged；+6/−0，文件內容與 CI 支持文件範圍；最終 head 的 Qwen review run failed，且沒有最終 head human re-review 證據；**文件交付 aligned（有限證據），final-head review incomplete** | 最終 head 獨立 review；若要聲稱症狀修復，仍需 T-QWEN-11929 的實際重測 |
| T-QALGO-350 | alinademi/quantum-algos Issue #350 | 指定非 lesson routes、共用 shell、map、glossary、blog 的多面向 accessibility audit | 被 GHACT-QALGO-001 所引用的 parent；不是原 12 rows 中獨立列 | 父目標；#536 明確標註 parent audit #350 | #350 仍 open，範圍含多路由、鍵盤、screen reader、contrast、zoom/reflow、motion 等；**gap／incomplete（issue remains open; full A not established）** | 全路由 acceptance matrix、實際 browser／assistive-tech evidence、independent review |
| T-QALGO-536 | alinademi/quantum-algos Issue #536 | map input/filter boundary contrast、focus/state，在 4 widths × 2 themes 下符合指定可及性準則 | GHACT-QALGO-001 | #350 的限定子任務；不等於父 audit 完成 | closed／merged；8 regression tests、negative control、exact-SHA CI 與指定 contrast／focus evidence；**aligned（限定 T）** | 獨立 accessibility expert／end-user validation、長期回歸資料 |

## 3. 去重與關係判斷

### 3.1 不應合併的目標
- MERIT #1004、#1005、#219、PR #64、PR #65：同一 repository／同一 agent maintenance 生態不代表同一 T。#64 是文件 review，#65 是 access test review；#1004 是 provider settlement behavior，#1005 是 PDF authorization test coverage，#219 是長期 scout state。
- Goose #13672、#13684、#13736：它們在 Gemini 4 Neon 功能鏈上相互關聯，但分別是 thinking-level formatter、catalog data、Databricks v2 request routing。上游 catalog／formatter 通過，不代表下游 Databricks path 通過。
- Qwen #11929 與 PR #16669：原始使用者症狀與 troubleshooting documentation 是不同 T。文件可以完成而症狀仍 unknown。
- Quantum-algos #350 與 #536：父層多路由 accessibility audit 與限定 map control 子任務分開判定。子任務 aligned 不會關閉父層目標。

### 3.2 可連結但不可當成獨立統計觀測
- Goose #13672 → PR #13673；#13684 補 catalog；#13736 揭露 Databricks v2 整合路徑缺口。保留依賴／支援關係，禁止把 PR merge 數當成功任務數。
- Qwen #11929 ↔ PR #16669：保留 issue-to-documentation link，但分開記錄症狀 T 與文件 T。
- Quantum-algos #350 → #536：明確 parent/subtask 關係。
- MERIT #64/#65：有共同的定期 review 背景，但沒有足夠證據證明兩者屬於同一個可合併驗收目標。

### 3.3 MERIT #219 的 episode 邊界
298 則 comments 是一條持續狀態紀錄，不是 298 個 episode。現有 state snapshots 部分含 claim、startedAt、lastRunAt、lastCommitSha、lastPrNumber，但仍不足以將每個 start／advance 對應至獨立 run、實際產物及人類監督。因此本輪只登錄一個長期維護 T，將 298 則留言保留為 trace events；不推算 run 數。

## 4. 本輪證據能支持的結論

1. 原 12 event rows 不能直接當成 12 個獨立完成任務。
2. 至少有兩個 event row 必須拆開目標：Qwen 的原始症狀與文件交付；Quantum-algos 的父層 audit 與 map 子任務。
3. Goose Gemini 4 鏈必須把 formatter、catalog、Databricks v2 integration 分開驗收。
4. MERIT #64/#65 不能因共同的 scheduled review 背景而合併；它們的驗收條件不同。
5. 本輪可辨認 14 個有界 T，但其關係相依、樣本目的性且 provenance 不完整；不能由 14 推導成功率或模型排名。
6. 目前最適合下一階段盲化重評的候選：T-QALGO-536（正向且有界）、T-QWEN-11929／T-QWEN-16669（局部交付與原始症狀分離）、T-GOOSE-13736（source-level gap 與 runtime unknown 分離）、T-MERIT-1005（test coverage gap 與 production incident 分離）。這是資訊量候選，不是代表性樣本排名。

## 5. 階段門檻檢查

| 停止條件 | 結果 |
|---|---|
| 12 event rows 完成 episode／目標關聯盤點 | **完成**；每列已映射至一個或多個 T，且明確標示外部引用的 parent／source |
| 每個可辨認 T 有來源或 unknown | **完成**；14 個 T 均有原始 Issue／PR 來源；未披露 provenance 保留 unknown |
| 每個 A 有證據或明確標記缺失 | **完成**；每個 T 均列出 artifact／source／test／runtime evidence 或最小缺口 |
| 每個判定列出支持證據及限制 | **完成**；判定只限於明示範圍，runtime／使用者／獨立驗收缺口保留 |
| 選出最多 3–4 個高資訊案例 | **完成**；列出 4 組候選，不宣稱具代表性 |
| 一份總表與階段結論 | **本文件完成**；避免重複建立同義登錄表 |

**本階段結論：** GHACT 既有樣本已完成第一輪 bounded-T episode 去重與 T↔A 證據盤點。這只代表公開資料盤點階段達到停止條件，不代表整個 GHACT 研究、完成差模型效度驗證或 AI 完成率研究完成。

## 6. 下一階段（只做一件事）

進入最小獨立重評／盲化編碼準備：以同一份封存證據包，讓至少兩位互相獨立的評估者分別重建 T、描述 A、判定 aligned／gap_confirmed／unknown，並記錄分歧原因。先用上列 4 組高資訊候選；在評估者與證據包尚未就緒前，不擴大樣本、不計算成功率、不進行模型排名。

若無法取得真正獨立評估者，必須將該實驗標記為未執行，不得以同一模型不同回合或自我複核冒充獨立評估。
