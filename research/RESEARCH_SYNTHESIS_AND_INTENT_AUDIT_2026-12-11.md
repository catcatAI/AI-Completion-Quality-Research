# 研究整體整理與研究意圖縱向稽核（2026-12-11）

**文件性質：** 研究綜整／治理校正紀錄；不是總體研究結論。  
**狀態：** 第一輪整合完成；歷史對話逐字稽核、全庫逐筆語義稽核及真實 Agent trace 驗證仍未完成。  
**核心原則：** 研究問題以完成差收斂；既有工作流保留為觀測來源、證據取得方法、成因研究或介入實驗，不再各自發展成互不相干的「完成理論」。

## 1. 研究最初從哪裡開始

目前可由 2026-12-10 研究庫初始化紀錄及已檢索對話摘要支持的起點：

1. 使用者觀察到「研究難推進、專案難完成」，曾提出是否與 AI 太平均、是否未付費有關；這是待研究的疑問，不是已確認成因。
2. 更核心的觀察是「完成不等於完成」：美術、研究、交互、設計等領域也會出現產物存在、局部功能成立，但品質、意義、適用性或整體目的未必達成的問題。
3. 使用者要求獨立研究「AI 完成性與成果品質判定問題」，而不是只在某個產品專案內修補。
4. 研究沒有預設實際用途（「為研究而研究」）；但研究執行仍需有階段目標，避免只有抽象討論而無法蒐集、比較與驗證。
5. 後續使用者提出研究者期望、實際研究、AI 理解之間的落差，要求找出「差多少、差了什麼」；並要求蒐集完成定義及其缺失、進度、完成度、覆蓋度、難度、可解釋性、易懂性等。

**證據限制：** 本文件取得的是研究庫原始日誌及個人對話檢索摘要，不是完整逐字歷史匯出。除研究庫中有原文的內容外，不把摘要改寫成逐字引文。早期完整對話仍待回查。

## 2. 使用者原始意圖、後續修訂與助手推導

| 層級 | 內容 | 狀態／使用規則 |
|---|---|---|
| U-ORIG | 「完成不等於完成」；AI 可能以局部成果替代整體目標；美術、研究、交互等不只軟體工程 | 原始研究入口；不能縮成單純程式驗收 |
| U-ORIG | 研究者期望、實際研究、AI 理解之間存在落差，想知道差多少、差什麼 | 原始問題方向；須保留原始目標與實際結果 |
| U-ORIG | 最初疑問包括 AI 是否太平均、是否未付費 | 待檢驗假設，不可先當成因 |
| U-REV | 研究為研究而研究，不預設產品、商業、改善 AI 或通用標準等用途 | 明確限制；執行目標不能偷換成研究目的 |
| U-REV | 不同主張不應發散成不同完成細節分類；必須收斂為完成差，否則沒有研究結論 | 最新核心收斂要求，優先於舊有分類整理方式 |
| A-INF | CCSH、CIGH、G1–G6、IEODR、各種欄位及評分架構等助手命名或操作化 | 除非使用者明確採納，均只屬候選工具，不得回寫成使用者原始理論 |
| P-PLAN | 定義蒐集、CCDR、CCSH、CIGH、EOD、GHACT、PILOT-10 等研究方案 | 方案存在不等於已執行或已有發現 |
| X-EXEC/O-OUT | 來源查核、文件整理、試點、benchmark 比較、GitHub 事件追蹤及模型反例測試 | 逐項按實際證據判定，不以文件數或回合數代表完成 |
| V-VER | 獨立評估者、外部專家、盲評、重現、使用者驗收 | 多數尚未到位；AI 自我檢查不能替代 |

## 3. 收斂後的唯一核心研究對象

### 3.1 完成差（Completion Gap）

在明確範圍、目標環境及時間點下，比較：

- **T — Target：** 原始人類目標及當時可合理確立的必要條件。
- **A — Actual outcome：** 實際交付物、系統狀態或使用結果的可觀察證據。

唯一結果核心為 **T↔A**。

結果狀態：
- `aligned`：A 符合 T 中所有已確認必要條件。
- `gap_confirmed`：A 未滿足至少一項已確認必要條件。
- `unknown`：T 不足以建立判準、A 證據不足或不可比較。
- `conflict`：T 內部存在尚未解決的衝突。

0／>0 是邏輯狀態，不是可跨領域相加的數值分數。只有在準則、尺度與權重可辯護時，才另行量化。

### 3.2 其他變數的正確位置

- **I — Interpreted task：** AI 對 T 的理解／轉譯。只作過程證據。
- **G1（T→I）：** 有證據時診斷目標轉譯偏差；不能從失敗結果倒推。
- **G2（I→A）：** 有 I 與執行證據時診斷實現偏差；沒有過程紀錄時保持 unknown。
- **J — Judgment：** AI、benchmark、grader 或人類對結果的判定。
- **G3：** J 相對獨立 T↔A 參照的判定誤差，例如 false pass／false fail。
- **C — Completion claim：** AI 對外完成宣告；檢查宣告是否超過成果及證據所能支持的範圍。

G1、G2、G3、C 不構成四種完成差，也不可加總成完成分數。T↔A 是結果；其餘是解釋、測量及宣告的輔助分析。

### 3.3 重要時間與邊界規則

1. T 必須限定版本、範圍、環境與時間。
2. 原始要求未明示但當時可由上下文合理推知的必要條件，需有當時證據支持；事後新需求不得倒算為初次缺失。
3. 同一成果在不同時間可有不同 A(t)；後續失效不倒改先前時點的判定。
4. 完成活動、停止執行、工具呼叫成功、測試通過、PR 合併、交付接受，都只是局部事件或證據，不自動等於 T 達成。
5. 若 T 本身不完整、矛盾或無法操作化，應標示 unknown/conflict，而非以 AI 自行補完後宣稱達標。

## 4. 既有研究工作如何整合到同一主線

以下保留既有研究工作，不刪除歷史成果；但其定位統一改為「完成差研究的資料來源、測量、成因、背景或介入分支」，不是不同完成差本體。

| 既有工作流 | 在完成差研究中的位置 | 可回答的問題 | 目前證據狀態 |
|---|---|---|---|
| 完成定義總登錄／跨領域來源 | 幫助重建 T、辨認判定對象與有效邊界 | 各領域如何界定目標、必要條件及可接受證據？ | 探索性來源蒐集；非完整普查 |
| ACQJ 核心問題與品質判斷 | 研究 T↔A 的準則、Oracle 及證據充分性 | 什麼證據足以判斷 A 達到 T？ | 候選模型與方法；未完成效度驗證 |
| CCDR（要求覆蓋／難度） | T 的必要條件是否被識別及覆蓋；A 是否滿足 | 已列要求命中是否掩蓋未識別必要條件？難度如何影響命中？ | 外部研究整理、資料稽核及方案；自有模型實驗未完成 |
| CCSH（覆蓋形態） | 檢查 A 對 T 的覆蓋分布、深度與整合狀態 | 局部功能都存在，是否仍有跨項整合缺口？ | 概念及操作化草案；無完整實證 |
| CIGH（意圖落差） | T→I 的可追溯性與轉譯品質，屬 G1 診斷證據 | 原始意圖是否在 AI 理解與方案中被保留？ | 候選事件與方法；歷史原始資料／程式碼核驗未完成 |
| TEIA（目標環境意圖對齊） | T 的環境邊界及 A 的實際環境證據 | AI 是否把自身執行環境誤當目標環境？ | 候選分析框架；需真實案例驗證 |
| HADH（人機決策交接） | T 的授權／責任條件，以及 A 是否符合決策治理要求 | 哪些決策需人類作主？沉默、未回答或拒絕如何影響結果？ | 候選框架；需事件資料與使用者驗證 |
| EOD（曝光／學習／部署判定分布） | 解釋 T、I、J 形成的可能背景因素 | 人類參照、模型學習代理與部署操作條件是否不同？ | 有假設及研究設計；未招募、未執行、無參與者結果 |
| APP／遊戲概念擴散 | 研究樣本／語料中「應用」概念覆蓋及要求形成的背景 | AI 是否只命中代碼而漏掉 UI、互動、整合等目標條件？ | 探索性跨基準比較；無代表性語料／因果結論 |
| GHACT（GitHub 人機協作事件） | 真實 T、I、A、J 的事件鏈來源，優先驗證主線 | 有明確 AI 披露的真實工作中，提案、實作、測試、合併與後續結果如何對應？ | 已核驗 merit 部分 Issue／PR／Commit；單一專案、事件鏈不完整 |
| 交付後維護／作品迭代／出版可靠性 | A(t) 的時間追蹤及後續證據 | 當下交付與長期有效性是否不同？後續缺陷是否改變新的時間點判定？ | 問題與來源線索；縱向實證不足 |
| 研究過程自身稽核 R0 | 將本研究當作一個 T↔A 案例，檢查研究意圖、研究方案、實際執行與研究產出 | 助手是否把研究目的換成工具建置、分類擴張或文件整理？ | 第一輪核心文件與對話摘要核對；非完整逐字稽核 |
| PEP／PILOT-01–10 | 可能的介入與方法測試分支，不是研究主體 | 某種執行包是否改善 T 理解、要求發現及 A↔T 判定？ | PILOT-01–09 為作者側探索試跑；PILOT-10 未達正式比較門檻 |

## 5. 目前已取得的研究證據與可支持結論

### 5.1 定義及跨領域來源

已蒐集軟體／系統工程、專案管理、建築 commissioning、教育學習成果、醫療療程、藝術、研究可重現性及 AI lifecycle 等來源。它們顯示各來源的 T、A、判定目的與時間邊界不同。

**可支持：** 不應把流程結束、規格符合、目的達成、交付接受及長期有效性混成同一訊號；不同領域可以用同一 T↔A 比較方式，但準則與證據必須依領域而定。

**不可支持：** 已經蒐集所有完成定義、已有通用跨領域品質分數、所有來源均有實際執行證據。

### 5.2 AI／Agent benchmark 比較

已探索 SWE-bench、OSWorld、WebArena、METR 與 OpenAI Evaluation Best Practices，另納入 SWE-bench evaluator 有效性批判及 SWE-Bench+ 資料品質研究。

**可支持：** benchmark pass 是特定任務、環境、Oracle 與版本下的 J；不同 benchmark 的成功判定不能直接視為真實世界完成率。Evaluator 本身需要獨立核驗。

**不可支持：** benchmark 分數等於部署成功、使用者目標達成或長期可靠性；不能從 benchmark 描述推斷缺少的 I 或真實 A。

### 5.3 PILOT-01 至 PILOT-09

已做多輪作者側合成案例、需求完整／缺失注入、負向控制、領域推導、Oracle、條件敏感性、語義不變性及完成差反事實測試。

**可支持：** 模型在作者設計案例中能區分 T↔A 結果、過程偏差、判定錯誤及代理訊號；舊版把 G1/G2/G3 當並列完成差會造成概念混淆。

**不可支持：** PEP 已改善模型效能、模型能找到所有未知要求、模型可可靠歸因、評估者一致性或真實使用成效。

### 5.4 PILOT-10

A 裸模型、B 一般完整性提示詞、C PEP 的三臂比較設計已建立；開發案例 16 個均有處置（12 packetized、4 deferred）；smoke 有 11 個 blocks，其中 8 個三臂完整、3 個無效。

**可支持：** 比較設計及部分管線診斷已完成；已發現 raw payload／blind output 可核驗性、隨機化、環境凍結及獨立評估者等缺口。

**不可支持：** 正式效果比較已執行、已盲評、PEP 優於 B 或 A、已完成跨模型驗證。PILOT-10 不應佔據整個研究主線。

### 5.5 GHACT 真實事件初步證據：dmprav/merit

已直接讀取 GitHub Issue #1004、#1005、PR #64、#65 及相關 merge commits；另直接核驗 alinademi/quantum-algos Issue #536 的完整限定事件鏈。既有 GHACT 登錄包含 merit、goose、qwen-code 三個 repositories、10 個事件；新增 quantum-algos 後為 4 repositories、11 個事件；再新增 GOOSE #13736 後為 4 repositories、12 個事件。這些是探索性事件登錄，不代表所有事件均已重新核驗。

- Issue #1004：Open、標記 agent:ready。Claude commit c849ea243e401f20e8419d3c853cc4637ebd9ab7 的 author/committer 為 claude，Co-Authored-By Claude Opus 5.5，並連結 Claude Code session；該 commit 只新增 failing integration test，沒有修復程式碼。直接讀取 current main 的 provider-request.server.ts（blob SHA 69f92fae99c6bfa163521a1630a035163272ad40），recordReplyMetadata 仍直接把 provider metadata 傳給 attempt.record，未見 issue 提出的 normalization。未找到 implementation PR。T↔A 在該 issue 的 settlement 行為目標上 gap_confirmed at repository-source/test level；不能把 failing test commit 當成修復。
- Issue #1005：Open、標記 agent:ready。目標是建立 integration tests，證明一般 workspace member／reviewer 無法讀取或上傳 application PDF，而 program manager 可以。Issue 提供 surviving mutation：把 work_on_grants 改為 read_workspace 後，現有 56 tests 仍通過，但 scratch probe 的非 manager 讀取檢查失敗；還指出 round-upload 權限測試全由 program_manager 執行。直接讀取 current main 的 application-pdf.ts（blob SHA 1197d961538c19ae10180bb084ae25d1b2043118），兩個查詢仍使用 work_on_grants；目前程式碼權限條件未被改壞，但測試目標仍未交付。未找到 implementation PR。故此案是 test-coverage T↔A gap_confirmed，不可誤報為目前已有未授權 PDF 洩漏。
- PR #64：已合併文件維護，Claude Code 生成披露；修改兩份文件，修正過時說明；PR 自己仍列出文件導覽缺口 follow-up。Exact-head Verify workflow 成功；Deferred verification 的 full-ready job 中 Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes 成功，但 Runtime suites 失敗（20 個 Storybook/browser cases）。文件 PR 本身可在限定範圍判定；不能把 full-ready job 說成全綠，也不能把廣泛 browser failures 歸因於 docs-only diff。
- PR #65：已合併測試維護，Claude Code 生成披露；兩個 test files +110/-132。作者聲明 package tests at 100% coverage、pre-commit 及五種手動 mutation checks；每個 mutation 現在至少令一個 access test 失敗。作者明確說 persisted integration suites 未執行。Exact-head Verify workflow success；Deferred verification 的 Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes 成功，但 Runtime suites 失敗（19 個 Storybook/browser cases）。因此局部 access unit-test 目標有證據；不能聲稱 persisted integration suite 或 full-ready runtime suite 通過。
- Issue #219：長期 scout 狀態紀錄，Claude Code 生成披露。本輪讀取全部 298 則 comments：298 個 state sequence 由 1 到 298 無缺號；116 個 start、181 個 advance、1 個 roll back。這些是狀態轉換留言，不是 298 個獨立 run。seq 125 明確記錄先前由 Haiku dispatcher 執行的 runs 被 rollback，要求由 Opus re-audit。latest state 更新至 2026-12-10，顯示多個 area／mechanism 的 cursor 與 lastRunAt。仍缺 scheduler／runner 原始紀錄、完整 run-to-PR mapping、各輪產物及人類監督證據，不能直接稱完全自主 Agent，也不能用留言數作成果數。

**目前最重要發現：** 真實事件鏈必須把提案、測試、實作、審查、合併、未執行測試及後續事項分開。GitHub issue open／PR merged 不是完整目標完成的替代品。這些事件尚缺完整執行軌跡 I、部分原始 artifact／CI 證據及後續使用結果，故 G1/G2 不可全面歸因。

## 6. 研究目前成熟度

| 層面 | 狀態 | 可宣稱範圍 |
|---|---|---|
| 原始研究問題 | 有對話摘要與初始化日誌支持 | 起點已重建一部分；逐字歷史未完整 |
| 研究意圖治理 | 已建立 U-ORIG/U-REV/A-INF/P-PLAN/X-EXEC/O-OUT/V-VER 區分 | 可防止來源混淆；尚未全庫逐筆套用 |
| 完成差核心模型 v0.2 | 已有跨領域作者側映射及八組反事實合成測試 | 概念候選具初步一致性；真實效度未知 |
| 跨領域來源蒐集 | 探索性、多來源 | 不代表系統性回顧或窮盡 |
| AI／Agent benchmark | 第一輪來源比較 | 能比較各自 J／Oracle 邊界；缺少普遍化證據 |
| 真實 Agent／協作 trace | 4 repositories／12 events 探索性登錄；本輪直接重核 merit 部分事件、quantum-algos #536、QWEN #11929→#16669、GOOSE #13673/#13684/#13736；其餘事件仍待逐筆重核 | 探索性真實案例；樣本量與 trace 完整度仍不足 |
| PEP | 0.1.1-draft | 可試用候選，不是已驗證方法 |
| PILOT-01–09 | 作者側探索性試點 | 只支持案例與方法問題辨識 |
| PILOT-10 | 開發與 smoke 階段 | 正式 A/B/C 比較尚未開始 |
| 獨立效度／重現 | 尚未完成 | 不可宣稱評估者一致性、跨模型效度或外部重現 |
| 總體研究結論 | 尚未完成 | 目前只有候選模型與有限探索性發現 |

## 7. 研究主線的重新排序

### 主線 A — 完成差本體與可觀察證據（最高優先）

1. 固定 T↔A 作為唯一結果核心。
2. 用真實案例測試不同領域是否都能在有界 T、可觀察 A 下分析；遇到無法比較者保留 unknown/conflict。
3. 取得足以獨立檢查 A 的證據，評估 J 是否 false pass／false fail。
4. 只有在取得 I／執行軌跡時才做 G1/G2 成因診斷。

### 主線 B — 真實 Agent／人機協作事件追蹤

1. 完成 merit 現有事件的 issue → PR → commit → review → CI → merge → follow-up 鏈。
2. 優先尋找原始產物、實際測試紀錄及獨立環境狀態；缺少就標未知。
3. 找其他有明確 AI 使用披露的專案重複追蹤，納入未合併／失敗事件，避免只取成功樣本。
4. 建立事件級 T、I、A、J、C 證據表；避免把同一事件鏈拆成多個成功樣本。

### 主線 C — T 的完整性及未知缺失

1. 以 CCDR／完成定義來源研究 T 的必要條件如何建立。
2. 區分明示要求、上下文可推知要求、事後新需求、可選擴展及真正 unknown。
3. 研究未知缺失檢出率時，明確指出分母不可知的限制；不可把檢查輪次或清單覆蓋率當成真正未知覆蓋率。

### 主線 D — 時間、環境與人機治理邊界

1. 用 TEIA 將目標環境作為 T/A 的比較邊界。
2. 用 HADH 記錄授權及決策責任，不能把沉默視為同意。
3. 以交付後維護、作品迭代及研究更正資料觀察 A(t)，不倒算早期結果。

### 支線 E — 形成機制與介入效果（延後）

EOD、模型學習／曝光分布、APP token 擴散、PEP/PILOT-10 等，只有在主線已取得可靠 T/A 與事件資料後，才評估它們能否解釋差距或改善結果。不可先把某個假設當成根因。

## 8. 下一步執行清單（研究問題優先）

| 順序 | 工作 | 產出／停止條件 |
|---|---|---|
| 1 | 對現有跨領域試編碼與 claim-level 欄位重新對齊 T↔A | 把欄位保留為來源抽取／證據欄，不再擴張完成類型；完成一批真實來源重編碼 |
| 2 | 深追 merit #64/#65、#1004/#1005、#219 的原始資料 | 保存 issue、PR、diff、reviews、commit、CI 及缺漏；明確標示不可觀察部分 |
| 3 | 建立真實 trace 的 T/I/A/J/C 最小證據表 | 沒有 I 不做 G1/G2；沒有獨立 A 不判 G3 |
| 4 | 逐筆重核既有 GOOSE／QWEN 事件及其他專案 | 至少包含未完成／未合併事件；先做描述性比較，不作因果推論 |
| 5 | 回查歷史對話及研究庫文件間的意圖變更鏈 | 只引用可取得原文；摘要來源明確標示；找出未記錄的範圍變更與下游影響 |
| 6 | 重新檢查 PEP/PILOT-10 是否仍對應核心研究問題 | 若不能回答主線問題，降為支線，不再投入 Runner 基礎設施 |
| 7 | 在有真實證據後再寫階段性研究結論 | 必須同時列支持、反例、unknown、適用範圍及可推翻條件 |

## 9. 明確不做的事

- 不再新增 G1/G2/G3 以外的完成差類型；它們也不是完成差類型。
- 不把不同領域的完成主張做成彼此獨立的理論終點。
- 不為了湊案例數而把未指定技術細節升格為必要要求。
- 不把 AI 自評、benchmark pass、測試通過、PR merge、Issue close 或文件存在視為獨立真值。
- 不將計畫、設計、smoke、作者側試編碼寫成正式實驗或外部驗證。
- 不把後續需求擴張倒算成原始缺失。
- 不把 Runner、文件整理、索引維護等基礎設施工作當成研究主線進度。
- 不因使用者說「繼續」就視為接受助手所有新增命名或分類。

## 10. 本輪總結

研究已從「完成不等於完成」的跨領域觀察，逐步收斂到一個可共同檢查的結果問題：**在有界目標、環境與時間下，實際成果 A 是否達到目標 T？**

目前最有價值的進展不是完成定義分類數量，而是建立 T↔A 單一結果核心，並發現過程理解、實際執行、評估器判定與完成宣告不能互相替代。作者側反例已指出舊模型混淆，但真實 run trace、獨立 A 參照及獨立評估尚不足。

因此目前應把研究狀態判為：**核心問題已收斂；候選模型已有概念壓力測試；真實證據驗證正在起步；總體研究尚未完成。**


## 11. 真實協作事件補充核驗（2026-12-11）

對 dmprav/merit 的 PR 事件再核對 GitHub API 的 reviews、files 與 Actions runs：

- PR #64 與 PR #65 的 GitHub review API 均回傳空陣列；因此目前沒有可引用的正式 PR review record。PR #64 內文提及 Greptile Bot 摘要，但不能把它當作 GitHub review API 中的獨立 review 記錄。
- PR #64 的 merge commit 觸發／關聯到一筆 2026-11-13 的排程型「Deferred verification」workflow run，結果為 failure。這是合併後的排程 run，不足以證明 PR 本身造成失敗，也不能視為 PR 的完整測試結果；但它提醒研究者不能只記錄 PR 內文的成功描述而忽略同一 commit 可查到的失敗檢查。
- PR #65 的該 SHA 查到一筆成功的 Actions run，但 workflow 名稱是「Push on main」、事件類型為 dynamic、路徑是 CodeQL 動態程式碼掃描；不能將它誤記為 PR #65 所述 package tests 或 mutation checks 的 CI 證明。
- PR #65 內文聲稱兩個 package test commands、pre-commit checks 在 100% coverage 下通過，並由作者手動執行五項 mutation checks；這些仍是 PR／commit 文字中的執行紀錄，尚未取得原始終端輸出或可重現環境，因此證據強度低於可獨立重跑的原始紀錄。
- PR #64 的兩個檔案 diff 可直接核對；PR #65 的兩個測試檔 diff 可直接核對。這支持「實際變更存在」，但不單獨證明所有預期行為已正確。

**修正後判讀：** PR #64/#65 均可確認已合併且有實際變更；PR #65 有詳細的作者側測試與 mutation 執行主張，但目前未取得可驗證的測試 CI run；PR #64 另有一筆合併後排程驗證失敗。故兩案的 T↔A 只能限定於各自 PR 的變更範圍，整體正確性仍為部分可觀察／unknown。不得將兩個 PR 標成無條件完成成功案例。


### Actions job-level 補充
- PR #64 merge SHA 的排程型 `Deferred verification` workflow 只有一個 `full-ready` job：Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes 均成功；`Runtime suites` 失敗，整體 workflow failure。這是合併後排程執行，不能推定失敗由 PR #64 引起；但它提供了比「整個 workflow failure」更精確的結果範圍。
- PR #65 merge SHA 的 `Push on main` workflow 只有兩個 CodeQL 分析 job（actions、javascript-typescript），均成功；沒有 package test job 或 mutation test job。因此不能用這次 Actions 成功證明 PR #65 的功能測試。
- 目前未取得失敗 Runtime suites 的原始 log bytes；具體失敗原因保持 unknown。


## 12. 第二個直接核驗的真實 Agent 協作案例：alinademi/quantum-algos #536

**事件：** Issue #536 — “Make map input and filter boundaries distinguishable in both themes”。  
**來源：** https://github.com/alinademi/quantum-algos/issues/536  
**狀態：** Closed，2026-12-11；對應 main merge commit `55ede65b2fde1e1062d85c46c65d4b52e3a63fea`。

### T：原始目標
Issue 明確要求：在 light/dark 兩種主題中，讓地圖搜尋輸入、view selector 與 filter controls 的必要元件邊界可辨識；必要邊界至少達 WCAG 2.2 SC 1.4.11 3:1；保留 focus 與 selected state；涵蓋四種寬度；需人工視覺檢查及計算對比；不得 redesign。這是有界且可測量的 T。

### I：可觀察的任務轉譯／協作軌跡
- 2026-12-10，Issue comment 由 ChatGPT Codex Connector 發布：`Lock: GPT`，指定沿用既有 `--ink-2` token、保留 focus/selected 狀態，並新增四種寬度、兩種主題的 browser-computed contrast regression。
- 同日後續 comment 由同一 connector 發布：`Unlock: GPT`，附 commit `74a13988...`，描述四種控制邊界修改及八個對比回歸測試。
- 2026-12-11，Claude Code 接手同步主線；兩次 sync commit 保留原本限定 diff。
- 最終 reviewer comment 自稱 Claude Fable observer，說明在 detached worktree 對 exact SHA 做獨立檢查，且未參與原始實作。
- 這些紀錄可觀察到部分任務轉譯、實作交接及審查程序；仍不能還原模型完整內部推理，也不能把 AI 自述當作完全獨立的人類驗收。

### A：實際成果
- 最終合併 diff 的功能範圍是 `src/components/map/Finder.astro` 四處 border token 由 `--rule` 改為 `--ink-2`，以及 `scripts/browser.test.mjs` 新增八個 contrast/browser regressions。
- Reviewer 對 15 個邊界重新計算 WCAG 對比：舊值 1.371:1 light／1.522:1 dark；新值 6.589:1 light／8.328:1 dark；對 control fill 亦達 7.236:1／8.032:1。
- Reviewer 檢查四種寬度（320、390、768、1280）與兩種主題，共 8 個組合；另檢查 focus outline、selected state、axe、layout、keyboard interactions。
- Reviewer 記錄 exact SHA `12a43252921e9b0e521e05ddcd87b4069ecd0e4c` 的本機驗證：3,288 tests pass、0 fail；345-page build；browser focused tests 12 pass；negative control 使用舊 `--rule` 時新測試如預期失敗。
- GitHub Actions 對 exact SHA `12a432...` 的 Check workflow run `48728639088` 為 success，job steps 包括 type-check、math/simulation tests、build、Chromium install、browser/accessibility checks、reference checks 及 evidence regressions。
- Issue close event 指向 merge commit `55ede65...`；該 commit 的 diff 包含上述兩個檔案變更，且 main branch 最新 merge history 已包含該 commit。

### J：判定與證據
此案比 MERIT 的兩個 PR 有更完整的可追溯驗收鏈：明確 T、GPT 執行紀錄、實際 diff、精確數值、負向對照、AI observer 的 exact-SHA review、CI success、merge 及 issue close。可支持「Issue #536 的限定範圍目標已達成」的初步判定。

**限制：**
- Claude Fable 是另一個 AI observer，不是獨立人類專家；獨立性是工作區／角色分離的程序性主張，仍非外部評估者效度證據。
- 主要視覺驗收由 owner comment 及 AI observer 報告；未取得真實終端使用者研究或外部可及性專家審查。
- 此案只支持指定地圖控制邊界，不代表整個網站或所有元件均符合 WCAG。
- 不應因 Issue 已關閉就推論長期使用者結果。

### 完成差判定
- **T↔A：** 在該 Issue 明確範圍內，現有證據支持 `aligned`。
- **G1：** 未見可確認的目標轉譯偏差；I 記錄不完整，因此不宣稱已證明沒有 G1。
- **G2：** 實際 diff、測試及 exact-SHA CI 支持限定範圍實現達標；不外推未測行為。
- **G3：** 此案例的 AI observer／CI／作者評估大致一致，但不能以同一事件內的 AI review 證明通用 evaluator 效度。
- **C：** Issue close 與交付範圍相符；不能擴大宣告至整體網站可及性。

## 13. GHACT 既有樣本盤點修正

本輪讀取既有 `case_studies/GHACT_EVENT_REGISTER.md` 後，發現此前綜整只強調 merit，漏列了已登錄的其他公開專案。現有登錄表在本次新增前已包含：
- `dmprav/merit`：5 個事件。
- `aaif-goose/goose`：4 個事件（3 個 merged PR、1 個 open issue）。
- `QwenLM/qwen-code`：1 個事件。
合計 3 個 repositories、10 個事件登錄。另新增 `alinademi/quantum-algos` Issue #536 及 `aaif-goose/goose` Issue #13736，現為 4 個 repositories、12 個事件登錄。

**重要狀態修正：** 這不表示 12 個事件都已在本輪重新核驗。本輪直接重核 MERIT 部分事件、quantum-algos #536、QWEN #11929→#16669 及 GOOSE #13673/#13684/#13736；其他事件仍依原登錄證據狀態處理。各事件仍需補齊 exact-SHA CI、review、artifact、後續結果及人類介入證據。

這次修正也改變下一步：不再把「尋找第二、第三個專案」當成未開始工作；目前已有多專案探索樣本，優先工作是**逐事件核驗及以 T↔A 重新編碼**，並對尚未核驗的事件標註其真實狀態。


## 14. 第一輪真實案例之間的對照（暫定觀察，不是因果結論）

目前直接核驗的 merit 與 quantum-algos 事件，呈現了不同的 T↔A 可觀察狀態：

- MERIT #1004/#1005：需求／測試缺口被提出，但修復或完成證據未出現；應保留 gap/unknown，而非以提案內容充當成果。
- MERIT PR #64/#65：各自限定的文件／測試變更已合併，但 PR 文字、workflow、CI jobs 與後續事項並不完全等價；不能把 merge 當成整個目標完成。
- quantum-algos #536：T 具體、量化且有範圍；實際 diff、八個回歸案例、負向對照、精確 SHA 的 AI observer 審查、CI、merge 形成較完整證據鏈，因此在 Issue 限定範圍內可初判 aligned。

**目前可提出的研究假設（尚未驗證）：** 真實任務的完成可觀察性與可判定性，可能不只取決於模型能力或任務難度，也取決於 T 是否可操作化、Oracle 是否可執行、A 是否留存、以及是否存在獨立於產出者的檢查。這可能是解釋案例間差異的因素，但目前案例少、任務類型不同、AI／人類分工不同，不能推論因果，也不能回答「是否因未付費」或「AI 是否太平均」。

下一步應建立跨案例一致的最小 T/A/J 證據欄位，先逐案重核而非計算成功率；再選擇可比較的任務類型與失敗案例，檢查上述假設能否被反例推翻。


## 15. QWEN-001 重新核驗：PR 合併不等於原始使用者問題完成

**追蹤鏈：** QwenLM/qwen-code Issue #11929 → PR #16669 → release v0.29.3。  
- Issue: https://github.com/QwenLM/qwen-code/issues/11929
- PR: https://github.com/QwenLM/qwen-code/pull/16669
- Final PR head: 6715ef1ad492997f4b3eb8b9972ddb06d4dd4f34
- Merge commit: 5ce6007154e76d0c61de29c003d473843ae75661
- Exact-head CI runs: Qwen Code CI 46857801233; Managed Agent gate 46857801185.

### 原始 T（Issue #11929）
使用者在 Windows Terminal 1.12、Windows 11 build 22631.5472、Qwen Code 0.23.4、Node 22.23.2 環境下，要求模型 token streaming 平滑增量刷新，不應跳帧／閃屏。Issue 附有錄影，並提供 conhost 對照測試。原始回報者曾留言表示升級 WT 至 1.24，但重測結果仍是未填寫的二選一佔位文字；Issue 目前仍為 Open，未取得實際症狀消失證據。

### I：可觀察的方案轉譯與修訂
- PR 初期嘗試加入 Windows／WSL synchronized-output capability detection，以 OS build、WT_SESSION 及 kernel release 推斷 DECSET 2026 支援。
- Qwen review 在 2026-11-08 至 11-20 多輪指出：Windows OS build 不等於獨立更新的 Windows Terminal 版本；WSL 分支預設不可達；WSL1／WSL2 kernel 格式辨識錯誤；Ink 7.0.3 已自行輸出 DECSET 2026，新增第二層可能只造成巢狀標記，無法改變終端實際繪製結果。
- Reviewer 多次明確披露未完成的 reverse audit、Windows CI skipped、package build/test timeout 等審查缺口；後續 review 曾建議由 maintainer 承擔 residual risk，而不是宣稱程式碼已被完整驗證。
- 2026-11-29，作者明確將最終 PR 改為 documentation-only，指出 Ink 7.0.3 已為 interactive TTY frames 輸出 DECSET 2026，並承認 Windows flicker 尚未在實機驗證。原本程式碼與測試改動不在最終合併 diff。

### A：最終實際成果
- 最終 PR 只修改 `docs/users/support/troubleshooting.md` 一個文件，+6/-0；沒有 runtime code change。
- 文件說明 synchronized updates、Windows Terminal／tmux 版本建議、conhost 限制及 Qwen Code environment overrides。
- 最終 head 6715ef1 的 Qwen Code CI run 46857801233 為 success：Lint & Static、Linux build/unit tests、Integration Tests 等已執行項目成功；Windows Test、macOS tests、部分 E2E／sandbox jobs 為 skipped。Managed Agent gate 46857801185 success。但 exact-head Qwen Pull Request Review run 46857800851（pull_request_target）failure，失敗 job 為 review-pr；fallback comment 成功。故不能將先前 head 的 human approval 或 final CI success 擴張為最終 head 已通過所有 review workflow。
- Human reviewer 於 2026-12-02 09:45 核對當時 head 90db7875（docs-only、+6/-0）及文件聲明；之後作者又調整 tmux 版本文字、補 Risk & Scope 並 merge main，最終 PR head 為 6715ef1。18 個舊 review threads 因最終 diff 已不再包含舊程式碼而 resolved/dismissed。可見紀錄未顯示 human reviewer 對最終 head 6715ef1 再次審查。
- 原始 Issue #11929 仍 Open，沒有 reporter retest、真實 Windows 終端修復證據或 post-release symptom confirmation。

### J：必須對準各自的 T
1. **PR #16669 的文件交付目標：** T↔A 支持 aligned。最終文件存在、範圍符合 docs-only PR，final review 核對內容，適用的 Linux CI 成功。Windows runtime test skipped 不構成這個文件-only 變更的直接失敗證據。
2. **原始 Issue #11929 的使用者症狀目標：** T↔A = unknown／unverified。原始症狀有錄影與對照證據，但最終 PR 沒有 runtime fix，WT 升級後重測欄位未填，Issue 仍開啟。不能因文件已合併或版本已發布而宣稱症狀解決。
3. **中間程式碼方案的診斷：** G1 有直接證據：以 Windows OS build 代替 WT capability／version，與 T 所需能力條件不等價。G2 亦有中間版本程式碼與 review 證據：WSL 格式／條件錯誤，以及新增 wrapper 與 Ink 已有輸出形成重複層。這些是被撤下的中間方案缺陷，不得錯寫成最終合併 artifact 的缺陷。
4. **G3：** 多輪 AI reviewer 發現重要缺陷，但 final review 僅驗證 docs-only artifact；不能把 reviewer 曾指出缺陷、後來被移除，解讀成原始使用者目標已驗收。
5. **C：** 作者最終明確把 PR 限定為文件交付，承認症狀未在實機確認，沒有把 merged PR 說成已修復原始 bug；這個範圍控制是正向證據。

### 本案研究價值
這是明確的雙重結果例：
- 同一份最終 A，相對 PR 的文件 T 可以 aligned；
- 相對原始使用者症狀 T，仍 unknown／unverified。

它直接證明「PR merged」「release published」「CI success」都必須回到各自的 T 才有意義。也顯示 AI reviewer 的發現可以促成範圍修訂，但 reviewer 發現缺陷、程式碼撤回、文件完成和使用者問題解決是不同證據事件，不能混成單一成功。

**下一步：** 不要把 QWEN-001 當作 AI 成功或失敗率的一個簡單計數。保留雙層 T↔A 記錄，追蹤 Issue #11929 是否由回報者補上 WT 1.24 重測及是否在真實環境確認問題解決。


## 16. GOOSE-005 重新核驗：Gemini 4 能力補齊後仍有 Databricks 整合缺口

**追蹤鏈：** GOOSE PR #13673 → PR #13684 → Issue #13736。  
- PR #13673: https://github.com/aaif-goose/goose/pull/13673
- PR #13684: https://github.com/aaif-goose/goose/pull/13684
- Follow-up: https://github.com/aaif-goose/goose/issues/13736

### T：各自的目標
- #13673：Gemini 3+ provider 應依模型能力映射 thinking effort；Gemini 4 Neon／Hydrogen 的 Max 應能送 xhigh。
- #13684：把 Gemini 4 Neon 加入 canonical model catalog，讓 provider/model metadata 與 reasoning efforts 可被解析。
- #13736：在 Databricks v2 model-service 路徑，選擇 Max 時仍應將 Gemini 4 Neon 的 thinking_level 設為 xhigh，而不是 high；同時保留使用者明確傳入的 thinking_config override。

這三個目標有關聯，但不是同一個 T。#13673／#13684 的完成不能自動代表 #13736 完成。

### I：問題轉譯及證據
- #13673 PR 使用 catalog reasoning_efforts 對應模型可用等級；新增 xhigh，涵蓋 Google provider 與共用 formatter。
- #13684 新增 23 個 Gemini 4 Neon catalog entries，並加入 Databricks service name 映射及 Max→xhigh 測試。
- #13736 的報告者檢查 Databricks v2 原始碼後指出：model service FQN 路徑會先將 model name 換成 placeholder `model-service` 再呼叫 OpenAI formatter；因此 formatter 無法取得 Neon catalog reasoning_efforts，Max fallback 成 high，之後被映射到 Gemini thinking_level。
- 本輪直接讀取目前 main 的 `crates/oi-kit-providers/src/databricks_v2.rs`，SHA `8dcb05b7a0fc3ccc2620f3567122329a4faae494`；第 404 行仍將 `format_config.model_name` 設為 `model-service`，後續 Gemini mapping 仍把 reasoning effort 轉為 thinking_level。這支持目前 repository source path 尚未改掉該 placeholder 根因。
- Issue #13736 仍 Open；目前只有一則留言，志願者表示等 Ready 後願意做 local gateway request test，並明確說尚未在 Databricks workspace 驗證。未找到 implementation PR。

### A：實際成果及 CI 邊界
- PR #13673 merge commit `42055e73fda21edd8f3056a5eef682d08589aef0`；CI、unused-dependency、MCP conformance 成功，但 Live Provider Tests skipped。PR 自述 739 unit tests、fmt、clippy 通過；未做 live Google xhigh request。
- PR #13684 merge commit `ea5dded738a46e1eac591642316ca8500a1e8158`；CI、MCP conformance、Live Provider Tests 成功；catalog tests 包括 Databricks service name 映射及 Max→xhigh，但不是 Databricks workspace 真實服務驗收。
- PR #12105（同一 GOOSE 樣本的另一事件）本輪核對 exact-head Actions：CI、Live Provider Tests、MCP conformance、Documentation Site Preview 成功；這只補強該 PR 自身證據，不代表 #13736。
- #13736 沒有修復 artifact、gateway regression test、live Databricks request 或 issue closure。

### 完成差判定
- **#13673 T↔A：** 支持 aligned（限 PR 定義的通用 Gemini 3+ formatter/unit test 範圍）；Live Provider Tests skipped，故不宣稱 live Google provider 完成驗收。
- **#13684 T↔A：** 支持 aligned（限 catalog entry 與其自動化測試）；Live Provider Tests 成功，但不等同 Databricks workspace 端到端驗收。
- **#13736 T↔A：** gap_confirmed at repository-source level：當前 main 仍保留已被指出的 placeholder model path，Issue Open，沒有實作 artifact。實際 Databricks runtime request 的錯誤是否在使用者 workspace 發生，仍缺 live evidence。
- **G1/G2：** #13673/#13684 各自的 T 有完成；#13736 暴露跨層整合缺口。不能僅因前兩個 PR 已合併就推斷原本設計完整；目前沒有足夠完整的 agent execution trace 去把 placeholder 選擇歸因給某個模型或單一實作者。
- **G3：** #13673/#13684 的局部 tests 並未檢出 #13736 的整合路徑缺口；這說明測試範圍／Oracle 覆蓋有限，不足以單獨證明 evaluator false pass，除非明確聲稱那些 tests 已驗證 Databricks v2 的 Max→xhigh。
- **C：** PR 文字限定在其各自變更範圍；目前未見把 #13673/#13684 宣稱成 #13736 已修復的證據。

### 本案研究價值
這是跨層整合缺失的真實候選案例：provider formatter 與 catalog 各自有局部測試，但特定 provider 的 model-service placeholder 使模型能力資訊在路由中遺失。完成差不一定發生在單一程式碼函式，也可能出現在兩個已完成子目標的整合路徑上；但最終判斷仍然只有 T↔A，無須新增完成差類型。

**下一步：** 追蹤 #13736 是否轉 Ready、是否建立 PR、是否加入保留 user override 的 gateway request test，以及是否取得 Databricks workspace 真實請求證據。


## 17. 第二輪真實案例對照：原始使用者目標、局部 PR 目標與整合目標

本輪把 QWEN 與 GOOSE 追蹤結果加入既有 MERIT／quantum-algos 對照，得到三種不同的證據形態：

1. **QWEN：局部文件交付 aligned，原始使用者症狀 unknown。** PR #16669 最終只交付 troubleshooting 文件，文件目標可判定達成；但 Issue #11929 的 Windows Terminal 閃屏沒有 runtime 修復或使用者重測。中間程式碼方案的錯誤在合併前被移除，不能歸到最終 A。
2. **GOOSE：前置元件 PR aligned，下游整合路徑 gap_confirmed。** PR #13673 的通用 thinking-level formatter、PR #13684 的 Gemini 4 Neon catalog 各有局部測試及 CI；但 Databricks v2 將模型名換成 placeholder 的路徑仍在 current main，Issue #13736 尚無修復 artifact。這是目前 repository-source 層級的 gap，不代表已在真實 Databricks workspace 端到端重現。
3. **quantum-algos：有界可及性 Issue 在限定範圍內 aligned。** 它有明確量化 T、diff、negative control、AI observer exact-SHA review、CI 與 merge；但缺獨立人類專家及終端使用者驗收。

### 研究方法上的收斂

- 對同一 A，必須先說清楚比較的是哪個 T。QWEN 的文件 PR T 與原始 bug T 不同；不能只用一個「PR 完成」標籤代替兩者。
- 對多個子元件各自通過測試，仍要檢查原始整合路徑的 A。GOOSE #13673/#13684 的局部完成沒有消除 #13736 的 provider integration gap。
- CI 的 success、skipped、not run、manual assertion 必須分開；只要與 T 有關的目標環境／測試未執行，就不能默認通過。
- AI reviewer 發現缺陷是有價值的 J 證據，但 reviewer 自身也需要範圍、執行完整度、原始資料及獨立性檢查。
- 成功、失敗與 unknown 必須同時保留。不能把未驗證的結果算成成功，也不能把缺少證據一律算成已確認失敗。

**暫定結論：** 真實事件進一步支持完成差模型 v0.2 的必要性：完成狀態不能從 PR 狀態、局部測試、release 或 AI 自評直接推出；唯一結果仍是有界 T↔A。這些案例目前支持的是分析框架可用於辨識不同範圍的完成差，尚不足以估計模型整體完成率、PEP 效果或不同 AI 工具的優劣。


### GOOSE 的 reviewer 發現與決策交接補充
- PR #13673 的 Codex review 有兩項不同性質的 findings：P2 指出 Gemini 4 Neon catalog 缺失，使 Max 仍落到 high；PR #13684 隨後新增 Neon catalog entries 並補上 Databricks model-name mapping tests，Codex 對 #13684 的 review summary 顯示 completed、no unresolved findings。這是可追蹤的缺失發現→後續修補鏈。
- 同一 #13673 review 另提出 P1：PR 自述尚無 Ready issue，依 repo AGENTS.md 應先將 #13672 triage 到 Ready 或取得明確 maintainer direction。PR 後來獲 maintainer approval 並合併，Issue #13672 亦關閉；但本輪可見 comments／review 資料中未找到對該 P1 的明確處置或政策例外記錄。因此只能標 governance disposition unknown，不能逕稱違規，也不能假定已解決。
- 這顯示 reviewer 能發現技術缺口，也可能發現流程授權／決策交接缺口；兩者需分別回到各自 T 與證據判定。技術 P2 後續修補不會自動解決流程 P1。


## 18. GHACT 12-event T↔A 狀態快照（截至 2026-12-11）

下表是事件級質性判定，不是成功率統計。每列只對準該事件可重建的 T；同一專案內的 Issue／PR 若屬同一因果鏈，不能當作獨立樣本重複計數。

| Event | 有界目標 T | 目前 A／證據狀態 | T↔A 暫定判定 |
|---|---|---|---|
| MERIT-001 #1004 | partial provider usage 仍應正確 settle | failing test commit 存在；current main 未見修復 | gap_confirmed（source/test 層級） |
| MERIT-002 #1005 | 非 manager／reviewer 不可讀取或上傳 application PDF，且需 regression tests | current source 仍有 work_on_grants gate；目標測試未交付 | gap_confirmed（test-coverage 目標；非現行資料外洩） |
| MERIT-003 #219 | recurring scout 維護及 durable cursor | 298 state transitions 有序；run／產物／人類監督鏈不完整 | unknown |
| MERIT-004 PR #64 | 指定文件維護 | 兩文件已合併；另有 follow-up 文件索引缺口 | aligned（僅 PR 範圍） |
| MERIT-005 PR #65 | 指定權限測試維護 | 局部測試／mutation 證據；persisted integration suite 未執行 | partial／unknown（依未執行的必要驗收範圍） |
| GOOSE-001 PR #13673 | Gemini 3+ thinking-level formatter | formatter/unit tests 及 CI 成功；Live Provider Tests skipped；Codex P2 後由 #13684 補 catalog | aligned（局部）；process P1 disposition unknown |
| GOOSE-002 PR #13684 | Gemini 4 Neon catalog 與 Databricks name mapping | catalog/mapping tests、CI、Live Provider Tests 成功 | aligned（局部；不涵蓋 #13736 placeholder path） |
| GOOSE-003 PR #12105 | GCP ADC source continuity | CI、Live Provider Tests、MCP conformance 成功；仍缺 post-release regression | aligned（PR 範圍） |
| GOOSE-004 Issue #14143 | ACP steering interoperability proposal | Issue open，AI provenance 未披露，尚無實作成果 | unknown |
| GOOSE-005 Issue #13736 | Databricks v2 Gemini 4 Neon Max→xhigh | current main 仍保留 model-service placeholder；無 implementation PR | gap_confirmed（repository-source）；runtime unknown |
| QWEN-001 #11929→#16669 | 原始 T：Windows streaming flicker 消失；PR T：troubleshooting 文件交付 | docs-only PR merged/released；原 Issue open、無 runtime fix、無 reporter retest | PR T aligned；原始 T unknown/unverified |
| QALGO-001 #536 | 指定 map controls 在兩主題／四寬度達可辨識 contrast 並保留狀態 | diff、對比數值、negative control、AI observer、CI、merge | aligned（限定 Issue 範圍） |

### 快照解讀
- 這 12 列不能加總成 12 個互相獨立的 AI 任務：GOOSE-001/002/005 是連續整合鏈；QWEN-001 包含 Issue 與 PR 的不同 T。
- aligned 只表示指定 T 的證據支持達標，不表示產品整體品質、使用者滿意度或長期穩定性達標。
- gap_confirmed 可能是 runtime 行為缺口，也可能是明確要求的測試交付缺口；必須說清楚是哪一個 T，不能混成同一缺陷。
- unknown 不是 pass，也不是 fail；表示目前 A／執行軌跡不足以判定。
- 本樣本是公開 GitHub 軟體工程事件，且 AI provenance 有披露偏差；不能外推至全部 AI 使用、非軟體領域、未披露工作或私有專案。


## 19. GHACT 樣本單位與納入規則修正

本輪暴露一個重要抽樣問題：GitHub 的 Issue、PR、Commit、review、release 是不同記錄物件，但不一定是不同任務；反過來，同一個 PR 也可能在過程中改變目標，形成不同的 T。

因此後續 GHACT 不以「GitHub 物件數」當作獨立樣本數，改用以下規則：

1. **結果判定單位：有界 T episode。** 每個 episode 必須有明確目標 T、範圍、環境及時間；若同一 issue/PR 內目標被實質改變，需保留不同 T 版本，不以最後版本覆蓋原始目標。
2. **證據事件單位：trace event。** Issue、PR、commit、review、CI、release、使用者回報是同一 episode 的證據事件；它們不能各自算成一個成功任務。
3. **關聯鏈：episode_id。** 不同但有因果關係的 T（例如 GOOSE 通用 formatter、catalog、Databricks model-service integration）要分開判定 T↔A，但標記同一上游鏈，避免假裝相互獨立。
4. **必須納入非成功狀態。** Open、未合併、失敗、撤回、部分交付、回歸、未驗證與被重新界定的任務都應保留；不能只抽 merged PR。
5. **來源分類與成果判定分離。** AI disclosure、co-author、bot review、人類批准只能用於描述參與來源／角色；不能直接決定 T↔A 結果，也不能將未披露算成人類主導。
6. **缺失證據獨立記錄。** 沒有 raw trace、實際 artifact、獨立 A、使用者回報或目標環境測試時，按其缺失欄位保留 unknown；不得將不可觀察直接當 fail，也不得把 merge 當 pass。
7. **不計成功率，直到抽樣框可知。** 目前 4 repositories／12 event rows 是目的性探索登錄，專案、任務及 AI provenance 都有選擇偏差；沒有完整納入框、episode 去重與可判定分母前，不報 AI success rate 或工具排名。

### 目前樣本的 episode 關係
- QWEN-001：Issue #11929 的原始使用者症狀 T 與 PR #16669 的文件交付 T 必須分別判定，但保留同一追蹤鏈。
- GOOSE-001／002／005：同一 Gemini 4／Databricks 能力鏈中的三個不同 T；局部 formatter、catalog、provider integration 分別判定，並保留上游關聯。
- MERIT-003：Issue #219 是持續 scout 系統紀錄；298 state transitions 不是 298 個獨立任務。
- 其他事件依根目標與後續 PR／CI 關係建立 episode link，不以每一個 GitHub 編號直接計算樣本。

這項規則不是新增完成差類型，而是避免 T↔A 比較的單位錯誤。


## 20. 2026-12-11 GHACT 即時重核：QWEN、GOOSE、MERIT

本節為 GitHub 原始資料的即時重讀，不把舊登錄當成最新狀態，也不把不同 trace event 算成獨立任務。

### 20.1 QWEN #11929：WT 1.24 結果仍不可判定
- Issue #11929 仍 Open。回報者 2026-09-15 留言稱已升級至 Windows Terminal 1.24.11911.0，但測試結果欄仍原樣保留「〔閃屏消失 / 閃屏依舊——按實際結果二選一〕」；這不是有效測試結果，不能編碼成 pass 或 fail。
- 同一留言稱 conhost 也出現閃屏，是回報者自述的對照結果，沒有本輪獨立重現。可作機制線索，不能當作已驗證根因。
- #16669 的後續留言明確表示 flicker 本身沒有在真實 Windows Terminal 驗證；該 PR 最終是文件交付。原始症狀 T↔A 維持 unknown/unverified。

### 20.2 GOOSE #13736：source-level 缺口仍存在
- Issue 仍 Open，已指派 michaelneale；唯一留言由 Luxe7 表示待 Ready 後可接手，計畫加入 Neon Max local gateway request test 並保留明確 user thinking_config override，且明示未在 Databricks workspace 驗證。
- Current-main databricks_v2.rs blob SHA：8dcb05b7a0fc3ccc2620f3567122329a4faae494。stream_mlflow_chat_completions 仍把 model-service 的 format_config.model_name 改成 "model-service" 再建立 request payload。這支持 repository-source 層級的 gap_confirmed；live workspace runtime 仍 unknown。
- 本輪未找到 implementation PR。不能將有人表示願意接手當成已授權／已開始／已完成實作。

### 20.3 MERIT #1004／#1005：新任務尚無實作證據
- #1004 建立於 2026-12-09，#1005 建立於 2026-12-10；截至本輪讀取兩者均 Open、0 comments、agent:ready。
- #1004 current-main provider-request.server.ts blob SHA 69f92fae99c6bfa163521a1630a035163272ad40；recordReplyMetadata 仍直接將 metadata 傳給 attempt.record，未處理 total input 缺失時 cached input 的正規化。其 T 是 partial provider usage receipt 能正確 settle；current-source 證據支持 gap_confirmed。
- #1005 current-main application-pdf.ts blob SHA 1197d961538c19ae10180bb084ae25d1b2043118；兩個 access query 仍以 work_on_grants 為 authority。Issue 所附 surviving mutation 顯示既有測試沒有覆蓋指定 non-manager case。其 T 是補齊 regression test，不是修復已證實的現存權限漏洞；判定限於 test-coverage gap。
- 本輪 targeted issue/PR search 及最新 PR inventory 未找到這兩個 issue 的 implementation PR。

### 20.4 MERIT #219：狀態紀錄比單純 cursor 更豐富，但仍非完整 run trace
- 全部 298 則留言已重新讀取；seq 1–298 連續。116 start、181 advance、1 rollback 是狀態轉移類型計數，不是 run 數。
- state v2 snapshots 部分包含 startedAt、claim、lastRunAt、lastCommitSha、lastPrNumber；advance 留言亦包含具體掃描結果及 skipped/minor 理由。因此它確實保存部分執行狀態和成果摘要，不能簡化成「只有 298 條游標留言」。116 個 start transitions 中有 75 個帶互不重複的 claim ID；另有 41 個（seq 1–167 的舊式／多 area start 格式）沒有 per-target claim／startedAt。75 個 claim ID 是可追溯中繼資料，不等於已證明 75 個獨立 run。
- 但狀態快照重複攜帶不同 area 的歷史資料，欄位不代表每則留言對應一個新 run。沒有 scheduler／agent raw trace、完整 tool calls、可靠 run-to-artifact mapping 及人類監督鏈，不能從留言、claim、commit 或 PR 欄位推算獨立 run 數或成功率。
- seq 125 記錄 Haiku dispatcher runs rollback for Opus re-audit；這是回退／重審決策的可見證據，不是 Opus 已完成獨立重審的證據。

### 20.5 T↔A 判定更新
| Episode | 有界 T | 本輪 A／證據 | 判定 |
|---|---|---|---|
| QWEN-001 原始 Issue | Windows Terminal 流式輸出不閃屏 | WT 1.24 結果仍是未填模板；PR 未在真實 WT 驗證 | unknown |
| QWEN-001 文件 PR | 交付 troubleshooting 文件 | 文件已合併、釋出；final-head review evidence 仍有限 | PR-local aligned（限定文件 T） |
| GOOSE-005 | Databricks v2 Gemini 4 Neon Max 應送 xhigh | current main placeholder path 仍在，無 implementation PR | gap_confirmed（source-level）；runtime unknown |
| MERIT-001 | partial provider receipt 正確 settle | current main 仍直接 record metadata；無 implementation PR | gap_confirmed（source-level） |
| MERIT-002 | 交付 non-manager PDF read/upload regression tests | current main access authority 未改；測試缺口仍存在 | gap_confirmed（test-coverage T）；不是已證實 access leak |
| MERIT-003 | recurring scout 維護及 durable cursor | 298 state transitions 與部分 structured state/result summaries；run/artifact/human chain 不完整 | unknown |

本節不新增完成差類別，也不計算成功率。所有案例仍回到有界 T↔A；source-level、test-coverage、PR-local 與 runtime 必須清楚標記層級。


### 20.6 人類主導對照候選的初步 provenance 搜尋
- 對目前四個 GHACT repositories（dmprav/merit、aaif-goose/goose、QwenLM/qwen-code、alinademi/quantum-algos）的 PR 搜尋，嘗試明確聲明片語："without AI"、"no AI assistance"、"AI was not used"、"written by hand"。
- 搜尋結果未提供可核驗的「該任務明確未使用 AI」作者流程聲明；部分命中只是描述中含有相同字詞，不能視為 provenance 證據。
- 這是有限關鍵詞搜尋，不是完整全文稽核，也不能證明四個 repositories 沒有人類主導工作。當前沒有合格 H control candidate；未披露或未命中關鍵詞仍維持 U，不得轉成 H。
- 下一步應尋找有明確作者流程聲明、可追溯 commit／review／測試鏈的同期人類主導 episode；在找到前，不做 AI-vs-human 成功率比較。
