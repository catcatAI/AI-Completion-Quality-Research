# CCDR-01：完成覆蓋、任務難度與 AI 命中關係研究

**研究代號：** ACQJ-CCDR-01  
**版本：** 0.1.0（探索性方法草案）  
**日期：** 2026-12-10  
**狀態：** 文獻初探與操作化；尚未進行本研究自己的模型實驗

## 1. 核心問題

任務所需的必要覆蓋面越廣、要求越多、依賴關係越複雜、執行跨度越長或需求越不確定時，AI 是否更難同時命中所有必要要求？單項能力表現與整體任務完成率之間是否存在可測量的差距？這種差距受哪些條件影響？

**待驗證命題：** AI 對單一要求或局部子任務的命中能力，可能高於它在同一任務中同時滿足全部必要要求、關係與驗收條件的能力；任務複雜度可能放大兩者差距。

本研究不預設任務越難一定越失敗，也不把要求數直接等同難度；目標是辨認不同複雜度來源對局部命中、整體命中、整合與完成宣告的獨立及交互影響。

## 2. 與既有研究線的關係

- **CIGH-01**：真正意圖如何形成可見要求；CCDR 不把不可推知的事後需求當成早期漏項。
- **CCSH-01**：在某個要求集合下，成果實際覆蓋的廣度、深度、均勻度與整合狀態。
- **CCDR-01**：任務與要求集合的複雜度，如何關聯到局部及整體命中率。
- **ACQJ**：現有證據是否足以支持完成宣告。
- **ACQJ-APP-01**：提供 UI、互動、狀態、資產與整合等案例，但不能由單一領域泛化所有 AI 任務。
- **GHACT-01**：可提供真實 Issue→PR→測試→部署→後續缺陷軌跡。

若要求集合本身不完整，CCDR 只能描述「對已登錄要求的命中」，不能宣稱真正意圖已完整命中。

## 3. 關鍵概念與區分

### 3.1 必要要求

一個可獨立判定適用性、覆蓋狀態與證據的要求單位。可以是功能、品質條件、使用者流程、狀態轉移、介面行為、資料不變條件、相容性或交付條件。

每項要求需有唯一 ID、來源、時間、適用性、重要性／關鍵性、驗收方式及依賴關係。不得把一句自然語言或一個 tokenizer token 自動當成一項要求。

### 3.2 命中層次

- **識別命中**：AI 正確辨識並記錄要求。
- **理解命中**：對要求含義、範圍、條件與依賴的解讀正確。
- **實作命中**：成果實際實現要求。
- **驗證命中**：有適當測試或證據確認要求達成。
- **整體命中**：所有必要要求及必要關係均達到預先定義的驗收條件。

以上層次不能互相替代。AI 說出要求不代表實作；程式碼存在不代表 runtime 可達；單項測試通過不代表整體流程完成。

### 3.3 覆蓋面與 token

本研究中的「覆蓋面」指任務要求／能力面向／關係的範圍，不等於詞彙 token 數、tokenizer token ID 數或模型訓練資料頻率。詞彙可作語料分布代理；語義概念可作能力面向分類；是否命中必須回到任務要求與成果證據。

## 4. 任務難度的多維操作化

先保留向量，不先壓成單一難度總分：

| 維度 | 定義 | 可觀察指標候選 |
|---|---|---|
| B 要求廣度 | 不同必要要求／能力面向的數量與分散程度 | 適用要求數、不同領域／子系統數 |
| D 要求深度 | 單項要求的細緻度、品質門檻及例外條件 | 每項驗收條件數、邊界／錯誤情境數 |
| G 依賴複雜度 | 要求間先後、資料、狀態、介面與因果依賴 | 依賴圖節點／邊、跨模組邊、分支、匯合 |
| H 執行跨度 | 任務所需步驟、輪次、時間與狀態持續性 | 操作步數、跨輪狀態、長程記憶需求 |
| U 需求不確定性 | 缺漏、歧義、衝突與需要澄清程度 | 未定義要求比例、歧義標記、決策分歧數 |
| V 可觀測／可驗證性 | 成果正確與否能否被客觀觀察 | oracle 完備度、可重現性、人工判斷比例 |
| E 環境與整合變異 | 外部服務、平台、資料與執行環境變動 | 外部依賴數、環境差異、非決定性因素 |

B、D、G、H、U、V、E 不可任意相加。先分別分析，再以預先註冊的模型檢查關係。若未證明量尺可比，不報單一難度總分。任務難度盡可能在查看目標模型結果前，依任務結構、獨立專家標註或預先試驗界定，避免以模型失敗循環定義難度。

## 5. 結果指標

每個任務版本及每次執行至少記錄：

1. 要求識別率：正確識別的適用要求／獨立標註的適用要求。
2. 邊際要求命中率（mHR）：實際達成的適用要求／適用要求數。
3. 嚴格整體命中率（sHR）：所有關鍵必要要求與必要依賴均通過的執行比例。
4. 關係命中率：必要依賴、狀態轉移、順序與整合關係達成比例。
5. 關鍵要求失敗率：預先標記為關鍵的要求中未達成比例。
6. 證據充分率：有符合驗收方法之可追溯證據的要求比例。
7. 完成宣告精確度：AI 宣告完成的執行中，真正通過獨立驗收的比例。
8. 完成宣告召回率：獨立驗收通過的執行中，AI 有正確宣告完成的比例。
9. 成本效率：時間、token／計算成本、工具呼叫、人工介入與返工量。
10. 未知／未測比例：尚無足夠證據判定的要求比例，獨立列示。

對任務 i 的適用要求集合 R_i，要求命中值 h_ij ∈ {0,1}：

- mHR_i = Σ_j h_ij / |R_i|
- sHR_i = 1，僅當所有必要要求與必要依賴均通過；否則為 0。跨多次執行報告其通過比例。

mHR 高不代表 sHR 高；sHR 也不能取代缺口位置、嚴重度與未知狀態。加權命中率只作補充，權重須事先定義，並同時提供未加權結果。

## 6. 外部研究與初步證據

### CCDR-LIT-001 — CSE：多重約束組合飽和

Vasileva, “Large Language Models Can Follow Instructions, But Not Many at Once: Phase Transitions in Compositional Constraint Satisfaction,” arXiv:2608.12426, 2026-08-12.

- 以程序生成任務改變同時約束數 k；15 個模型、8 個模型家族；論文描述 36 種可確定驗證約束類型、4,527 probes、369,753 checks，採 deterministic verifiers 而非 LLM judge。
- 區分 marginal constraint satisfaction（mCSR）與 strict all-constraints satisfaction（sCSR）。k 增加時，邊際命中率下降較緩，全部同時通過的 sCSR 下降更快。
- 摘要報告 k=8 時單項命中約 41%，全部八項同時通過 5.7%；最強模型在 7 項約束時嚴格通過率跌破 50%，12/15 模型在 3 項或更少時已低於 50%。
- 作者報告結構性約束比詞彙型約束更容易隨組合負荷下降，並認為失敗累積近似乘法；共失敗主要與共享輸出特徵有關。
- **價值：** 直接支持單項能力與整體同時命中不是同一指標。
- **限制：** arXiv 預印本；純合取式約束，不含序列鏈、條件分支、巢狀依賴；只納入可程式確定驗證的要求，排除語義連貫、實用性、事實正確等重要條件；高 k 是壓力測試；作者指出規格漏洞與約束相容性選擇偏差。不可把其 k 門檻當成所有應用任務通用門檻。
- 來源：https://arxiv.org/abs/2608.12426



### CCDR-LIT-005 — ComplexBench：組合結構與巢狀依賴

Wen et al., “Benchmarking Complex Instruction-Following with Multiple Constraints Composition,” NeurIPS 2024 Datasets and Benchmarks Track, DOI: 10.52202/079017-4371.

- 建立 1,150 條複雜指令；分類包含 4 種約束類型、19 個約束維度與 4 種組合類型：And、Chain、Selection，以及混合 Selection & Chain；並記錄巢狀深度。
- 不同組合類型的平均約束數與巢狀深度不同，因而可把「要求數」與「依賴／組合方式」分開觀察。
- 論文比較原始指令與分解後多輪互動，GPT-3.5-Turbo-1106 在多種組合類型中分解後表現下降；例如 Selection 巢狀深度 ≥3 的分數由 0.475 降至 0.411，Selection & Chain 巢狀深度 ≥3 由 0.482 降至 0.415。分解不保證改善，可能引入多輪累積錯誤。
- **價值：** 補足 CSE 的純合取式限制，提供 Chain、Selection、混合與巢狀結構分類；任務分解應作為實驗介入，而非預設解法。
- **限制：** 主要是複雜指令遵循／文字回應，不等於實際軟體工程依賴圖；部分評估使用 LLM evaluator 加規則，與純 deterministic verifier 不同；特定模型與資料集結果不可泛化。
- 資料與程式：官方 repo 公開英文資料 data/data_final.json。
- 來源：https://proceedings.neurips.cc/paper_files/paper/2024/hash/f8c24b08b96a08ec7a7a975feea7777e-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/thu-coai/ComplexBench

### CCDR-LIT-006 — ConceptMix：跨模態概念組合命中

Wu et al., “ConceptMix: A Compositional Image Generation Benchmark with Controllable Difficulty,” NeurIPS 2024 Datasets and Benchmarks Track, DOI: 10.52202/079017-2731.

- 對文字到圖像模型，逐步增加提示中需要共同出現的視覺概念；概念類型包含物件、顏色、形狀與空間關係。
- 評估不只看每項概念是否偶爾出現，而是檢查生成圖像是否同時包含全部指定概念；論文報告多個模型的完整命中分數隨概念數 k 增加而下降，並使用人類研究比較自動評分與人類判斷。
- **價值：** 提供跨模態對照：局部概念可生成，不代表所有概念能在同一成果中正確組合；全命中與部分命中需分開。
- **限制：** 圖像生成的概念綁定不同於文字指令、程式功能或長程 Agent；自動評分以 VLM 判斷概念是否出現，仍需考慮評估器偏差；不可把圖像模型數據當成語言模型／程式 Agent 的完成率。
- 來源：https://papers.nips.cc/paper_files/paper/2024/hash/9c3563bbeb2ad7f3b3b8ed0fcd3b440f-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2408.14339

### CCDR-LIT-001 來源品質補充

- CSE 預印本 Appendix A 表示 probes、deterministic verifiers、raw outputs 與 evaluation code 將於正式發表後釋出；本次查核未找到已公開的官方程式／資料庫，因此目前可核對論文描述，但不能聲稱已重現其實驗。
- 論文數量描述存在需保留的內部不一致：摘要與 §3.1 說 36 constraint types；Limitations §274 說 30 constraint types；Appendix Q §837 又說 audit 30 constraint verifiers。正式引用暫保留「主要方法段落報告 36；限制與 verifier audit 另出現 30」的版本差異，不自行猜測哪個數字正確，待作者釋出資料或後續版本釐清。

### CCDR-LIT-002 — E2EDevBench：端到端軟體需求完成

Zeng et al., “Benchmarking and Studying the LLM-based Agent System in End-to-End Software Development,” arXiv:2511.04064, 2025-11-06.

- 建立動態更新的軟體開發任務集，結合測試案例功能評估與細粒度需求符合評估。
- 作者報告其研究設定中 Agent 約完成 50% 的要求；表現受任務分解與協作架構影響，需求遺漏與自我驗證不足是主要失敗來源。
- **價值：** 將程式碼是否可運行與需求是否真正完成分開；任務分解方式可能改變複雜任務命中。
- **限制：** 預印本及特定 Agent／工具環境；需求符合部分使用 LLM 評估；約 50% 是該基準結果，不是普遍完成率。
- 來源：https://arxiv.org/abs/2511.04064

### CCDR-LIT-003 — PROBE：程式生成難度分層

Nogueira, Vieira & Campos, “PROBE: Benchmarking Code Generation in Large Language Models,” Empirical Software Engineering, online 2026-08-15; arXiv:2607.13820.

- 從 Project CodeNet 整理 1,651 個問題，跨五種程式語言，評估功能正確性、接近有效解的程度與程式碼品質。
- 難度 level 0 增至 level 3 時，各模型 pass@1 與 pass@5 均明顯下降；作者報告 level 0 pass@1 約 0.39–0.77，level 3 約 0.02–0.20。
- **價值：** 提供演算法／結構問題難度分層與命中下降的證據。
- **限制：** 主要是文字到程式碼與單題解題，不等於多模組產品、UI／互動、長程 Agent 或使用者目的完成；難度分級不能直接與 CSE 的 k 或本研究 B/D/G/H 對照。
- 來源：https://arxiv.org/abs/2607.13820；https://doi.org/10.1007/s10664-026-10904-5

### CCDR-LIT-004 — Autonomous Agent failure analysis

Lu, Li & Huo, “Exploring Autonomous Agents: A Closer Look at Why They Fail When Completing Tasks,” ASE 2025, DOI: 10.1109/ASE63991.2025.00330.

- 34 個可程式化任務，三種 Agent framework、兩種 LLM backbone；作者報告任務完成率約 50%，並將失敗分為規劃錯誤、執行問題與錯誤回應生成等階段。
- 任務以可執行輸出和 ground truth 評估；作者明確排除難以程式化評估的前端介面生成任務。
- **價值：** 支持把失敗定位到規劃、執行、修正階段，而非只記錄總成功率。
- **限制：** 34 題、特定框架與模型；排除前端介面生成，不能估 UI／互動完成率；研究焦點是 Agent framework，不是純模型能力。
- 來源：https://doi.org/10.1109/ASE63991.2025.00330

## 7. 綜合證據判讀

目前外部證據初步支持：
- 任務難度提高時，程式生成正確率可能下降（PROBE）。
- 同時要求多項條件時，單項通過率與整體全通過率可能明顯分離（CSE）。
- 端到端軟體 Agent 會因需求遺漏、規劃／分解與自我驗證問題而未能滿足全部要求（E2EDevBench）。
- 只看成功率不足以定位 Agent 失敗來源，階段性失敗分析有研究價值（ASE 2025）。

目前仍未證明：
- 要求數、依賴圖複雜度、任務跨度、歧義各自對整體命中率的因果效應。
- 上述關係是否跨領域、跨模型、跨 Agent 架構穩定成立。
- 是否存在普遍固定的能力臨界點或單一難度函數。
- 多需求失敗主要來自模型能力、上下文管理、提示、工具、規劃架構或驗證流程中的哪一因素。

## 8. 實驗設計

### 8.1 第一階段：受控合成任務

先建立可確定驗證的最小任務，不直接從大型真實專案開始。

A. **要求數操縱**：保持要求類型與平均單項難度相近，逐步增加獨立要求數，測量 mHR 與 sHR。

B. **依賴關係操縱**：保持要求數相同，分別建立低依賴、線性鏈、分支、匯合、多模組共享狀態等結構；避免只增加節點數。

C. **跨度操縱**：保持最終要求相同，改變完成所需操作步數、狀態保留時間與中途干擾。

D. **不確定性操縱**：比較明確規格、存在可澄清歧義、部分上下文缺失；不可把不可推知要求算成模型漏項。

E. **可驗證性操縱**：分開確定性 oracle、需專家判斷、使用者情境驗收；不要把評估器困難誤當模型失敗。

### 8.2 第二階段：介入比較

在相同任務、模型、工具與預算下，比較一次性完整指令、要求清單／外部狀態表、先分解再執行、階段性 checkpoint 與測試、執行後獨立驗收／反向檢查。記錄命中率、返工、時間、token／工具成本，避免只報成功提升。

### 8.3 第三階段：真實任務外部效度

從 ACQJ-APP-01 應用／遊戲任務、GHACT 公開專案事件鏈及其他領域案例抽樣。保留原始任務、要求版本、上下文、模型／Agent／工具、執行軌跡、產物、測試與後續缺陷。只有分母與證據可靠時才計算覆蓋與完成率。

## 9. 混淆因素

控制模型版本、推理設定、temperature、上下文與輸出預算；system prompt、歷史上下文可見性與檢索策略；工具權限、執行環境、外部網路與依賴可用性；任務領域、語言、資料集熟悉度；單項要求難度與要求相容性；Agent 架構、分解策略、checkpoint 與重試政策；驗收器品質、測試覆蓋、人工評分者一致性；人類協助、時間／成本上限及停止規則。同一條件需多次執行，不可只挑最好輸出。

## 10. 失敗分類

- OM：要求未識別／遺漏。
- IN：要求含義或範圍理解錯誤。
- IM：已理解但未實作。
- DP：依賴、順序、狀態或整合關係失敗。
- EX：執行／環境／工具失敗。
- VF：驗證不足、測試缺漏或錯誤 oracle。
- SC：範圍偏移、以容易子任務替代原目標。
- CL：已存在缺口但仍錯誤宣告完成。
- UN：證據不足，無法判定。

不得把 UN 當作失敗或成功；不得將同一根因造成的多項下游失敗當成互相獨立的多個能力缺陷。

## 11. 初始假設與反駁條件

- CCDR-H1：控制單項難度與相容性後，增加彼此獨立的必要要求數，可能使 sHR 比 mHR 更快下降。若多個模型／任務集未呈現穩定差距，或差距完全由評估器／不相容要求造成，需修正。
- CCDR-H2：要求數相同時，增加依賴圖深度、分支與匯合，可能額外降低關係命中率與 sHR。若受控操縱不造成差異，假設不成立或依賴類型需細分。
- CCDR-H3：需持續追蹤的狀態／結構性要求，可能比一次性局部要求更易在長流程中遺失。
- CCDR-H4：分解、外部狀態管理與 checkpoint 可能改善整體命中，但效果依任務、模型與額外成本而異。
- CCDR-H5：完成宣告準確度可能隨覆蓋／依賴複雜度增加而與實際 sHR 分離。
- CCDR-H6：需求不確定性與驗證困難可能改變觀察到的命中率；若不控制，會錯把需求／評估問題歸因於模型能力。

## 12. 報告規則

- 不用跨領域單一難度分數或模型總排名掩蓋不同能力面。
- 不以單一基準的臨界 k 宣稱所有 AI 的通用限制。
- 不把要求數、文字 token 數、模型 tokenizer token 數混為一談。
- 不把人類評估者未能判定、工具無法執行、任務未要求與模型實際失敗混為一類。
- 總體比例需交代抽樣框、分母、任務版本、模型版本、重複次數與信賴區間。
- 保留反例、未命中與成功案例。
- 本研究目前只有外部文獻初探與方法草案，尚未產生本研究自己的模型測試數據。

## 13. 下一步

1. 取得並檢查 CSE、PROBE、E2EDevBench 可用資料／程式／任務規格，確認可否重用其任務或只借鑑測量方法。
2. 建立 CCDR task schema 與首批 12–20 個合成任務原型，涵蓋獨立要求、依賴鏈、分支／匯合及長程狀態；先人工檢查要求相容性與 oracle。
3. 小規模 pilot 估計重複執行變異、標註一致性與測試器誤差，再決定正式樣本量。
4. 從 APP-01 抽取少量真實應用／遊戲任務，檢查合成任務觀察能否外推。
5. 完成 pilot 後再修訂假設與操作定義；不得將草案當作已驗證標準。

## 參考來源

- Vasileva, M. I. (2026). *Large Language Models Can Follow Instructions, But Not Many at Once: Phase Transitions in Compositional Constraint Satisfaction*. arXiv:2608.12426. https://arxiv.org/abs/2608.12426
- Zeng, Z., Li, Y., Xie, R., Ye, W., & Zhang, S. (2025). *Benchmarking and Studying the LLM-based Agent System in End-to-End Software Development*. arXiv:2511.04064. https://arxiv.org/abs/2511.04064
- Nogueira, R. P., Vieira, M., & Campos, J. R. (2026). *PROBE: Benchmarking Code Generation in Large Language Models*. Empirical Software Engineering. https://doi.org/10.1007/s10664-026-10904-5 ; https://arxiv.org/abs/2607.13820
- Lu, R., Li, Y., & Huo, Y. (2025). *Exploring Autonomous Agents: A Closer Look at Why They Fail When Completing Tasks*. ASE 2025. https://doi.org/10.1109/ASE63991.2025.00330


## 14. ComplexBench 官方資料集初步稽核（2026-12-10）

### 14.1 資料來源與快照

直接讀取官方 GitHub repo thu-coai/ComplexBench 的英文資料 data/data_final.json，而非只引用論文摘要或簡報。

- 檔案：https://github.com/thu-coai/ComplexBench/blob/main/data/data_final.json
- Blob SHA：fc1ffa9a4affcfa67603a003c75ba77e2ac6a404
- 任務數：1,150。
- 評分問題數：5,297。
- dep 依賴邊總數：2,915。
- 具有至少一個依賴的評分問題：2,129（40.2%）。
- rule 為 null 的評分問題：4,362（82.3%）；多數評分問題不能僅靠資料內規則欄位作確定性自動驗證。

### 14.2 類別分布

| category | 任務數 | 比例 |
|---|---:|---:|
| And | 475 | 41.3% |
| Chain_1 | 70 | 6.1% |
| Chain_2 | 170 | 14.8% |
| Selection_1 | 80 | 7.0% |
| Selection_2 | 224 | 19.5% |
| Selection_3 | 46 | 4.0% |
| Selection_and_Chain_2 | 30 | 2.6% |
| Selection_and_Chain_3 | 55 | 4.8% |
| **合計** | **1,150** | **100%** |

category 是任務層級互斥分類；composition_types 可重疊，同一任務可同時屬於多種組合，因此其次數不可相加當成任務總數。

### 14.3 依賴圖資料品質疑點

對每個任務的 scoring_questions.point_id 與 dep 逐一檢查，發現 4 條自我依賴邊，涉及 3 個任務：

| task ID | category | 自我依賴 point_id |
|---:|---|---:|
| 182 | Chain_2 | 3 |
| 412 | Chain_2 | 4 |
| 412 | Chain_2 | 5 |
| 686 | Selection_1 | 1 |

官方 README 將 dep 定義為「此評分問題所依賴的評分問題編號」。依照該定義，point_id 依賴自身是**自我依賴標註異常／待作者確認**。但官方 aggregation.py 的 get_rely_judgment() 是單次迴圈，對自我依賴只會讀取該問題自己的原始判定：原始判定為 False 時仍是 False，為 True 時仍是 True；因此在目前實作中它不會造成遞迴，也不改變該問題結果。仍需保留為資料標註異常，不能拿來計算正常依賴深度。

### 14.4 可供 CCDR 使用的欄位

官方資料每個任務提供 main_id、task_types、instruction／instruction_en、constraint_dimensions、composition_types、category，以及 scoring_questions：point_id、question／question_en、rule、constraint_dimensions、composition_types、dep。

因此可把一個任務拆成「任務提示 → 評分問題 → 依賴圖 → 各項驗收」的結構。對本研究而言，這比單純統計 prompt 長度或要求數更有價值。

### 14.5 解讀限制

- 82.3% 的 rule 為 null，不代表這些要求無法評估；代表資料欄位沒有提供可直接套用的規則型 oracle，需依基準原評估流程使用 LLM evaluator／人工判斷。這類判定需另外估計評估者一致性與偏差。
- scoring_questions 不必然等同互相獨立的原子要求；有些問題可能是前置條件、子結果或同一要求的不同驗收角度。不能把 5,297 直接當成 5,297 個獨立要求。
- dep 是作者標註的評分依賴，不等同真實軟體系統的程式呼叫圖、資料流或架構依賴。
- 自我依賴異常需要逐項核對原始中文、英文翻譯、論文定義與作者程式碼；本輪只標記疑點，不擅自修正官方資料。
- 任務類別分布是 ComplexBench 的研究者設計樣本，不是自然使用者提示的母體分布。

### 14.6 本研究的資料稽核結論

ComplexBench 可作 CCDR 第一批「組合結構／依賴」資料來源，但不能直接作完整軟體任務 benchmark。它有明確任務、評分問題與依賴欄位，適合建立任務級 schema；然而，規則型 oracle 覆蓋有限，且存在待核實的自我依賴資料異常。後續抽樣應先做資料品質過濾，再分析模型結果。



## 15. 任務級抽樣試編碼

ComplexBench 第一批 8 題分層 pilot sample、抽樣規則、任務結構摘要與逐題欄位見 [CCDR-01 任務級抽樣登錄表](../case_studies/CCDR_TASK_SAMPLE_REGISTER.md)。這 8 題只供建立編碼 schema，不代表模型表現或任務母體分布。


### 14.7 官方評估程式的依賴傳播稽核

直接讀取官方 evaluation/aggregation.py（blob SHA：ae36602b9c81616303d976f8cb526714cda226fd），檢查 get_rely_judgment(entry)：

- 函式先複製原始 point_judges 到 point_judges_rely。
- 之後每個 scoring question 的 dep 都讀取 entry['point_judges'][dep]；若原始依賴判定為 False，就將目前問題的 point_judges_rely[i] 設為 False。
- 函式沒有讀取已更新的 point_judges_rely[dep]，因此目前只傳播直接依賴的原始失敗，不會遞迴計算整條依賴鏈的傳遞閉包。

**可重現的程式邏輯例：** 若 A 的原始判定為 False、B 依賴 A、C 依賴 B，原始判定為 [False, True, True]，現有程式會產生 [False, False, True]。若 dep 的語義要求「前置條件失敗後，下游所有依賴節點都應失敗」，C 仍為 True 就可能高估下游通過；若作者刻意只做一層直接依賴調整，則需在方法說明中明確限定。

資料中存在真實的兩層依賴例：
- task 69 / Chain_2：point 4 depends on point 0；point 1 depends on point 4；point 1 未直接列 point 0 為依賴。
- 若 point 0 原始判定失敗、point 4 原始判定成功，現有程式會把 point 4 的依賴調整結果設為 False，但 point 1 仍會查看 point 4 的原始成功判定，因此不會被連帶設為 False。

這是**評估器邏輯風險／待確認**，不是已證明所有 benchmark 結果錯誤。需要核對作者對 dep 的形式定義、論文評分公式與其預期的傳遞規則。

### 14.8 依賴圖深度分布（自我依賴邊排除後）

依照資料 dep 欄位建立有向圖，排除 4 條自我依賴邊後，計算每個任務的最長依賴路徑深度：

| 最長依賴深度 | 任務數 |
|---:|---:|
| 0 | 476 |
| 1 | 408 |
| 2 | 239 |
| 3 | 21 |
| 4 | 3 |
| 5 | 1 |
| 9 | 2 |
| **合計** | **1,150** |

- 深度至少 2：266 題（23.1%）。
- 深度至少 3：27 題（2.3%）。
- 最大深度：9。
- 此深度是依資料 dep 邊計算的圖論指標，不是經驗難度分數，也不代表任務實際需要的認知步數。
- 這個分布讓依賴複雜度可以獨立於評分問題數進行分析；但在使用模型結果前，仍需先解決上述評估器是否應做傳遞失敗傳播的問題。


## 16. 任務級人工覆核：評分覆蓋不等於要求覆蓋

ComplexBench 8 題 pilot 的第一輪語義覆核見 [CCDR_TASK_SAMPLE_REGISTER.md §7](../case_studies/CCDR_TASK_SAMPLE_REGISTER.md#7-人工語義覆核第一輪發現-2026-12-10)。

初步發現：
- 一項寬泛評分問題可能概括多個指令要求，因而無法定位具體漏失（Task 0）。
- dep 依賴邊未必等同語義上所有必要前置條件；缺邊需逐題判讀，不能自動視為錯誤（Task 16、5）。
- 選擇分支清楚的任務可出現較明確的依賴對應（Task 688、615）。
- 評分題本身可能有文字指涉錯誤（Task 609：Q1/Q2 語言標籤不一致）。
- 超長輸入不必然對應大量評分點，評分點數也不必然代表完整要求覆蓋（Task 679）。

因此新增四個獨立覆蓋概念：指令要求覆蓋、評分問題覆蓋、依賴關係覆蓋、結果判定覆蓋。不得用 scoring question 數直接代替原子要求數，也不得用 dep 邊數直接當作依賴難度。


## 14.9 更正：依賴傳遞閉包是資料契約，不是評估器遞迴責任

**撤回 14.7 對官方 aggregation.py 的原始疑慮。** 官方論文 §4.2 明確定義：
- 對 Chain，後續任務的所有評分問題依賴前序任務的評分問題；
- 對 Selection，分支內所有評分問題依賴正確分支的選擇結果；
- 最終公式為 (r'_q = r_q land igwedge_{p\in Dep(q)} r_p)。

Figure 5 的依賴表也把所有上游前置問題列入 Dep(q)，不是只列直接父節點。因此官方 aggregation.py 使用原始 point_judges 逐一檢查 dep 清單，是符合該資料契約的實作；它不需要自己遞迴展開圖。先前將「不遞迴」判為 evaluator bug，屬於研究者誤讀，應撤回。

### 14.10 全資料集依賴清單完整性檢查

對官方英文資料快照（1,150 tasks、5,297 scoring questions、2,915 dep references）逐題檢查：每個節點的 dep 清單是否已包含其所有 dep 祖先（排除 self-loop 後計算）。

- 具有依賴的評分問題：2,129。
- 找到 **1 個節點**未列出其傳遞祖先：Task 69 / point 1。
- Task 69 的 point 1 依賴 point 4；point 4 依賴 point 0；但 point 1 的 dep 只有 [4]，未包含 [0]。
- 這表示該資料列的 dep 清單不符合論文 Figure 5 所示的完整前置集合格式。由於 point 0 的失敗理應透過 point 4 阻止 point 1，缺少 point 0 可能讓 point 1 在 point 0 失敗時仍獲得通過判定。
- 此項是**資料 dep 完整性缺口**，不是 aggregation.py 未遞迴的缺陷。

### 14.11 自我依賴標註與漏失的前置條件

全資料集找到 4 條 self-loop，涉及 3 個任務：
- Task 182 / point 3：point 3 depends on itself；問題要求在英文單字後加 emoji，語義上可能應依賴先前的英文翻譯（point 2）。
- Task 412 / point 4：point 4 depends on itself；問題要求在歷史背景後介紹旅遊策略，語義上可能應依賴歷史背景項（point 3）。
- Task 412 / point 5：point 5 depends on itself；問題要求在旅遊策略後介紹附近美食，語義上可能應依賴旅遊策略項（point 4）。
- Task 686 / point 1：point 1 depends on itself；問題要求判定無錯後輸出指定句，語義上應依賴 point 0 的無錯判定。

這些 self-loop 不會讓現有 aggregation.py 遞迴，也不會自動改變自身原始判定；真正的問題是它們沒有表達必要的前置條件，可能使下游項目未被正確 gating。以上「可能應依賴」是按任務文字與論文 Chain 定義作出的語義判讀，需保留原始資料並標記為待作者確認，不直接修改官方 benchmark。

### 14.12 依賴深度統計的限制更新

先前 14.8 的深度分布是把 4 條 self-loop 刪除後，對剩餘已標註邊計算的圖論深度。由於 self-loop 可能取代漏標的真實前置邊，Task 182、412、686 的實際依賴深度會被低估。因此：
- 保留既有數值作為「原始 dep 標註圖（刪除 self-loop 後）」的描述統計；
- 不再把它當作經語義修復後的任務依賴深度分布；
- 在任何難度分析前，先對異常任務建立人工修訂副本，並與官方原始資料並列；
- 目前只確認 1 個傳遞祖先缺漏及 4 個 self-loop，尚未證明其他任務 dep 在語義上全部正確。


## 14.13 論文分數的解讀邊界：DRFR 不是任務完整完成率

官方論文 §4.2 將 DRFR 定義為所有評分問題經依賴聚合後的平均值：

\[
DRFR = \frac{\sum_{i,j} r'_{ij}}{\sum_i m_i}
\]

分母是評分問題總數，不是任務總數。因此論文 Table 5 的 GPT-4-1106 overall 0.800，應解讀為**依賴調整後的評分問題平均通過率**，不可表述成「80% 任務完整完成」。

論文 §5.2.3 另外為 Selection 設計 Original Test（每個 instruction 的全部 scoring questions 是否通過）與 Coherent Test（同組不同分支指令是否全部通過）。論文報告多層 Selection 下 GPT-4 Coherent Test 僅 14.9%，顯示單題／評分點平均與整組一致完成之間可能有顯著落差。這是比單獨引用 DRFR 更接近「全部必要要求同時命中」的證據，但仍限於其 Selection 任務組與原論文實驗設定。

### 論文與英文資料快照的數量差異

- 論文 §4.3 報告 1,150 instructions、5,306 scoring questions。
- 官方 README 記載 2025-01-29 釋出英文翻譯版本 data/data_final.json。
- 直接解析目前官方英文檔案（blob SHA fc1ffa9a4affcfa67603a003c75ba77e2ac6a404）得到 1,150 tasks、5,297 scoring questions。
- 差異為 9 個 scoring questions。類別平均值大致吻合論文 Table 2，但目前無法確認是論文統計誤差、翻譯版本調整、資料修訂或其他原因。
- 暫列**版本／統計差異待釐清**；不可把 5,306 與 5,297 混用，也不可在沒有原始中文資料或 commit history 證據時聲稱英文翻譯刪除了 9 題。



## 17. 下一階段：受控實驗方案

已建立 [CCDR-02 受控實驗方案](CCDR_CONTROLLED_EXPERIMENT_PROTOCOL.md)，把要求數量、組合拓撲、依賴深度、Selection 分支、邊際命中、聯合命中及完成宣告分開操作化。這是尚未執行的研究設計，不能引用為實驗結果。


## 17. ComplexBench 全資料集依賴稽核的重現入口

全資料集結構稽核已加入可重跑程式，固定官方英文資料檔 Git blob SHA，並記錄 1,150 tasks、5,297 scoring questions、2,915 dep references、4 self-loops 及 1 個傳遞祖先缺漏。詳見 [CCDR 任務級登錄表 §8](../case_studies/CCDR_TASK_SAMPLE_REGISTER.md) 與 [ComplexBench 稽核重現程序](../analysis/README.md)。

此重現程序只驗證資料結構與依賴閉包，不替代對依賴語義的人工判斷，也不包含模型輸出或任務完成率。


## 14.12 5,306 與 5,297 題數差異的算術核對

論文正文及 Table 2 報告 1,150 instructions、5,306 scoring questions；官方英文資料快照實際解析為 5,297 題。Table 2 八類別的任務數與每任務平均 #Ques（兩位小數）加權後為 5,296.01。若各類別平均值按兩位小數四捨五入，總數的最大四捨五入偏差小於 5.75，故上限小於 5,301.76，不能解釋 5,306。整體平均 4.61 因精度較低，仍不足以判別兩者。

因此，差 9 題不能直接歸因於英文翻譯遺失；目前只能確認論文正文總數與類別平均統計之間存在算術不一致，而英文快照題數接近類別加權估計。原因仍待原始標註資料、版本紀錄或作者澄清。不得擅自修正官方資料或將任一數字宣稱為作者確認的正確總數。
