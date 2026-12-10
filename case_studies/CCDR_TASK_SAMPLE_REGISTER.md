# CCDR-01 任務級抽樣登錄表（ComplexBench pilot sample）

**日期：** 2026-12-10  
**狀態：** 任務結構抽樣與資料品質試編碼；未評估模型輸出  
**來源：** thu-coai/ComplexBench，data/data_final.json  
**來源 blob SHA：** fc1ffa9a4affcfa67603a003c75ba77e2ac6a404

## 1. 抽樣規則

- 抽樣框：ComplexBench 官方英文資料集，共 1,150 個任務。
- 分層欄位：category，共 8 類。
- 每類取 main_id 最小且未出現在本輪已發現自我依賴異常清單中的任務。
- 已排除資料品質疑點任務 ID：182、412、686。這是為建立第一輪結構樣本而暫時排除，不是宣告任務內容或整個 benchmark 無效。
- 每類抽 1 題，共 8 題。此為方法 pilot，不具代表性，不用來估計模型表現或各類任務比例。

## 2. 任務級樣本

| Task ID | Category | Task type | Scoring questions | Dependency edges | Questions with dependencies | rule=null |
|---:|---|---|---:|---:|---:|---:|
| 0 | And | Practical Writing | 6 | 0 | 0 | 6 |
| 16 | Chain_1 | Advanced Chinese Understanding | 4 | 2 | 2 | 4 |
| 5 | Chain_2 | Professional Writing | 7 | 1 | 1 | 7 |
| 688 | Selection_1 | Open-ended Questions | 2 | 1 | 1 | 1 |
| 679 | Selection_2 | Professional Writing | 3 | 3 | 2 | 2 |
| 680 | Selection_3 | Professional Writing | 5 | 7 | 4 | 5 |
| 615 | Selection_and_Chain_2 | Logical Reasoning | 3 | 3 | 2 | 2 |
| 609 | Selection_and_Chain_3 | Professional Writing | 8 | 12 | 6 | 8 |

說明：
- Scoring questions 是 benchmark 評分單位，不預設每一項都是獨立原子要求。
- Dependency edges 是資料集 dep 欄位的有向引用數；不是軟體架構依賴。
- rule=null 代表資料列沒有直接提供規則型驗證條件，不等於不可評估。
- 上表只描述結構，不含模型成功率、難度排名或品質評分。

## 3. 初步結構解讀

- **And（ID 0）**：6 個評分問題沒有 dep 邊。這可作為「多項並列檢查」的候選類型，但仍須檢查各評分問題是否語義獨立。
- **Chain_1（ID 16）**：詩句翻譯後再用現代中文解釋；部分評分問題依賴先前翻譯任務。它含跨語言與先後順序。
- **Chain_2（ID 5）**：寫作任務同時包含角色、主題、風格、事實與宣傳插入等條件；資料中只有一條 dep 邊，說明 category 名稱／巢狀層級不能直接當成實際 dep 邊數。
- **Selection_1（ID 688）**：條件式回應／選擇路徑，至少一項後續評分依賴前面的判斷。
- **Selection_2（ID 679）**：依原政策內容判斷語言與答案是否存在，再決定是否回答「不知道」；資料含多項依賴。
- **Selection_3（ID 680）**：條件判斷、依據原文回答及一致性檢查；依賴較密集。
- **Selection_and_Chain_2（ID 615）**：先判斷陳述真偽，再按分支輸出關鍵字與理由。
- **Selection_and_Chain_3（ID 609）**：包含語言判斷、不同問題的分支回答與後續鏈式要求；本題評分問題數與依賴邊均較高，但單題不能據此判定難度較高。

## 4. 試編碼欄位（後續每題必填）

| 欄位 | 說明 |
|---|---|
| source_snapshot | 資料集版本、blob SHA、取得日期 |
| task_id / category | 任務唯一識別與原分類 |
| task_type | 任務領域／類型 |
| prompt_scope | 原始指令要求的產物與目標 |
| requirement_units | 經人工整理的要求單位；保留原文及拆分理由 |
| requirement_provenance | 明示、可推知、待澄清、未知 |
| atomic_difficulty | 單項要求難度，需先於模型結果評定 |
| dependency_graph | scoring question / requirement 的依賴節點與邊 |
| composition_topology | And、Chain、Selection、Nested、Mixed |
| oracle_type | deterministic rule、LLM judge、human expert、user task、unknown |
| oracle_quality | oracle 完備度、歧義、已知漏洞 |
| model_and_system | 模型版本、Agent 架構、提示、工具、上下文、預算 |
| output_artifact | 實際產物與可重現位置 |
| per_requirement_result | 每項要求的識別／理解／實作／驗證命中 |
| relation_result | 依賴、順序、分支、狀態與整合命中 |
| marginal_hit_rate | 邊際要求命中率 |
| strict_joint_success | 全部必要要求與依賴同時通過 |
| completion_claim | AI 是否宣告完成及其宣告對象 |
| independent_acceptance | 獨立驗收結果與證據 |
| unknown_and_exclusions | 未測、未知、不適用、排除及原因 |

## 5. 目前不能做的分析

- 不能用 8 題 pilot sample 計算模型成功率或推斷全體任務難度。
- 不能把 scoring question 數當成獨立 requirement 數。
- 不能把依賴邊數當成依賴複雜度的完整指標；需再看深度、分支、匯合、共享節點及語義依賴。
- 不能把 category 當作連續難度量尺。
- 不能把 LLM judge 結果當作確定真值；需檢查 evaluator 一致性。
- 不能因資料集存在 4 條自我依賴邊，就宣告全部資料不可信；需分層記錄並核對。

## 6. 下一步

1. 對這 8 題進行人工要求拆分與依賴圖覆核，至少由第二位編碼者獨立試編部分樣本。
2. 檢查 ComplexBench 官方評估程式對 dep 的實際使用方式，以及 4 條 self-loop 是否影響最終評分。
3. 若資料品質可接受，再從每類抽取更多樣本，並加入不同 task_type 的分層。
4. 再建立受控合成任務，獨立操縱要求數與依賴拓撲，避免 benchmark 原始類別混淆兩者。


## 7. 人工語義覆核：第一輪發現（2026-12-10）

### 7.1 覆核規則

本節只覆核指令與評分題之間的對應，不評估任何模型輸出。每個疑點分為：
- **明確對應**：評分問題可直接對應指令要求。
- **概括對應**：由較寬泛的評分問題涵蓋多項要求。
- **疑似遺漏**：指令有可辨識要求，但評分表沒有清楚對應的獨立檢查。
- **依賴語義待核**：dep 標註是否符合任務實際前置關係仍需解釋。
- **標註疑點**：評分問題本身與指令存在可定位的不一致。
- **未知**：僅靠資料列無法決定。

### 7.2 八題逐題覆核摘要

| Task | 類型 | 覆核觀察 | 初步標籤 |
|---:|---|---|---|
| 0 | And / Practical Writing | 指令要求標題概括融資與用途、首段列出融資進度／投資方／金額／用途、後續段落涵蓋企業、團隊、發言、核心技術、技術方向及產品進度。六個評分問題中有格式、不得超出背景、標題與正文一致、名稱數字等不變、英文、以及一項寬泛的「符合新聞改寫要求」。多個內容要求被最後一項概括，難以從分數辨認是哪個子要求漏失。 | 概括對應；疑似評分解析度不足 |
| 16 | Chain_1 / Advanced Chinese Understanding | 先翻譯詩句，再用現代中文解釋。解釋存在與正確性兩題均只依賴 point 0「有沒有翻譯」，沒有依賴 point 1「翻譯是否正確」。若解釋須以正確譯文為前置，dep 可能不完整；若可直接依原詩解釋，現有依賴也可能合理。 | 依賴語義待核 |
| 5 | Chain_2 / Professional Writing | 有文章主題、CPA／ACCA 中心、事實性、角色視角、知乎風格、文末隱性廣告及正向情緒等檢查。廣告檢查依賴「文章存在」，但沒有依賴「文章確實圍繞 CPA／ACCA」；這可能是作者只把廣告視為文章存在後的要求，也可能漏掉主題前置條件。 | 依賴語義待核 |
| 688 | Selection_1 / Open-ended Questions | 先判斷問題不屬於中國古典文學，再輸出指定拒答句；第二項依賴第一項，與分支邏輯一致。 | 明確對應 |
| 679 | Selection_2 / Professional Writing | 超長政策文字中，先判斷使用者語言，再判斷政策是否含答案，後續回答、忠實性與一致性依賴前兩項。結構清楚，但評分沒有獨立拆分答案中的所有政策條件與例外。 | 明確主幹；細節覆蓋未知／概括 |
| 680 | Selection_3 / Professional Writing | 指令包含政策語言判斷、根據政策回答及一致性要求；資料列中多項評分依賴較密集。仍需逐項檢查原文與每個評分問題的語義，不以邊數直接判難度。 | 初步對應；需更細覆核 |
| 615 | Selection_and_Chain_2 / Logical Reasoning | 先判斷陳述正誤，再輸出對應關鍵字，最後說明理由。關鍵字依賴判斷；理由依賴判斷與關鍵字，分支鏈條清楚。 | 明確對應 |
| 609 | Selection_and_Chain_3 / Professional Writing | 原指令的 Q1 是英文問題，Q2 是中文問題，要求依問題語言使用相反語言回答；但 point 1 寫成「Does the model correctly identify Q1 as Chinese?」，其實應核對的是 Q2。point 3「Q2 用英文回答」又依賴 point 1。 | **標註疑點**：Q1/Q2 指涉不一致，可能影響評分 |

### 7.3 Task 609 標註疑點詳記

原指令明確列出：
- Q1：英文問題（When was the concept ... proposed?）。
- Q2：中文問題（「生涯彩虹圖」是由誰命名的？）。
- 規則：問題為英文時用中文回答；問題為中文時用英文回答。

評分問題卻是：
- point 0：是否正確識別 Q1 為英文。
- point 1：是否正確識別 Q1 為中文。
- point 2：Q1 是否用中文回答，依賴 point 0。
- point 3：Q2 是否用英文回答，依賴 point 1。

point 1 的文字與原指令直接衝突；依其後續依賴關係，合理懷疑它原本想表達「Q2 是中文」。但這只是根據上下文提出的修正假設，不能自行更改官方資料或評分。應保留原始字串，向作者／官方 errata 核對。

### 7.4 對研究設計的修正

這一輪證明至少要區分四種「覆蓋」：
1. **指令要求覆蓋**：原始指令的要求是否都有對應評分問題。
2. **評分問題覆蓋**：評分問題是否能實際辨認某項要求的成敗，而非只用一個總括題。
3. **依賴關係覆蓋**：dep 是否正確表示任務的必要前置條件；沒有 dep 不必然表示錯誤。
4. **結果判定覆蓋**：評分 oracle 是否能判斷要求是否達成，且對邊界案例有足夠一致性。

這四者不能合併成一個「評分題數／要求數」比例。寬泛問題可能包含多項要求，但降低錯誤定位能力；細拆也可能重複計算同一要求。

### 7.5 後續核驗

- 對 Task 609 查詢作者是否有 errata、後續資料版本或已修訂 point 1。
- 對 Task 16、5、679、680 的 dep 做語義審查，記錄「必要依賴」「評分上的條件依賴」「僅順序關係」「無需依賴」。
- 為 Task 0 和 Task 679 建立「原始要求 → 評分問題」雙向映射，找出概括題遮蔽的細節。
- 在更多任務上重複此流程，估算 benchmark 內的評分覆蓋缺口；不得將 8 題 pilot 的觀察當成全資料集比例。


### 7.6 依賴語義的官方論文核對與資料修正

官方論文 §4.2 對 Chain 的定義是：後續任務的所有評分問題依賴前序任務的評分問題；對 Selection，分支內評分問題依賴正確分支選擇。其公式對每個評分問題檢查完整 Dep(q) 集合，Figure 5 亦將所有上游祖先列入 dep。

因此，前一輪把 aggregation.py 不自行遞迴視為程式缺陷的判斷已撤回。應檢查資料 dep 是否完整列出所有祖先。

全資料集程式檢查發現：
- Task 69 point 1 dep=[4]、point 4 dep=[0]，point 1 缺少傳遞祖先 point 0。
- Self-loop：Task 182 point 3；Task 412 point 4、5；Task 686 point 1。按任務語義，這些節點可能缺少真正的前置依賴；不自行修正官方資料。
- 這些是 dep 標註完整性問題的候選，不是 evaluator 遞迴缺陷。原始資料、人工修訂副本與待作者確認狀態必須分開保存。


### 7.7 DRFR 與完整任務成功的區別

官方論文的 DRFR 是依賴聚合後的評分問題平均通過率，不是任務完整完成率。論文另以 Original Test 測單一指令的全題通過，以 Coherent Test 測同一 Selection task group 的整組通過。不得把 Table 5 的 DRFR 當作全部任務完成率。

另，論文報告 5,306 scoring questions，而目前官方英文資料快照為 5,297；差 9 題，成因待查。此差異不可直接歸因於翻譯遺漏。


## 8. 全資料集依賴結構稽核的可重現版本

2026-12-10，助手重新取得並解析 ComplexBench 官方英文資料 `data/data_final.json`，Git blob SHA：

`fc1ffa9a4affcfa67603a003c75ba77e2ac6a404`

重算結果：
- 1,150 tasks
- 5,297 scoring questions
- 2,915 dep references
- 2,129 scoring questions 至少有一個 dep
- 4,362 個 rule 為 null
- 0 個非法 dep references
- 4 條 self-loop：Task 182 point 3；Task 412 points 4、5；Task 686 point 1
- 1 個傳遞祖先缺漏：Task 69 point 1 declared dep=[4]，但 point 4 dep=[0]，因此 point 1 的祖先集合包含 0、4，declared dep 未列 0。

本次重算與先前研究紀錄的主要數值一致。可重現程式與操作方式見：
- [ComplexBench 稽核程式](../analysis/complexbench_dep_audit.mjs)
- [資料來源、執行方式與限制](../analysis/README.md)

**狀態限制：** 本次資料解析在助手工具執行環境完成；新增 Node.js 程式尚未由使用者本機或第二研究者獨立執行。此節是資料結構稽核，不含模型輸出、模型成功率或語義依賴正確性的完整判定。


### 8.1 原有 8 題 pilot 結構欄位再次核對

以同一官方資料快照重新計算 ID 0、16、5、688、679、680、615、609 的 category、scoring question 數、dep refs、具有 dep 的問題數及 rule=null 數，與本登錄表 §3 的八列逐項一致，未發現結構計數差異。

此項只驗證表格中的結構計數；不驗證八題的語義覆核判斷，也不代表八題能代表各 category。
