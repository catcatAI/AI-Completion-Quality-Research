# ACQJ 目前研究狀態與階段門檻

- 狀態基準日：2026-12-11
- 文件性質：當前狀態快照（current status）；不是歷史日誌，也不是研究結論。
- 主要用途：讓讀者先判斷研究目前在哪個階段、哪些工作已完成、哪些未完成、何時才可宣告階段完成。
- 更新規則：每次階段性工作收尾時更新本文件；歷史執行細節仍寫入研究日誌及對應紀錄，不以本文件取代原始紀錄。

## 1. 一頁結論

**整體研究尚未完成。PILOT-10 是 PEP 候選的實驗分支，不是整個 ACQJ 研究主線。研究主線目前以完成差為核心：唯一結果差比較 T↔A；成因診斷、判定誤差及宣告可信度分開處理。**

**文件導覽 Navigation v1 的第一輪整理已完成其限定範圍的結構與可達性驗收；這不等於全庫語義品質、所有長文件可讀性或研究本身已完成。**

## 1.1 研究主線收斂（2026-12-11）

本研究已將唯一結果核心固定為 **T↔A：有界原始目標與實際成果的比較**。I／G1／G2 僅作有證據支持的過程與成因診斷；J／G3 用於判定誤差；C 用於完成宣告可信度。它們不是並列的完成差類別，也不可加總成單一分數。

既有工作流（完成定義、CCDR、CCSH、CIGH、TEIA、HADH、EOD、APP、GHACT、交付後維護、作品迭代、研究可靠性）保留，但統一定位為 T 的建立、轉譯診斷、A 的觀測、判定驗證、時間追蹤或形成背景；不得各自擴張成獨立的完成理論終點。PEP／PILOT-10 是介入比較支線，不是研究主線。

**本輪新增綜整：** [研究整體整理與研究意圖縱向稽核](../research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md)。該文件區分使用者原始意圖、後續修訂、助手推導、研究方案、實際執行、產出與驗收，並記錄目前可支持及不可支持的結論。

**GHACT 既有事件的第一輪 episode／T↔A 證據盤點已完成**：原 12 event rows 對應 14 個可辨認的 bounded T claims；14 不代表統計獨立樣本。QWEN 原始閃屏與 docs-only PR、GOOSE formatter／catalog／Databricks v2、quantum-algos 父層 #350 與子任務 #536 均已分開判定。MERIT #1005 保留為測試覆蓋缺口而非已證實資料外洩；#219 的 298 comments 不換算成獨立 run。完整交叉表見 [GHACT episode 與有界目標交叉表](../case_studies/GHACT_EPISODE_AND_TARGET_CROSSWALK_2026-12-11.md)。下一步轉為封存證據包與真正獨立評估者重評準備，不擴大樣本、不計算成功率。

目前不能宣稱：
- PEP 已被證明有效或優於一般完整性提示詞；
- PILOT-10 已完成正式比較、盲評或獨立驗證；
- 研究定義、研究主線或外部文獻已完整普查；
- 整個 ACQJ 研究已完成或已有總體結論。

## 1.2 目標範圍依賴性比較階段（2026-12-11）

**狀態：已完成（探索性比較階段；非模型效度驗證）。**

本階段以 Qwen #11929／PR #16669、Quantum-algos #350／#536、Goose #13673／#13684／#13736 三組真實事件，檢查同一交付鏈中不同目標範圍的完成判定。這是目的性案例比較，並非固定同一 A、只改變 T 的控制實驗；可支持範圍分開驗收的必要性，不能估計目標範圍的因果效應。新增紀錄：[目標範圍依賴性：真實案例比較與階段收斂](../research/TARGET_SCOPE_DEPENDENCE_CASE_COMPARISON_2026-12-11.md)。

**階段結論：**
- 在本階段案例中，完成判定確實依賴其對應的目標範圍；局部交付完成不能在沒有覆蓋證據時升格為較廣目標完成。
- 固定 T0／T1／T2 層級不足以描述真實目標關係。Issue／PR 是來源或工作工件，不天然代表原始目標／子目標。
- 後續改用「有界目標主張紀錄」（BTCR，工作名稱）逐項記錄目標來源、範圍、環境、時間、驗收條件及關係。BTCR 是資料方法候選，不是新增的完成差理論。
- 目標關係需有證據支持；父子、依賴、部分支援、相關、衝突及未知關係不可混為一談。每個目標主張各自比較 T_i↔A_i。

**本階段完成範圍：** 已完成三組案例的範圍對照、固定階層反例檢查、方法修正與停止條件核對。

**尚未完成：** BTCR 獨立編碼一致性、跨領域效度、目標範圍依賴性的發生率，以及整個完成差模型的外部驗證。不得將探索性階段完成寫成通用模型已驗證。

**後續執行狀態：** 上述 GHACT 重編碼工作已完成，詳見第 1.4 節與 episode／T 交叉表。下一階段不再重做同一盤點，而是準備獨立評估者盲化重評；若評估者不可得，明確保留未執行狀態。

## 1.3 研究整體階段性結論與範圍凍結（2026-12-11）

**新增總綜整：** [研究階段性成果、整體暫定結論與範圍凍結](../research/RESEARCH_STAGE_SYNTHESIS_AND_SCOPE_FREEZE_2026-12-11.md)。

**目前能說的整體結論：** 研究已形成以有界目標 T 與實際成果 A 比較為核心的完成差候選框架。跨領域定義、AI／Agent benchmark 第一輪整理及 4 repositories／12 event rows 的探索性 GHACT 事件，支持完成判定必須保留目標範圍、環境、時間與證據邊界；局部交付、CI pass、程序停止或完成宣告不能自動代表原始目標達成。證據不足時必須保留 unknown。

**不能宣稱：** 尚無 AI 完成率、模型排名、PEP 效果、跨領域普遍性、通用量化分數或獨立評估一致性結論。現有 GHACT 是目的性探索登錄，不是統計樣本；12 event rows 不是 12 個獨立任務。

**範圍凍結決策：** 不再新增完成差種類、不再把領域差異擴張成平行理論、不為分類細化而擴充 BTCR 欄位、不以文件／工具／對話數量作進展。既有 GHACT 事件的 episode 去重與 T↔A 證據盤點已完成；下一階段只準備最多 3–4 組高資訊案例的獨立重評，不擴大樣本、不計算成功率。

## 1.4 GHACT episode 去重與 T↔A 證據盤點（2026-12-11）

**狀態：第一輪公開資料盤點已完成，達到本階段停止條件。**

- 原始 GHACT register 的 12 event rows 已逐項重核並建立交叉表。
- 盤點得到 14 個可辨認的有界 T claims：拆分 Qwen 原始症狀與 docs-only PR；補入 Quantum-algos #350 父層目標；將 Goose Gemini 4 formatter、catalog、Databricks v2 integration 分開判定。
- 14 個 T 不是 14 個統計獨立樣本；相關目標保留父子、支援與整合鏈關係。
- 每個 T 均列出來源、A 證據或缺失、目前判定與最小可改變判定的證據缺口。MERIT #219 的 298 comments 維持一個長期維護目標，不推算獨立 run 數。
- 選出四組高資訊候選供下一階段盲化重評：QALGO #536、QWEN #11929／#16669、GOOSE #13736、MERIT #1005。它們不是代表性樣本排名。

完整證據表：[GHACT episode 與有界目標交叉表](../case_studies/GHACT_EPISODE_AND_TARGET_CROSSWALK_2026-12-11.md)。

**下一階段唯一主線：** 準備同一份封存證據包，讓至少兩位真正獨立的評估者盲化重建 T、描述 A 並判定 aligned／gap_confirmed／unknown；若無法取得獨立評估者，明確記為未執行，不以同一模型自我複核替代。此階段不擴大樣本、不計算成功率、不排名模型。

## 2. 階段總覽

| 工作階段 | 目前狀態 | 已完成的限定工作 | 尚未完成／不可宣稱 |
|---|---|---|---|
| 研究定位與主線盤點（R0 第一輪） | 第一輪完成，整體未完成 | 建立工作性定位、辨認主要主線、核對核心文件狀態 | 全庫逐筆稽核、完整歷史對話逐字回查、研究者逐項覆核 |
| 完成定義與相關研究蒐集 | 持續探索 | 有定義登錄、探索性來源及相關研究整理 | 完整普查、代表性樣本、外部專家審查 |
| 核心概念與操作化 | 候選／草案 | 已形成完成性、品質、意圖落差、環境對齊、決策交接等工作框架 | 反例充分性、跨領域效度、獨立編碼與一致性 |
| PILOT-01 至 PILOT-09 | 探索性試點完成其既定單次試跑 | 找出案例維度、方法問題與後續受控比較需求 | 不可視為正式效果比較；不可外推母體性能 |
| PILOT-10 開發集 | 候選盤點完成；案例集仍為開發狀態 | 16 個候選均已處置：12 個 packetized、4 個 deferred；十二份 provisional Scoring Keys 分離保存；Task Packet 結構洩漏子檢查完成 | 十二份 Scoring Key 獨立審查、評分手冊獨立試編碼、正式公平性與執行環境核對 |
| PILOT-10 本機管線 smoke | 初輪診斷完成，非正式驗證 | 11 個 blocks；8 個三臂完整輸出；3 個早期無效；原始輸出與 manifest 有索引 | 正式評分、效果比較、獨立評估、正式條件凍結 |
| PILOT-10 A/B/C 提示詞條件 | 預備候選；審查包已備妥 | A/B/C 定義、共同執行邊界、B/C 候選抽取與 hash、獨立審查交接包 | B/C 獨立審查、C 正式凍結、完整執行環境一致性驗證 |
| PILOT-10 封存測試與預註冊 | 未開始／未完成 | 設計規程及模板已建立 | 全新未曝光案例、評分鍵隔離、預註冊、模型／工具／版本凍結 |
| 獨立比較與跨模型／領域驗證 | 未開始 | 已有設計規程 | 獨立評估者、正式試次、跨模型／跨領域重現 |
| 總體研究結論 | 未完成 | 已辨認多條研究主線及各自狀態 | 不可用單一 PILOT-10 或文件整理代替全研究結論 |

## 3. PILOT-10：正式階段門檻

### 3.1 已完成（僅限目前證據）

- A/B/C 三臂比較設計已建立，且明確區分 A–B、B–C、A–C 的解釋範圍。
- 開發集索引、Task Packet／Scoring Key 分離規則、評估者手冊及案例候選盤點已建立。
- 已 packetize 12/16 開發案例；其餘 4/16 已逐項標記 deferred 並記錄重啟條件，16 個候選均有明確處置。所有已 packetize 案例屬開發資料，且曾公開暴露，不能當作封存測試集。
- 本機 smoke 管線有 11 個 blocks；其中 8 個三組均取得完整可見輸出，3 個早期區塊因空輸出或截斷而無效。
- 評分單位已修訂為 CCU（Canonical Criterion Unit）與 MCU（Model Claim Unit），並明確禁止把非 task_requirement 的 CCU 混入必要要求 Recall。
- F1–F7 合成 fixtures、四案例主張編碼演練、C4N7／V6T2 作者側 CCU 原子性檢查已完成；八個完整 smoke blocks（24 份 A/B/C 輸出）均有作者側質性演練紀錄；八個完整 smoke blocks 均已完成作者側結構化 MCU／CCU 配對演練，並完成跨案例方法稽核；N6K2 舊版與修正版是兩個不同 packet／seed 的 run blocks。這些都不是獨立評估者編碼、一致性或效度證據。
- 文件索引、導覽與本地連結的第一輪可達性檢查已完成，詳見第 6 節。

### 3.2 尚未完成的正式啟動門檻

| Gate ID | 門檻 | 狀態 | 完成證據要求 |
|---|---|---|---|
| G10-01 | C 組 PEP 提示詞獨立審查 | 未完成 | 審查者、審查範圍、問題與處置紀錄；不能由提示詞作者自我審查替代 |
| G10-02 | B 組一般完整性提示詞獨立審查 | 未完成 | 確認其為合理比較組，且未刻意弱化或暗藏 PEP 全套程序 |
| G10-03 | A/B/C 條件及共同輸入組裝一致性 | 部分完成；Gate 仍開啟 | 十二份 Task Packet 的共同 288-byte envelope／metadata 子檢查已通過；smoke manifests 顯示每個 block 的三臂 packet SHA、sampling seed 相同且 B/C prompt hash 固定，但 manifest 引用的 raw request/response payload 未在公開研究庫對應路徑找到，故 assembled payload bytes 尚不可核驗。詳見 Task Packet 與 run-condition audit。|
| G10-04 | 評分手冊可操作性與金標準審查 | 未完成 | 獨立審查 CCU／MCU 拆分、匹配、必要性、條件及 oracle；爭議項保留 unresolved |
| G10-05 | 評估者試編碼 | 未完成 | 真實 A/B/C 輸出由評估者依手冊編碼；保存原始編碼與分歧，不以合成 fixture 代替 |
| G10-06 | 開發集候選盤點與處置 | **已完成（限定範圍）** | 16 個候選均已處置：12 個 packetized、4 個 deferred；0 個未分類。這不代表 16 個均可用或已獨立審查。詳見候選處置稽核。|
| G10-07 | 隨機化及匿名化流程 | 未完成；已發現早期 smoke 缺陷 | Run 4–7 共用 seed 1010 且均為 B→A→C；Batch 8 雖每案不同 seed／順序，但每案僅一個 repeat；manifest 的 blind-output 路徑未找到，現存便利副本帶有 A/B/C 標記 |
| G10-08 | 正式執行環境凍結 | 未完成；早期紀錄不足 | Runner 0.1 未記錄 model artifact SHA、runtime build、thinking mode、runner source SHA；0.2／0.3 有更多資訊但 runner source 不同，不能視為同一凍結條件 |
| G10-09 | 全新封存測試集 | 未建立 | 與 PILOT-01–09 及已曝光開發案例分離；任務包與評分鍵隔離；記錄存取權 |
| G10-10 | 正式 preregistration 與分析計畫 | 未完成 | 在查看封存測試結果前，固定主要結果、分母、重複次數、排除規則及分析方式 |
| G10-11 | 獨立評估者與裁決安排 | 未到位／未知 | 明確身份角色、獨立性、雙重編碼比例、裁決程序；無人力時必須保留限制 |
| G10-12 | 正式 A/B/C 比較執行 | 未開始 | 通過上述必要 Gate 後，依凍結條件執行並保存原始資料 |

**階段完成判定：** G10-01 至 G10-11 需全部有明確狀態與可追溯證據；其中任何必要項目若無法取得（例如獨立評估者），不得標成已完成，而應明確將研究降級為探索性自評並重新界定可回答的研究問題。G10-12 完成後，才可稱「正式比較執行完成」；即使完成，也不自動等於 PEP 有效或整個研究完成。

### 3.3 重要數量快照

| 指標 | 目前值 | 解讀 |
|---|---:|---|
| 開發案例候選 | 16 | 第一輪候選盤點總數，不是封存測試集 |
| 已 packetize | 12/16 | 已建立 Task Packet 與 provisional Scoring Key |
| Deferred | 4/16 | 有明確原因及重啟條件；不計為可用案例 |
| Smoke blocks | 11 | 管線診斷區塊 |
| 三臂完整輸出 blocks | 8 | 只表示輸出完整可檢視 |
| 無效早期 blocks | 3 | 空輸出或截斷 |
| 正式評分比較 | 0 | 尚無正式 A/B/C 評分 |
| 獨立評估者編碼案例 | 0 | 尚無獨立編碼證據 |
| 封存測試案例 | 0 | 尚無未曝光測試集 |

## 4. 下一步執行順序

不得跳過前置 Gate，也不得以重複 smoke runs 代替獨立審查。

1. **開發資料盤點收尾（已完成）：** 16 個候選已逐一處置；12 個 packetized，4 個因原始任務／Oracle 資訊不足或構念不適合而 deferred。不要為湊數而重建原始任務。
2. **提示詞與評分規則審查包（已完成）：** [獨立審查交接包](../benchmarks/ACQJ_PILOT_10_INDEPENDENT_REVIEW_PACKET.md) 已整理 B/C 提示詞、共同條件、評分手冊、十二組 Task Packet／Scoring Key 及審查問題；下一步是取得真正獨立的審查，而不是再重複整理。
3. **評分手冊實際演練：** 八個完整 smoke blocks 均已有作者側質性演練紀錄；另有四案例主張編碼演練、F1–F7 合成 fixtures 及 C4N7／V6T2 CCU 原子性檢查。已完成 [P8C3 Run 5](../benchmarks/development/pilot10/pipeline-smoke/P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)、[T5R1 Run 6](../benchmarks/development/pilot10/pipeline-smoke/T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)、[L2V9 Run 7](../benchmarks/development/pilot10/pipeline-smoke/L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) 與 [Q7M4 Run 4](../benchmarks/development/pilot10/pipeline-smoke/Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)、[R4J8 Batch 8](../benchmarks/development/pilot10/pipeline-smoke/R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) 與 [K8P1 Batch 8](../benchmarks/development/pilot10/pipeline-smoke/K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) 六份結構化演練；其餘兩個完整 blocks 尚待同樣的作者側結構化擷取。作者側資料不能替代獨立評估者試編碼。
4. **執行管線最終化：** 以正式候選模型及條件重跑公平性、隨機化、匿名化、輸入保存、輸出完整性、錯誤與重試處理。
5. **獨立審查與封存資料：** 取得獨立審查後才修訂／凍結條件；建立全新封存案例及評分鍵。
6. **預註冊與正式比較：** 固定模型／工具／試次／分析方案後才開始。若獨立評估者仍未到位，明確停止正式盲評主張，不得自行補造獨立性。

## 5. 文件整理階段的完成判定

### Navigation v1（已完成的限定範圍）

已完成並讀回的工作包括：
- 根 README 採主類別分區、文件副類標籤與狀態標示；PEP 執行包有獨立入口。
- DOCUMENT_MAP 與子目錄 README 作階層式導覽，避免把所有文件塞入單一清單。
- 研究日誌有行號索引；PILOT-10 有獨立開發集與 smoke 索引。
- 導覽 follow-up audit 檢查 8 個索引頁、348 個本地連結，失效 0；Protocol 29 個章節錨點錯誤 0。
- 當時 Markdown 文件數為 165；此數量是稽核時快照，不保證日後仍相同。

**判定：** Navigation v1 的結構與可達性檢查已完成其限定驗收範圍。這不證明所有文件內容正確、語義完整、易懂或符合手機／輔助科技需求。

### 尚未完成的文件品質工作

- 長文件的快速閱讀摘要、當前狀態與歷史紀錄分離。
- 全庫語義一致性、過時狀態與互相矛盾內容的逐份檢查。
- 文件來源、主張、證據、版本與狀態的全面稽核。
- 手機窄螢幕、輔助科技與實際讀者理解度檢查。

因此文件整理不是「全部完成」；Navigation v1 是一個已驗收的子階段，後續文件品質改善仍需依研究主線優先級進行。

## 6. 重要入口

- [研究主頁](../README.md)
- [完整文件地圖](../DOCUMENT_MAP.md)
- [R0 研究原始意圖與執行基準](../research/R0_INTENT_AND_EXECUTION_BASELINE.md)
- [PILOT-10 開發集索引](../benchmarks/development/pilot10/README.md)
- [開發候選處置與早期規程可用性稽核](../benchmarks/development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md)
- [PILOT-10 Pipeline Smoke 索引](../benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md)
- [PILOT-10 獨立審查交接包](../benchmarks/ACQJ_PILOT_10_INDEPENDENT_REVIEW_PACKET.md)
- [PILOT-10 Task Packet 洩漏與共同邊界稽核](../benchmarks/development/pilot10/TASK_PACKET_LEAKAGE_AND_COMMON_ENVELOPE_AUDIT_2026-12-11.md)
- [PILOT-10 Smoke run condition／randomization audit](../benchmarks/development/pilot10/SMOKE_RUN_CONDITION_AND_RANDOMIZATION_AUDIT_2026-12-11.md)
- [Smoke rehearsal coverage audit](../benchmarks/development/pilot10/SMOKE_REHEARSAL_COVERAGE_AUDIT_2026-12-11.md)
- [C4N7／V6T2 CCU 原子性補充審查](../benchmarks/development/pilot10/ADDITIONAL_TWO_KEY_ATOMICITY_REVIEW_2026-12-11.md)
- [PILOT-10 Smoke rehearsal coverage audit](../benchmarks/development/pilot10/SMOKE_REHEARSAL_COVERAGE_AUDIT_2026-12-11.md)
- [P8C3 Run 5 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [T5R1 Run 6 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [L2V9 Run 7 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [Q7M4 Run 4 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [R4J8 Batch 8 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [K8P1 Batch 8 結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [N6K2 舊版／修正版結構化 MCU／CCU 編碼演練](../benchmarks/development/pilot10/pipeline-smoke/N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md)
- [八個 smoke blocks 結構化編碼跨案例稽核](../benchmarks/development/pilot10/SMOKE_STRUCTURED_CODING_CROSS_CASE_AUDIT_2026-12-11.md)
- [PILOT-10 比較設計規程](../benchmarks/ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md)
- [PILOT-10 評估者評分手冊](../benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md)
- [提示詞條件凍結登錄](../benchmarks/ACQJ_PILOT_10_PROMPT_CONDITION_FREEZE_REGISTER.md)
- [研究紀錄索引](RESEARCH_LOG_INDEX.md)
- [完整研究日誌](RESEARCH_LOG.md)

## 7. 更新紀錄

### 2026-12-11 — 建立當前狀態快照

- 將文件導覽子階段與研究主線階段分開判定。
- 明確記錄 PILOT-10 目前仍未達正式獨立比較啟動門檻。
- 完成 16 個 PILOT-10 開發候選的第一輪逐項處置：12 個 packetized、4 個 deferred；並完成五份早期試點規程的歷史 commit 核驗，撤回初次 404 的錯誤缺失判斷。
- 將已完成、未完成、未知及不可宣稱事項分開。
- 新增 G10-01 至 G10-12 階段 Gate，供後續逐項更新與驗收。

### 2026-12-11 — Task Packet 洩漏與共同執行邊界稽核

- 對十二份現行 Task Packet 逐一讀回：12/12 含完全相同的 288-byte common envelope；0/12 含 Scoring Key 參照、neutral case ID 或指定 evaluator metadata 關鍵詞。
- 這是作者側結構檢查，不等於完整語義防洩漏或獨立公平性審查。
- G10-03 僅完成 Task Packet 子檢查；完整 A/B/C assembled input、模型／system settings、工具、權限與 generation settings 仍待實際環境核對。

### 2026-12-11 — 開發候選處置收尾與原始規程歷史可用性更正

- G10-06 完成限定範圍：16 個候選全部有處置，12 個 packetized、4 個 deferred、0 個未分類。
- DEV-13 與 DEV-15 在讀取原始 PILOT-05／PILOT-08 規程後分別建立 C4N7、V6T2；DEV-06／07／08 因缺少完整契約或可重現資料仍 deferred；DEV-16 延後至 paired-condition study。
- 初次對 PILOT-03／04／05／08／09 原始規程的 file-fetch 曾回傳 404；後續從 Git commit 歷史找到原始加入提交，並確認五份目前 default-branch blob SHA 與歷史內容一致。初次「文件不可取得」判斷已撤回。
- 詳見 [開發候選處置與原始規程歷史可用性稽核](../benchmarks/development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md)。


## 8. Runner acceptance work — 2026-12-11

A source-level review of `benchmarks/tools/pilot10_run_harness.py` (runner 0.3-draft) was converted into a versioned acceptance specification: [PILOT-10 frozen-runner acceptance checklist](../benchmarks/development/pilot10/FROZEN_RUNNER_ACCEPTANCE_CHECKLIST_2026-12-11.md).

Newly formalized requirements include:
- pre-generated balanced allocation of all six A/B/C arm permutations, assigned to stable case/repeat block IDs; input-list order must not alter a block's assigned order;
- separation of order-randomization seed from per-block sampling seeds;
- preservation of exact serialized request bytes and raw response/error bytes, not hashes or parsed response objects alone;
- immutable attempt records, retry lineage, atomic writes, crash recovery and an artifact inventory with byte lengths and SHA-256 hashes;
- separate custodian and evaluator packages, with an independently tested access boundary rather than directory names alone;
- failure-injection acceptance tests FR-01–FR-15, preferably against a local mock HTTP server before spending model tokens.

**Current disposition:** this is a design and source-review deliverable only. Runner 0.3-draft has not passed these acceptance tests; no new runner was implemented or executed in this step. G10-03 remains partial, G10-07 and G10-08 remain not passed, and G10-12 remains not started. Existing smoke results are not upgraded.


## 9. PILOT-10 pre-generated randomization utility — 2026-12-11

Added an independent schedule utility:
- `benchmarks/tools/pilot10_schedule.py`
- [Scheduler CI test report](../benchmarks/development/pilot10/SCHEDULE_UTILITY_CI_TEST_REPORT_2026-12-11.md)
- `benchmarks/tools/tests/test_pilot10_schedule.py`
- `benchmarks/tools/README.md`

The utility deterministically allocates the six possible A/B/C arm permutations across stable case/repeat block IDs, with counts differing by at most one; reordering the input case list does not change assignments. Per-block sampling seeds are derived independently from stable block identity and constrained to the non-negative signed 64-bit range for API compatibility. Seed values are supplied through owner-only files rather than command-line arguments; on POSIX systems, group/other-readable seed files are rejected. The schedule is written with owner-only permissions through a unique temporary file followed by atomic replacement.

**Validation result:** GitHub Actions run [48662221154](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154), on commit `19b965809b04f94bc46efc900398c2729ace4d34`, passed Python 3.12.16 syntax compilation and all 10 scheduler unit tests on Ubuntu 26.04.1. The scheduler is not yet integrated into the model runner; these tests do not constitute full FR-01–FR-05 or FR-01–FR-15 acceptance. G10-07 remains not passed; G10-03 remains partial; G10-08 remains not passed; G10-12 remains not started.


### 2026-12-11 — Runner 0.4 preflight implementation and CI

Added a separate preflight-only implementation; runner 0.3-draft remains unchanged:
- `benchmarks/tools/pilot10_runner_v04.py`
- `benchmarks/tools/tests/test_pilot10_runner_v04.py`
- [Preflight contract](../benchmarks/tools/PILOT10_RUNNER_V04_PREFLIGHT.md)
- [CI evidence report](../benchmarks/development/pilot10/RUNNER_V04_PREFLIGHT_CI_REPORT_2026-12-11.md)

The preflight consumes the pre-generated schedule and validates the exact expected case/repeat block set, schedule integrity/balance, frozen model/runtime/tokenizer-template metadata, B/C prompt and Task Packet hashes, known evaluator metadata leakage markers, and output-directory state. It computes per-case A/B/C assembled-input hashes and writes the report atomically.

**Validation:** GitHub Actions run [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587), commit `8473c4dc722132c90776cdf65456581695a759df), Ubuntu 26.04.1 / CPython 3.12.16; syntax compilation passed and 20 tests passed. An earlier end-to-end run exposed an empty-common-suffix validation bug; it was corrected and the final run passed. The failed run remains documented.

**Strict limit:** preflight only; no model request was sent. HTTP model identity verification, raw request/response byte retention, HTTP failure injection, retry/crash recovery, full artifact inventory, blind evaluator package and OS-account custody separation remain unimplemented. G10-03 remains partial; G10-07 and G10-08 remain not passed; G10-12 remains not started.


## 10. 研究主線恢復：跨領域定義與完成主張（2026-12-11）

### 10.1 本次狀態修正

前一階段連續投入 PILOT-10 的排程器、Runner 0.4 preflight、CI 與證據保存規格，雖有助於日後可重現比較，但存在將「實驗基礎設施準備」誤當成「研究主線進展」的風險。自本次起明確區分：

- **研究主線：** 研究完成定義、完成對象、完成主張、目標／結果、品質、證據、時間及跨領域差異；直接蒐集 AI／Agent 的完成判定規則。
- **研究分支：** PILOT-10 用於比較 PEP 與一般完整性提示詞；它不能代表整個 ACQJ。
- **研究基礎設施：** Runner、CI、隨機化、盲化、原始資料保存，只在支援明確研究問題時投入；工具通過不增加研究結論成熟度。

### 10.2 新增主線研究成果

- [跨領域完成定義第二輪蒐集與主線綜合分析](../research/CROSS_DOMAIN_COMPLETION_DEFINITION_SYNTHESIS_2026-12-11.md)
- 新增五筆來源：CON-001 建築 commissioning、EDU-001 高等教育學習成果、MED-001 WHO 治療完成、MED-002 NCCP AML end-of-treatment、AI-001 NIST AI RMF（僅生命週期邊界參照）。
- 對照既有 Scrum、NASA V&V、PM²、藝術作品、研究可重現與出版後狀態等來源，形成候選發現：不同來源未必互相矛盾，可能是在判定不同完成對象、主張、範圍、判定權、證據與時間。
- 提出「完成主張最小描述」候選欄位：對象、主張、範圍、判定權、證據、時間、結果。這是待反例檢驗的分析架構，不是正式標準，也不取代領域品質規準。
- 對現有 16 筆領域定義來源完成作者側第一輪試編碼，見 [完成主張分類架構第一輪試編碼](../research/COMPLETION_CLAIM_SCHEMA_PILOT_2026-12-11.md)。結果顯示單一來源常含多個不同完成主張，應分為來源層與完成主張層；此為可容納性試編碼，不是獨立一致性或效度證據。
- 對 NASA V&V、PM²、ART-001、MED-002 四個多主張來源再拆分為 10 個 claim units，見 [多主張來源拆分試點](../research/MULTI_CLAIM_SOURCE_DECOMPOSITION_PILOT_2026-12-11.md)。這是作者側拆分試點，尚未經獨立評估者逐條編碼。

### 10.3 研究主線下一步

1. 將 16 筆來源的來源層／完成主張層資料模型補齊，將四個來源拆分結果回鏈至原始段落；建立 END／OUTCOME、CONF／VALID、ACCEPT／CONT 的正例與反例。
2. 直接蒐集 AI／Agent benchmark 的 task success、grader、stop condition、partial success、retry、human approval、environment state 與 deployment outcome；不可用 NIST lifecycle 代替 AI 完成定義。
3. 為建築、教育、醫療及 AI 尋找規範與實際執行資料配對；沒有實務資料就標示未知。
4. 對候選模型加入程序結束但結果失敗、交付接受但仍有後續責任、要求清單全達標但目標未達、完成判定被新證據撤銷、刻意開放／迭代等反例。

### 10.4 基礎設施工作限制

Runner 0.4 preflight 的 20/20 CI 通過仍然成立，但只證明限定程式測試。下一輪不預設繼續擴建 HTTP runner；除非某個主線研究問題或已凍結的 PILOT-10 必要 Gate 明確需要，否則優先完成上述研究資料、比較及反例分析。PILOT-10 gate 狀態不因本次主線研究而改變：G10-03 partial；G10-07／G10-08 not passed；G10-12 not started。


## 11. AI／Agent 完成判定研究第一輪（2026-12-11）

- 新增 [AI／Agent 完成判定定義比較](../research/AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md)，抽取 SWE-bench、OSWorld、WebArena、METR Task-Completion Time Horizons、OpenAI Evaluation Best Practices，並納入 SWE-bench evaluator 有效性批判兩篇來源。
- 主要觀察：SWE-bench 以 patch apply + tests pass 判定 issue resolved；OSWorld 以 task-specific getter/evaluator 檢查最終桌面環境狀態；WebArena 以答案比對及網站狀態 validator 判斷功能正確性，並把不可完成任務的正確停止視為合格回應；METR horizon 是任務難度與成功機率估計，不是自主運作時間；OpenAI eval guide 強調任務化成功準則、grader、人工校準及持續評估。
- 已辨識的差異：停止不等於成功；工具／補丁執行成功不等於目標達成；benchmark pass 不等於部署、使用者接受或長期有效；人類參與 benchmark 標註不等於人類批准 Agent 的操作。
- evaluator 本身也可能不足：SWE-bench 後續研究提出測試通過與開發者預期正確性可能不一致；該比例僅限其研究樣本與方法，不外推全體 benchmark。
- 完成主張模型新增候選欄位：task_intent、task_contract、oracle_type、oracle_coverage、stop_reason、execution_state、outcome_state、retry_policy、human_role、approval_state、environment_state、deployment_state、post_deployment_validity。這些欄位尚待反例與其他 benchmark 測試，不強制每來源全部適用。
- **狀態：** R-MAIN-02 第一輪部分完成。來源抽取與比較已完成；WebArena／OSWorld 已完成有限固定 commit 原始碼抽查；SWE-bench harness、更多 benchmark 類型、部署後實務證據及獨立評估者編碼尚未完成。不得宣稱已建立通用 Agent 完成標準。
- PILOT-10 gate 狀態不變：G10-03 partial；G10-07／G10-08 not passed；G10-12 not started。此輪屬研究主線，不是 Runner 工程進度。

### 下一步

1. 擴大 OSWorld／WebArena 原始碼抽查至 task configs，並核對 SWE-bench harness；確認論文描述、任務設定與實作是否一致。
2. 擴展至 BrowserGym／VisualWebArena、AgentBench、GAIA、RE-Bench、SWE-bench Verified 等不同任務族，保留版本差異。
3. 蒐集真實部署中的使用者批准、權限、外部副作用、回滾與持續監測證據；benchmark 沒有涵蓋的部分標記未知。
4. 以停止但未達成、部分完成、正確拒絕、重試產生重複副作用、Oracle 漏檢等反例壓測新增欄位。


### 11.1 WebArena／OSWorld evaluator 原始碼有限抽查（2026-12-11）

- 已固定 GitHub commit 並讀取 WebArena `evaluation_harness/evaluators.py`、`evaluation_harness/helper_functions.py`、`run.py`、`agent/agent.py`；以及 OSWorld `desktop_env/desktop_env.py`、`lib_run_single.py`、`run.py`。
- WebArena 的 LLM fuzzy grader 將 partially correct 與 incorrect 都映射為 0.0；多個 evaluator 分數相乘，runner 以 score == 1 判 PASS。其 max_retry 是動作解析失敗後的 generation retry，不是整個任務重試。
- OSWorld 的 task evaluator 對 infeasible 任務將 FAIL 動作視為正確結果；多 metric 可依 AND／OR 聚合，AND 在各項非零時回傳平均、OR 回傳最大值，因此部分分數在特定設定中可能存在。Runner 在 done 或 max_steps 後仍執行 evaluator，停止與成功分離。
- **修正前輪簡化：** 不能將 OSWorld 一概描述為二值任務評估；也不能把 WebArena 的 parsing retry 當成 task retry。兩者的 partial／retry 語義不同。
- 限制：只抽查所列固定 commit 與檔案，未遍歷全部 task configs；SWE-bench harness 原始碼尚未核對；未在本研究環境重跑 benchmark。


## 12. 研究主軸收斂：完成差（Completion Gap）（2026-12-11）

- 依研究者修正，研究不應停留在「各領域／benchmark 有不同完成主張」的分類，而應收斂到共同研究對象：**AI 理解、宣稱、交付的狀態，與人類原始目標要求的實際達成狀態之間的完成差**。
- 新增 [完成差核心研究模型 v0.2](../research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md)，以 T（Target）、I（Interpreted task）、A（Actual outcome）、J（Judgment）作共同比較結構，另記 AI completion claim C。
- 初版曾列出多個分析位置；反例測試後已修正：結果差只比較 T↔A；G1/G2 為成因診斷，G3 為判定誤差，C 為宣告可信度。這些不構成多種平行完成差。
- 已將 [AI／Agent benchmark 比較](../research/AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md)重新定位為完成差觀察資料：SWE-bench、OSWorld、WebArena、METR、OpenAI eval 的來源細節只用來辨識完成差鏈條的可觀察範圍與盲點，不再作獨立研究終點。
- **目前判定（反例修訂後）：** 完成差唯一結果差核心為 T↔A。G1/G2 是成因診斷，G3 是判定誤差，C 是宣告可信度；不能把它們當成三種完成差或加總分數。P1 反例顯示 G1 可存在但結果差為零；P3 顯示同一 T/A 可被不同 J 判成相反結果。八組合成反例只支持概念區分，不代表獨立驗證或普遍效度。

新增 [完成差收斂與可檢驗命題](../research/COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md)、[跨領域重新映射試點](../research/COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md)及[成對反事實壓力測試](../research/COMPLETION_GAP_COUNTERFACTUAL_STRESS_TEST_2026-12-11.md)。後者促成模型實質修訂。

### 下一步

1. 以真實可追溯 Agent／人機協作 run trace 建立 T、I、A、J 證據鏈；沒有 I 時不得倒推 G1/G2。
2. 取得獨立 A 參照，檢查 benchmark／evaluator 的 false pass 與 false fail。
3. 對既有跨領域資料按 T↔A 重新編碼，G1/G2 僅作有證據支持的成因診斷，G3 作判定誤差。
4. 只有真實反例無法被現有模型解釋時才修訂核心；不再因領域術語不同而新增完成差類別。


### 2026-12-11 — GHACT 第二輪逐事件重核：QWEN 與 GOOSE
- GHACT 登錄由 4 repositories／11 events 更新為 4 repositories／12 events，新增 GOOSE Issue #13736。
- QWEN #11929→PR #16669：最終 PR 僅 docs-only +6/-0，2026-12-02 合併並發布 v0.29.3；final head 的 Linux CI 成功，但 Windows test skipped。PR 自身文件目標支持 aligned；原始使用者閃屏問題因 Issue 仍 Open、WT 1.24 重測欄位未填、沒有 runtime fix／實機確認，維持 unknown/unverified。
- QWEN 中間程式碼方案的 AI review 指出 OS build 與 WT version 不等價、WSL 判斷錯誤及 Ink 重複 DECSET 層；該程式碼最終未進入合併 diff。這些是中間方案的 G1/G2 診斷，不可錯歸到 final docs artifact。
- GOOSE #13673：CI success，但 Live Provider Tests skipped；#13684：CI、MCP conformance、Live Provider Tests success；兩者各自只支持其限定 formatter/catalog 目標。
- GOOSE #13736：Issue 仍 Open；目前 main 的 databricks_v2.rs 仍將 model-service FQN 的 formatter model name 換成 placeholder model-service，與 issue 指出的 Max→xhigh 能力資訊遺失路徑一致；未找到實作 PR，只有志願者表示等 Ready 後願意加 local gateway request test，尚無 Databricks workspace 驗證。
- 這輪強化了同一 A 相對不同 T 可得不同結果的證據：QWEN 文件 PR aligned，但原始使用者症狀未驗證；GOOSE 的 formatter/catalog PR 各自 aligned，但下游 provider integration 仍 gap_confirmed at repository-source level。


### 2026-12-11 — MERIT #1004/#1005/#219 重新核驗
- #1004：Open、agent:ready。Claude-authored commit c849ea24 僅新增 failing integration test；current main provider-request.server.ts（SHA 69f92fae…）仍直接記錄 metadata，未見修復 normalization；未找到 implementation PR。判定為 repository-source/test 層級 gap_confirmed。
- #1005：Open、agent:ready。surviving mutation 顯示把 PDF 權限 work_on_grants 改為 read_workspace 後，既有 56 tests 仍通過；scratch probe 的非 manager 存取檢查失敗。current main application-pdf.ts（SHA 1197d961…）仍用 work_on_grants，故目前權限條件仍在；缺口是非 manager read/upload regression tests 尚未交付，不是已證實存在未授權 PDF 洩漏。
- #219：298 則 state comments 的 seq 1–298 無缺號；116 start、181 advance、1 rollback。這些是 state transition comments，不是 298 個獨立 runs。seq 125 記錄 Haiku dispatcher runs rollback 並要求 Opus re-audit。仍缺 scheduler/runner 原始紀錄、完整 run-to-PR mapping 及人類監督證據。


### 2026-12-11 — MERIT PR #64/#65 exact-head CI log 修正
- PR #64 Verify workflow success，但 Deferred verification full-ready job failure；Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes 成功，Runtime suites 有 20 個 Storybook/browser failures。
- PR #65 Verify workflow success，但 Deferred verification full-ready job failure；相同前述 package/build/static/tooling/security/probe steps 成功，Runtime suites 有 19 個 Storybook/browser failures。
- PR #65 作者明確表示 package tests at 100% coverage、pre-commit、五個 mutation checks 執行；persisted integration suites 未執行。不能把 package tests 或 Verify success 當成 persisted integration suite 通過。
- 兩個 PR 的 browser failures 都不能僅憑目前證據歸因於 PR diff，也不能把 full-ready job 宣稱全綠。已讀取原始 job logs，修正舊摘要的 CI 證據邊界。


### 2026-12-11 — GHACT 樣本單位修正
- 後續分析以有界 T episode 作為結果判定單位；Issue／PR／Commit／review／CI／release 是 trace events，不直接各自計為獨立任務。
- 同一鏈中不同 T（如 GOOSE formatter、catalog、Databricks integration）分開判定，但保留 episode 關聯；QWEN 原始症狀 T 與 docs-only PR T 也分開判定。
- Open、失敗、撤回、部分交付、未驗證事件均納入；AI provenance 與 T↔A 結果分離。
- 在完整抽樣框、episode 去重與可判定分母建立前，不計算成功率或工具排名。


### 2026-12-11 — QWEN #16669 最終 head 審查鏈補核
- Human reviewer 於 2026-12-02 09:45 審查的是前一個 docs-only head 90db7875；之後作者又修訂文件、補 Risk & Scope、merge main，最終 head 為 6715ef1。
- 最終 head 的 Qwen Code CI run 46857801233 與 Managed Agent gate 46857801185 成功；Windows Test、macOS 與部分 E2E jobs skipped。
- 但同一 exact head 的 Qwen Pull Request Review run 46857800851 失敗於 review-pr job；可見紀錄沒有顯示 human reviewer 對最終 head 再次審查。
- 因此 PR 文件 T↔A 仍有文件內容及 CI 支持，但 final-head review evidence 不完整；原始 Issue #11929 症狀仍 unknown/unverified。


### 2026-12-11 — GHACT 即時重核補充
- QWEN #11929 仍 Open。回報者 WT 1.24.11911.0 測試結果欄保留未填的「閃屏消失／閃屏依舊」選項模板，不能當作完成重測；conhost 對照仍屬單一回報者自述。PR #16669 明確未在真實 Windows Terminal 驗證 flicker。
- GOOSE #13736 仍 Open 並指派 michaelneale；唯一留言是 Luxe7 待 Ready 後接手的意向，提出 local gateway request test 與保留 user thinking_config override，未做 Databricks workspace 驗證。Current-main databricks_v2.rs blob 8dcb05b7 仍保留 model-service placeholder 路徑；source gap confirmed、runtime unknown。
- MERIT #1004（12/9）及 #1005（12/10）均新建、Open、0 comments、agent:ready。Current-main source blob 分別為 provider-request.server.ts 69f92fae、application-pdf.ts 1197d961；前者 settlement normalization 未修，後者兩個 access query 仍用 work_on_grants。#1005 是測試覆蓋缺口，不是已證實生產資料外洩。
- MERIT #219 全 298 則留言重讀，seq 1–298 無缺號；116 start、181 advance、1 rollback。state v2 部分含 startedAt、claim、lastRunAt、lastCommitSha、lastPrNumber 與掃描結果摘要；116 個 start 中 75 個有唯一 claim ID，41 個舊式／多 area start 沒有 per-target claim／startedAt。這些不是完整 raw run trace，也不能直接換算成獨立 run 數。
- 本輪維持有界 T↔A；QWEN 原始症狀 unknown、GOOSE source-level gap confirmed/runtime unknown、MERIT #1004 source-level gap confirmed、MERIT #1005 test-coverage gap confirmed、MERIT #219 unknown。未計算成功率。


### 2026-12-11 — 人類主導對照的 provenance 搜尋
- 對四個 GHACT repositories 以 "without AI"、"no AI assistance"、"AI was not used"、"written by hand" 搜尋 PR，未找到可核驗的明確 no-AI author-process statement。
- 此為有限關鍵詞搜尋，不代表沒有 human-led work；沒有明確證據的事件仍標 U，不轉成 H。暫不進行 AI-vs-human 成功率比較。
