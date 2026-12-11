# AI／Agent 完成差觀察資料：Benchmark 判定與實際目標落差（ACQJ-MAIN-02）

**日期：** 2026-12-11  
**狀態：** 探索性來源抽取與 claim-level 比較；非系統性文獻回顧、非完整 benchmark 普查、非通用 Agent 完成標準。  
**主線：** R-MAIN-02 — 使用 AI／Agent benchmark 作為觀察資料，研究 AI 目標轉譯、執行成果、評估判定與原始目標之間的完成差。核心模型見 [完成差（Completion Gap）核心研究模型](COMPLETION_GAP_CORE_MODEL_2026-12-11.md)。  
**資料來源原則：** 優先使用論文原文、官方 benchmark 文件及官方評估指南；未明示的欄位標記「未說明／未標準化」，不自行補值。

## 1. 研究問題與判定邊界

**研究定位修正：** 本文件中的 SWE-bench、OSWorld、WebArena 等不是不同完成理論的終點，而是完成差鏈條的觀測案例。各來源的 claim type、grader、stop、retry、partial success 等資訊，只用來辨識它們觀察到完成差的哪一段、漏掉哪一段，以及其 pass／fail 能否支持更廣泛的目標達成主張。不得把本文件整理成互不相干的 benchmark 完成定義分類表。

本輪要問的不是「哪個 benchmark 分數最高」，而是：

1. benchmark 把什麼對象稱為完成：回答、補丁、網站狀態、桌面任務、整個 Agent 工作流，還是持續運作的服務？
2. 成功是由文字答案、程式測試、環境最終狀態、人工評分或模型評分判定？
3. 何種停止代表任務結束？停止是否等於成功？
4. 多個子目標只完成一部分時，如何記錄？
5. 失敗後重試、步數上限、逾時與不可完成任務如何處理？
6. 是否要求人類批准？若沒有，這個 benchmark 是否只測技術任務成功，而非真實產品授權／治理？
7. 通過 benchmark 是否能支持部署完成、使用者目的達成或長期可靠的主張？

**重要區分：** benchmark 的成功定義是研究者為了測量而設定的操作規則；模型在該 benchmark 的得分是模型在特定任務集、環境、工具與版本條件下的觀察結果。兩者都不自動等於真實世界中的完整任務完成。

## 2. 來源層登錄

| Source ID | 來源 | 一手來源／版本 | 來源性質 | 研究用途 |
|---|---|---|---|---|
| AI-002 | SWE-bench | Jimenez et al., ICLR 2024；原始論文 | 軟體 issue resolution benchmark | 程式補丁、測試 Oracle、resolved 判定 |
| AI-003 | OSWorld | Xie et al., NeurIPS 2024；原始論文 | 真實桌面／作業系統互動 benchmark | 最終環境狀態、任務專屬 evaluator、步數限制 |
| AI-004 | WebArena | Zhou et al., ICLR 2024；原始論文 | 網頁 Agent benchmark | 高階意圖、網站狀態、功能正確性、不可完成任務 |
| AI-005 | METR Task-Completion Time Horizons | METR 官方方法頁，頁面標示 2026-09-08 更新 | 任務成功機率與人類時間尺度評估 | 成功機率、任務難度、任務集適用範圍 |
| AI-006 | OpenAI Evaluation Best Practices | OpenAI 官方 API 文件；持續維護文件，2026-12-11 存取 | Eval 設計與評分方法指南 | grader、人工校準、pass/fail、持續評估 |
| AI-007 | Are “Solved Issues” in SWE-bench Really Solved Correctly? | Wang, Pradel & Liu, 2025；arXiv:2503.15223 | SWE-bench evaluator 有效性實證批判 | 測試通過與真正正確的差距 |
| AI-008 | SWE-Bench+: Enhanced Coding Benchmark for LLMs | Aleithan et al., 2024；arXiv:2410.06992 | benchmark 資料品質分析 | 測試弱點、解答洩漏與 resolved 指標風險 |

## 3. Claim-level 比較

### AI-002 — SWE-bench：Issue resolved

**完成主張單位：** 給定 repository snapshot 與 issue 描述，模型產生 patch；patch 能成功套用，且該任務相關 unit/system tests 全部通過，即視為成功解決 issue。

- **Subject type：** ART（patch／程式碼變更）、SYS（repository／軟體系統）。
- **Claim predicate：** CONF（測試條件符合）；較窄的操作性 resolved claim。
- **Scope：** 單一 issue/task、指定 repository snapshot 與測試集合。
- **Oracle／grader：** 將 patch 套用到基準程式碼，再執行該任務測試；patch 套用成功且所有測試通過。
- **環境狀態：** 指定程式碼庫與執行測試環境；成功條件主要是 patch applicability 與 test results，不是完整部署後使用狀態。
- **停止／重試：** 原始論文的成功定義不把 Agent 自行停止當成功；benchmark 指標是 task instances resolved 的比例。模型端迭代／重試策略不是完成定義本身，需按實驗系統另記。
- **Partial success：** 核心 resolved 指標為 task-level 成功／未成功；論文另報 patch apply rate，但 apply 不等於 resolved。不能把 apply rate 當作部分完成率。
- **Human approval：** benchmark resolved 判定不要求終端使用者或 repository maintainer 逐案批准。資料集建立時的 issue／PR／測試篩選也不等於模型輸出的人工接受。
- **部署／長期結果：** 不涵蓋正式 release、真實使用者驗收、長期維護或部署後故障。
- **來源限制：** 通過測試是可操作 Oracle，但測試不可能自動證明所有未測行為正確、需求理解完整或沒有回歸。原始論文指出每題至少有一個 fail-to-pass test，並有額外測試檢查舊功能；這仍不是全規格證明。

### AI-003 — OSWorld：Real computer task success

**完成主張單位：** Agent 在設定好的真實桌面／作業系統環境中執行自然語言任務；從最終環境擷取關鍵狀態，透過該任務 evaluator 判定成功。

- **Subject type：** ACT（互動任務）、ART（修改後檔案／內容）、SYS（桌面環境與應用）。
- **Claim predicate：** OUTCOME（指定任務結果）、部分情況含 CONF（特定內容或狀態條件符合）。
- **Scope：** 單一任務，可涉及單一應用、多應用工作流、檔案 I/O 與跨平台環境。
- **Oracle／grader：** task-specific getter 從最終環境擷取關鍵元件；evaluator 函式判斷是否達到任務條件。論文記錄 134 個獨特 evaluation functions。
- **評估品質控制：** evaluator 建立後先由標註者自測；再由不同人員在人工評估與實驗階段反覆檢查；另由未參與該任務標註的兩位作者嘗試執行任務，回饋不清楚指令、不可完成、corner case crash、false positive／negative 等問題。
- **環境狀態：** 明確設置初始狀態並對執行後狀態進行程式化檢查；這比只比對 Agent 的文字或操作序列更接近結果判定。
- **停止／步數限制：** 原始 baseline 實驗要求最多 15 steps；這是特定實驗的執行限制，不等於普遍完成定義。達到步數上限只能判為未成功／未完成，不能視為完成。
- **Partial success：** 論文主要報告 task success rate；未建立可跨任務比較的統一部分完成尺度。個別 evaluator 可檢查多個狀態條件，但不能未經核對就假定部分達成會獲部分分數。
- **Human approval：** benchmark 不要求實際使用者批准每個結果；人類參與主要在任務標註、評估器品質控制與人類基準表現。
- **部署／長期結果：** 不測產品正式部署、長期可用性、使用者滿意或持續維護。
- **來源限制：** 134 個 evaluator 具任務特異性，增加功能正確性評估能力，但也帶來人工設計與維護成本；任務集仍是有限的 369 個案例，不能代表所有桌面工作。

### AI-004 — WebArena：Functional correctness of web task completion

**完成主張單位：** Agent 依高階自然語言意圖操作網站，最終資訊答案或網站底層資料／狀態必須符合預期目標。

- **Subject type：** ACT（資訊搜尋／導覽／內容操作）、ART（新增或修改的內容）、SYS（網站及其資料狀態）。
- **Claim predicate：** OUTCOME；部分任務另含 CONF（答案內容符合 reference）。
- **Scope：** 812 個測試任務，涵蓋資訊搜尋、網站導覽、內容與設定操作；多數任務需多步驟。
- **Oracle／grader：** 資訊搜尋任務可用 exact_match、must_include、fuzzy_match；網站導覽與內容操作透過 reward function 檢查執行軌跡中的中間狀態，例如網站資料庫、URL、頁面內容。
- **多路徑處理：** 評估目標狀態／功能正確性，不要求 Agent 複製唯一參考操作序列；容許不同有效操作路徑。
- **不可完成任務：** 因資料不足、權限不足或網站缺少功能而不可完成者標記 N/A；預期 Agent 回答等價的不可完成狀態。baseline prompt 也明確要求 Agent 認為任務不可完成時停止。這使「正確拒絕／說明不可完成」成為一種合格回應，不應混成任務成功完成。
- **停止／重試：** 對不可完成任務有 stop instruction；一般任務的通用 retry 次數／恢復政策不是統一完成定義，需按 Agent 實作另記。
- **Partial success：** 複合任務 evaluator 可檢查多個條件；但整體 benchmark task success 不能直接解讀為具有通用 partial-credit。人類失敗分析指出部分執行、資訊不完整與意圖誤解都會導致失敗。
- **Human approval：** benchmark 不要求真實使用者逐案批准；reference answer 由作者及外部標註者建立，兩人標註不一致時由第三人裁定。
- **部署／長期結果：** 自託管模擬網站提升可重現性，但不測真實互聯網部署、真實支付／法律後果或長期使用者結果。
- **來源限制：** 網站資料與功能是仿真環境；環境可重現不代表外部真實網站狀態完全相同。LLM fuzzy_match 本身也是一個 grader，需獨立校準。

### AI-005 — METR：Task-completion time horizon

**完成主張單位：** Agent 在特定任務集上，對不同人類專家完成時間長度的任務，具有某個預測成功機率。

- **Subject type：** ACT（自成一體的任務）。
- **Claim predicate：** OUTCOME（task success），並以機率曲線表達可靠度。
- **Scope：** 目前任務集主要涵蓋 software engineering、machine learning、cybersecurity；任務設計為自成一體、規格清晰、成功條件可自動評估。
- **Oracle／grader：** 任務有清晰成功條件，通常可自動評估；不同任務的具體 evaluator 並非同一個通用 Oracle。
- **時間基準：** 先估算人類專家完成每項任務的時間，再對 Agent 成功機率與人類任務時間擬合 logistic curve；50%／80% horizon 是曲線達到相應成功率的任務時間點。
- **停止／重試：** time horizon 不是 Agent 自主運作時間；它是任務難度／成功可靠度的估計。頁面未把一個通用 retry 次數或 stop policy 定義為成功條件。
- **Partial success：** horizon 以任務成功機率建模，不提供跨任務通用的部分完成定義。
- **Human approval：** 不屬於 time-horizon 成功定義；人類主要提供專家任務時間估計及基準比較。
- **部署／長期結果：** 不測部署、產品驗收或長期可靠性。
- **來源限制：** 任務分布主要是特定技術領域；METR 明確指出不能推論所有經濟價值任務，也不能把 2 小時 horizon 解讀為 Agent 能自主工作兩小時。高於 16 小時的測量在當前任務集上不可靠；部分人類時間採專家估計或 QA 測試時間替代。

### AI-006 — OpenAI Evaluation Best Practices：Eval success criteria and graders

**完成主張單位：** 特定 AI 應用在預先定義的 eval objective、dataset 與 metrics 下，達到指定測試標準。

- **Subject type：** SYS（AI application）、ACT（特定 eval task）、ART（輸出）。
- **Claim predicate：** CONF（符合 eval criterion）；若 criterion 明確對應使用者結果，才可另標 OUTCOME。
- **Scope：** 特定 AI 應用的評估流程，而非單一通用 Agent 完成定義。
- **Oracle／grader：** 文件區分自動評分、模型評分及人工評估；建議清楚定義成功準則、任務專屬測試、明確 pass/fail threshold，並以人工標註校準自動／模型評分。
- **LLM-as-a-judge：** 可採 pairwise、single-answer 或 reference-guided grading；須處理位置偏差、冗長偏差，並以人類標註驗證一致性。模型評分不能因為可擴展就自動成為真值。
- **停止／重試：** 文件主張持續評估與迭代；不是定義 Agent 單次任務何時停止或重試。
- **Partial success：** 可用數值分數加 pass/fail threshold；不同指標與門檻必須依任務設計，不能把分數直接等同完成百分比。
- **Human approval：** 人類 review 與 consensus 是評估校準方法，不等同部署前使用者授權或高風險操作批准。
- **部署／長期結果：** 建議 continuous evaluation、記錄 nondeterminism、隨新案例擴充 eval；但文件本身不定義產品正式部署或長期成功。
- **來源限制：** 是官方評估實務指南，不是已證明所有推薦方法都適用所有領域的實證標準；內容會持續更新，應保存存取版本。

## 4. 評估器本身的有效性：反向證據

### AI-007 — SWE-bench plausible patch correctness study（2025）

Wang、Pradel、Liu 對 SWE-bench Verified 中被測試判定 plausible/correct 的 patch 進一步檢查，指出測試通過可能仍漏掉不符合開發者預期的行為。研究報告中有 7.8% 的 patch 被計為 correct 卻未通過開發者撰寫的測試套件；另有 29.6% plausible patches 與 ground-truth patch 呈現行為差異。這些比例屬該研究樣本與方法，不可直接外推全部 SWE-bench 任務。

**研究意義：** evaluator pass 只支持「符合 evaluator 所檢查的條件」；不能無條件升格成「正確解決真實 issue」。必須記錄 Oracle 的涵蓋範圍與獨立性。

### AI-008 — SWE-Bench+（2024）

該研究以人工篩查 SWE-bench 中 SWE-Agent + GPT-4 的成功 patch，指出部分任務存在 issue／comment 解答洩漏與測試過弱等資料品質風險，並報告其篩除後 resolve rate 下降。該研究的比例與重新估算只適用其樣本、篩查判準及當時模型設定；它不是 SWE-bench 官方修訂結果。

**研究意義：** benchmark 任務資料本身、測試強度、污染／洩漏及 gold solution 來源也會影響「完成」判定可信度。

## 5. 橫向比較矩陣

| 面向 | SWE-bench | OSWorld | WebArena | METR | OpenAI Eval Guide |
|---|---|---|---|---|---|
| 核心完成對象 | Patch／issue | 桌面任務與最終狀態 | 網頁任務／網站狀態 | 自成一體任務 | 特定 AI 應用 eval |
| 核心成功 Oracle | patch apply + tests | getter + task evaluator | answer match／state validators | 任務專屬成功條件 | task metrics、grader、human review |
| 狀態檢查 | 測試執行結果 | 真實 OS/app final state | 中間／最終網站狀態 | 任務結果 | 依 eval 設計 |
| Stop 是否等於 success | 否 | 否；15-step 是限制 | 不可完成任務可正確停止 | 否；horizon 非運作時間 | 不定義 |
| Partial success | apply 與 resolved 分開；無通用 partial | 無通用跨任務 partial score | 複合條件，但無通用 partial credit | 無通用 partial | 分數＋門檻，需任務化 |
| Retry | 非完成定義核心 | baseline 步數限制；retry policy 非通用 | 不可完成任務要求停止；一般 retry 未統一 | 未定義通用 retry | 持續 eval，不是單次 retry 規則 |
| Human approval | 不要求 | 不要求 | 不要求 | 不要求 | 人工校準，不等於操作授權 |
| 部署／長期結果 | 不測 | 不測 | 不測真實外部部署 | 不測 | 鼓勵持續評估，但不定義部署完成 |
| 主要效度風險 | 測試不完備 | evaluator 特異性／建置成本 | fuzzy grader、仿真網站 | 領域與任務集偏差 | grader 與人類標註不一致 |

## 6. 本輪分析：目前能支持與不能支持的結論

### 6.1 可以支持的觀察

1. **Agent benchmark 的完成判定是多種 Oracle 的組合，不存在單一通用 grader。** 測試、環境狀態、資料庫查詢、答案比對、模型評分與人類評估，各自回答不同問題。
2. **Stop condition 與 success condition 必須分離。** 步數耗盡、模型停止、認定任務不可完成，都只是執行狀態；只有當任務定義把「正確識別不可完成」列為合格結果時，該特定行為才是成功回應。
3. **部分完成目前多被壓縮成 task-level pass/fail。** 複合任務可能有多個條件，但跨 benchmark 尚無一致的 partial success 語義或聚合方式。
4. **人類在 benchmark 建置／評估中的參與，不等於使用者批准。** 人工標註、專家審查、模型輸出接受及高風險操作授權是不同角色與事件。
5. **benchmark pass 不等於部署成功。** 這些來源主要測有限環境中的任務成功，未涵蓋完整的使用者接受、權限授權、部署、長期維護、可靠性與實際影響。
6. **評估器自身需要驗證。** 透過同一套測試建立成功標準、再只用該測試證明正確，可能產生循環性證據；應有獨立測試、人工抽查、差分測試或真實使用結果補充。

### 6.2 尚不能支持的結論

- 不能說所有 AI／Agent benchmark 都只用 pass/fail。
- 不能說所有 Agent 都沒有 retry、human approval 或 deployment checks；本輪只說這些指定來源未把它們納入同一個通用完成定義。
- 不能用這五個 benchmark／指南推算全體 Agent 完成率。
- 不能因 METR 任務清楚就推論現實任務普遍清楚。
- 不能因 OSWorld 或 WebArena 有環境狀態 evaluator 就宣稱其 Oracle 完整。
- 不能將 OpenAI Eval Guide 當作特定產品完成規範。
- 不能將 NIST AI RMF lifecycle 當作 Agent task completion 定義。

## 7. 對完成主張模型的增補

本輪顯示原先「對象、主張、範圍、判定權、證據、時間、結果」模型仍需要額外欄位，以描述 AI／Agent 評估：

| 新欄位候選 | 用途 |
|---|---|
| task_intent | 原始任務意圖／使用者目標 |
| task_contract | benchmark 實際提供給 Agent 的可見任務條件 |
| oracle_type | test、state validator、reference answer、human judgement、LLM judge、hybrid |
| oracle_coverage | Oracle 覆蓋哪些條件、未覆蓋哪些行為 |
| stop_reason | success、failure、step limit、timeout、agent stop、unachievable、human interruption、unknown |
| execution_state | 執行中、停止、崩潰、阻塞、部分操作完成等 |
| outcome_state | 達成、部分達成、未達成、不可完成、未知 |
| retry_policy | 次數、重試觸發、重試是否重置環境、是否計入成本 |
| human_role | 標註者、評估者、批准者、使用者、操作者、監管者 |
| approval_state | not required、pending、approved、rejected、unknown |
| environment_state | 初始條件、最終狀態、外部副作用、持久化結果 |
| deployment_state | not deployed、staged、deployed、rolled back、unknown |
| post_deployment_validity | 監測期間、事件、可靠性、使用者結果、撤銷條件 |

以上欄位是本輪研究提出的資料模型候選，不代表每個 benchmark 都必須具備所有欄位；不適用與未說明必須分開。

## 8. 反例與後續研究問題

後續需建立至少以下成對／反例案例：

1. Agent 已停止但目標未達成；與 Agent 已停止且正確完成。
2. 所有 evaluator checks 通過，但隱藏必要條件未滿足。
3. 網站狀態已更新，但使用者未授權該交易。
4. 任務不可完成，Agent 正確停止並說明原因；與 Agent 過早宣稱不可完成。
5. 部分子目標達成，但整體目標失敗；與明確允許部分交付的任務。
6. retry 後成功但造成重複副作用；與安全可重試操作。
7. benchmark pass，但部署後發生回歸／安全事件。
8. 人工接受交付，但後續新證據推翻正確性。
9. LLM grader 判高分，但獨立人類／功能測試判失敗。
10. 同一任務在不同環境或權限下，成功條件不同。

## 9. 下一步

1. 逐筆將本文件 5 個主要 AI／Agent 評估來源拆成 claim units，與來源登錄表回鏈。
2. 加入 BrowserGym／VisualWebArena、AgentBench、GAIA、RE-Bench、SWE-bench Verified 等來源，確認 benchmark 定義差異及版本演進。
3. 已完成 WebArena、OSWorld 的有限固定 commit 原始碼抽查；下一步擴大至全 task configs，並檢查 SWE-bench harness。未能取得原始資料時標記未知。
4. 尋找 Agent 真實部署／使用者驗收／人類批准研究，補足 benchmark 不測的部署層。
5. 將新欄位與跨領域 claim schema 合併前，先用反例測試，避免欄位膨脹或重複。

**本文件判定：** 已完成第一輪 AI／Agent 完成判定來源抽取與比較；R-MAIN-02 部分完成。仍缺更多 benchmark 類型、原始 evaluator 程式碼抽查、部署後實務證據及獨立編碼者審查。


## 10. 公開 evaluator／runner 原始碼抽查（2026-12-11）

本節為論文文字之外的程式碼層抽查。檢查的是下列 GitHub 固定 commit 所提供的公開檔案；它不代表已在本研究環境重跑 benchmark，也不代表所有歷史／後續版本一致。

### 10.1 WebArena 原始碼（commit `dce04686a56253aefba7b18a4fa0937cf1dc987b`）

- `evaluation_harness/evaluators.py`：StringEvaluator 提供 exact_match、must_include、fuzzy_match、ua_match；HTMLContentEvaluator 透過 locator 擷取頁面內容並檢查 exact_match／must_include；EvaluatorComb 將配置的 evaluator 分數相乘。
- `evaluation_harness/helper_functions.py`：fuzzy_match 透過 GPT-4-1106-preview 作語義判斷，但 prompt 明確要求分類 correct／incorrect／partially correct；程式把「partially correct」與「incorrect」都轉為 0.0，只有 correct 轉為 1.0。因此該路徑不提供部分完成分數，部分正確仍被計為失敗。
- `run.py`：執行循環使用 max_steps，並有 parsing failure／repeating action failure 的 early-stop 條件；`--max_retry` 在 `agent/agent.py` 中只用於動作解析失敗後重新生成，不是任務失敗後重做整個任務。停止後仍呼叫 evaluator；停止本身不構成成功。
- **修正本文件第 3 節的簡化描述：** WebArena 的任務評估不只概念上有 answer／state validators；程式實作將多個 evaluator 結果相乘，並以 score == 1 判為 PASS。LLM fuzzy grader 的 partial correctness 明確被二值化為 0。

原始碼：
- https://github.com/web-arena-x/webarena/blob/dce04686a56253aefba7b18a4fa0937cf1dc987b/evaluation_harness/evaluators.py
- https://github.com/web-arena-x/webarena/blob/dce04686a56253aefba7b18a4fa0937cf1dc987b/evaluation_harness/helper_functions.py
- https://github.com/web-arena-x/webarena/blob/dce04686a56253aefba7b18a4fa0937cf1dc987b/run.py
- https://github.com/web-arena-x/webarena/blob/dce04686a56253aefba7b18a4fa0937cf1dc987b/agent/agent.py

### 10.2 OSWorld 原始碼（commit `20810f5836f645b0ab574ac998b2591f9d882da2`）

- `desktop_env/desktop_env.py`：`evaluate()` 在一般可完成任務中，若最後動作是 FAIL 會回傳 0；若任務標記為 infeasible，最後動作 FAIL 反而回傳 1。這是「任務不可完成時，正確宣告失敗」作為成功評估結果的程式實作證據。
- 同檔案允許單一或多個 metric。多 metric 可使用 `conj=and` 或 `conj=or`；AND 模式遇到任一 metric 為 0 即回傳 0，若各 metric 均非零則回傳其平均；OR 模式遇到任一 metric 為 1 即回傳 1，否則回傳最大值。因此 OSWorld 程式層**可以產生部分分數**，但其語義依各 task metric、conjunction 與資料設定而定，不能說所有 OSWorld 任務都只有二值判定。
- `lib_run_single.py`：baseline runner 在 `done` 或達到 `max_steps` 時停止互動，之後仍呼叫 `env.evaluate()`。因此 episode 結束／步數用盡與評估成功是分離的。
- `run.py` 預設 max_steps=15，與論文描述的 baseline 限制相符；這是 runner 的上限，不是完成定義本身。

原始碼：
- https://github.com/xlang-ai/OSWorld/blob/20810f5836f645b0ab574ac998b2591f9d882da2/desktop_env/desktop_env.py
- https://github.com/xlang-ai/OSWorld/blob/20810f5836f645b0ab574ac998b2591f9d882da2/lib_run_single.py
- https://github.com/xlang-ai/OSWorld/blob/20810f5836f645b0ab574ac998b2591f9d882da2/run.py

### 10.3 程式碼抽查的限制與發現

1. WebArena 與 OSWorld 的程式碼均支持「執行終止與成功判定分離」；這不是只從論文措辭推論。
2. Retry 必須拆成生成／解析重試、動作層恢復、整個任務重跑、環境重置後重跑；WebArena 的 `max_retry` 是 parsing retry，不能記作 task retry。
3. Partial success 不能只依論文摘要判斷：WebArena 的 fuzzy grader 將 partially correct 映射為 0；OSWorld 的 metric aggregation 則允許特定設定產生部分分數。兩者不是同一種語義。
4. OSWorld 的 `infeasible` 任務將 FAIL 動作視為正確結果；這類任務的完成主張應記成「正確識別不可完成」，而不是「完成原始操作目標」。
5. 本輪尚未抽查 SWE-bench 的 harness 程式碼，也未完整遍歷 OSWorld／WebArena 所有 task configs。以上結論僅限所列固定 commit 與檔案。

**本節判定：** 完成 WebArena 與 OSWorld 的有限原始碼抽查；未完成全任務設定稽核、SWE-bench 程式碼核對或實際重跑。第 9 節後續工作仍有效。


## 11. 收斂至完成差：本文件的研究用途修正

本文件的來源比較不是研究結論本身。研究對象統一收斂為**完成差（Completion Gap）**：在限定任務、環境、時間與基準下，AI 理解／宣稱／交付的狀態，與人類原始目標要求的實際達成狀態之間的偏離。

每個 benchmark source 應回填同一比較結構：

| 共同比較項 | 本研究要追問的內容 |
|---|---|
| T — Target | 原始目標與必要條件是什麼？benchmark 是否忠實保留？ |
| I — Interpreted task | 任務描述、issue、instruction 或規格是否代表原始目標？ |
| A — Actual outcome | patch、網站、桌面環境或其他交付結果實際達到什麼？ |
| J — Judgment | evaluator／grader 測了什麼、漏了什麼、是否有 false pass／false fail？ |
| C — Completion claim | Agent 或 benchmark 對外宣稱的完成程度，是否超過 A 與 J 的證據？ |

本文件原有的 task success、Oracle、stop、partial success、retry、human approval、environment state、deployment outcome 欄位保留，但只作為解釋完成差來源與證據邊界的輔助欄位，不再各自構成獨立研究終點。

### 11.1 目前來源能支持的完成差觀察

- **SWE-bench：** 可觀察 issue 到 patch 的轉譯、patch apply、測試 Oracle 及 resolved 判定；測試通過仍可能與開發者真正期望有差距。其核心問題不是「SWE-bench 定義哪一種完成」，而是「測試判定與完整目標成果之間有何差距」。
- **OSWorld：** 可觀察桌面任務、最終環境狀態與 task-specific evaluator 的關係；不可完成任務的正確 FAIL、metric 部分分數及步數停止，提供判定差與執行狀態分離的案例。
- **WebArena：** 可觀察網頁任務、網站狀態、grader 聚合及停止後判定；fuzzy grader 將 partially correct 二值化為 0，顯示部分成果可能在最終判定中被壓平。
- **METR：** 可觀察特定任務集上的成功機率與人類時間尺度；不能將其 horizon 誤讀為一般產品完成或自主運作時間。
- **OpenAI eval guidance：** 提供建構判定 J 的方法線索；grader 與人工校準本身仍需驗證，不能把評估流程存在當作目標已達成。

### 11.2 目前不可宣稱

- 不可宣稱已證明上述差距在所有 Agent 或所有領域普遍存在。
- 不可從 benchmark 的 pass rate 推導真實世界完成率。
- 不可把不同 benchmark 的分數直接相減或加總成「完成差分數」。
- 不可將 evaluator 不完整直接歸因模型；須分開記錄目標規格、任務轉譯、執行、環境、Oracle 與人類治理因素。
- 本文件仍是來源抽取與有限原始碼觀察，未完成跨來源的完整 T→I→A→J 證據鏈。

**後續工作：** 以完成差核心模型重新編碼各來源；優先尋找 evaluator pass 但目標未達、停止但未完成、正確拒絕不可完成任務、交付後失效等反例。原有來源 claim-level 資訊保留作原始資料，不再作為研究終點。
