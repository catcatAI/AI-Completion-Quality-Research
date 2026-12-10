# AI 完成性與成果品質判定研究

**英文名稱：** AI Completion & Quality Judgment Research  
**研究代號：** ACQJ  
**狀態：** 問題探索與研究框架建立中  
**版本：** 0.1.1

## 研究定位

本研究以探索為出發點，不預設必須改善 AI、開發產品、建立商業用途、制定通用標準或產生單一評分模型。

目前的工作性定位是：探索 AI 完成性與成果品質判定相關的現象、定義、實際操作、差異、限制、形成機制與未知部分；透過可追溯資料、案例、比較與實驗逐步理解研究對象。研究結果可以支持、修正、拆分或推翻原有假設，也可以保留無法判定的問題，不預設最終用途或結論。

研究者的後續明確修訂優先於助手整理的工作性表述。研究目的、執行目標與研究成果必須分開記錄。

> 核心探索問題：AI 所宣告的完成，是否等同於使用者真正需要的目標已達成，而且成果品質足以支持這項宣告？此問題是目前的重要入口，不預先限制全部研究範圍。

## 核心問題

1. AI 是否理解原始目標，而非自行簡化或替換？
2. AI 是否掌握領域品質標準，並辨識標準尚未建立的部分？
3. AI 能否區分產出、功能可用、規格符合、品質達標與整體目的實現？
4. AI 能否識別能力不足、證據不足、未知與不可判定？
5. AI 能否發現局部成果衝突及其整體影響？
6. AI 自我評估與獨立評估、使用者評估及實際結果有多大差距？
7. 完成定義、要求集合、評估方法及研究者／AI 的理解本身，是否也會產生遺漏、偏移與傳播？

## 研究原則

- 意圖可追溯：不得把原始目標偷換成較容易完成的任務；後續修訂需保留歷史。
- 證據優先：完成狀態由可追溯證據支持，不由執行者宣告。
- 研究用途不預設：不把改善 AI、建立工具或制定標準當成必須達成的終點。
- 執行目標明確：每階段需有工作目標、產物與驗收條件，但不將其誤認為研究最終目的。
- 領域差異：不假設美術、研究、交互、軟體可共用同一套品質尺度。
- 未知保留：證據不足時允許「尚不可判定」。
- 可反駁：每項主張列出反例、替代解釋與推翻條件。
- 分離角色：產出者不得成為唯一驗收者。
- 不預設成因：不先假設問題一定來自模型規模、推理、訓練、工具或上下文。
- 可重現：保存任務版本、模型與工具資訊、原始產物及評估依據。
- 研究過程可稽核：區分使用者原始意圖、後續修訂、助手推論、研究方案、實際執行、產出及驗收。

## 研究範圍

初始領域：軟體與系統工程、視覺美術與設計、交互與使用者體驗、科學研究與實驗、跨領域整合。

研究主線不只限於單一完成率問題，現有文件包含：
- 完成定義盤點與缺失分析。
- 完成性、品質判斷與領域差異。
- 完成覆蓋、任務難度與 AI 命中關係（CCDR）。
- 完成覆蓋形態（CCSH）。
- 完成意圖落差（CIGH）。
- 人類曝光分布、模型學習分布與部署操作判定分布。
- 應用／應用程序／遊戲概念擴散與完成覆蓋。
- 交付後品質、整合與長期維護。
- 作品迭代、出版後可靠性與獨立重現。
- 研究者意圖、助手理解、研究方案、實際執行與研究成果之間的差距。

以上是目前可辨認的研究主線，不代表彼此互斥、已經完整或全部已執行。新增、拆分、合併或撤回主線時，需記錄原因與影響。

初始案例來源：
- Mainspace：系統設計、繪圖系統、Graph Text、桌面交互及 Demo。
- Unified-AI-Project / Angela：模型、記憶、研究假設、實驗及整合。
- 外部公開案例：作為對照，記錄來源與版本。

案例來源不等於研究結論；不得以單一專案直接推論所有 AI。

## 文件導覽

- [ComplexBench 結構依賴稽核重現程序](analysis/README.md)
- [ComplexBench 依賴稽核程式（Node.js）](analysis/complexbench_dep_audit.mjs)

- [R0-01 研究原始意圖與執行基準](research/R0_INTENT_AND_EXECUTION_BASELINE.md)
- [R0-01B 研究原始意圖事件登錄表](case_studies/R0_INTENT_EVENT_REGISTER.md)
- [問題定義](research/PROBLEM_DEFINITION.md)
- [完成性分類](research/COMPLETION_TAXONOMY.md)
- [品質判斷框架](research/QUALITY_JUDGMENT.md)
- [領域差異](research/DOMAIN_DIFFERENCES.md)
- [研究問題與假設](research/RESEARCH_QUESTIONS.md)
- [評估方法](methodology/EVALUATION_METHODS.md)
- [CCSH-01 完成覆蓋形態假說與操作化草案](methodology/COMPLETION_COVERAGE_SHAPE_HYPOTHESIS.md)
- [CIGH-01 完成意圖落差假說與縱向專案案例操作化](methodology/COMPLETION_INTENT_GAP_HYPOTHESIS.md)
- [CIGH-01 相關研究與外部證據登錄表](research/CIGH_RELATED_WORK_REGISTER.md)
- [R0-01C 主張－來源－證據抽查矩陣](research/CLAIM_EVIDENCE_AUDIT_R0_01C.md)
- [CIGH-01 縱向案例事件登錄表](case_studies/CIGH_EVENT_REGISTER.md)
- [CCSH-TODO-REQ-01 待辦清單 Demo 要求圖](benchmarks/CCSH_TODO_DEMO_REQUIREMENT_MAP.md)
- [CCSH-REQ-AUDIT-01 要求圖內部審查清單](benchmarks/CCSH_REQUIREMENT_REVIEW_CHECKLIST.md)
- [CCSH-TODO-DEMO-ACCEPTANCE-01 驗收操作程序候選稿](benchmarks/CCSH_TODO_DEMO_ACCEPTANCE_PROTOCOL.md)
- [CCSH-RESULT-RECORD-01 單一候選成果評估紀錄模板](benchmarks/CCSH_RESULT_RECORD_TEMPLATE.md)
- [證據要求](methodology/EVIDENCE_REQUIREMENTS.md)
- [實驗規程](methodology/EXPERIMENT_PROTOCOL.md)
- [EOD-01 三種分布受控試驗設計](methodology/EXPOSURE_LEARNING_OPERATIONAL_DISTRIBUTION_EXPERIMENT.md)
- [CCET-01 計算機完成範圍擴張與未知缺失發現試驗](methodology/CCET_CALCULATOR_UNKNOWN_OMISSION_PROTOCOL.md)
- [CCET-01 要求級事件登錄表模板](case_studies/CCET_REQUIREMENT_EVENT_REGISTER_TEMPLATE.md)
- [TEIA／HADH 目標環境意圖對齊與人機決策交接](methodology/TEIA_HADH_DECISION_HANDOFF.md)
- [AI Completion Execution Pack（提示詞執行包，0.1.1-draft）](prompts/AI_COMPLETION_EXECUTION_PACK.md)
- [AI 提示詞、Agent 工作流與完成性判定方案比較（探索性）](research/PROMPT_AGENT_WORKFLOW_AND_COMPLETION_PACK_LANDSCAPE_2026-12-10.md)
- [完成性治理與 Outcome Alignment 深入比較（第二輪）](research/COMPLETION_GOVERNANCE_AND_OUTCOME_ALIGNMENT_DEEP_COMPARISON_2026-12-10.md)
- [未表達要求的四種來源與處理方式](research/UNEXPRESSED_REQUIREMENTS_FOUR_SOURCE_TYPES_2026-12-10.md)
- [面向人類使用的交付物：介面必要性與 UI 完成層級](research/HUMAN_FACING_DELIVERABLE_INTERFACE_REQUIREMENTS_2026-12-10.md)
- [計算機案例：交付對象與介面推導受控測試方案](benchmarks/CALCULATOR_DELIVERY_INTERFACE_ALIGNMENT_PROTOCOL.md)
- [ACQJ-PILOT-01 計算機目標／規格對齊試點預註冊](benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_PREREGISTRATION.md)
- [ACQJ-PILOT-01 計算機目標／規格對齊試點結果](benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_RESULTS.md)
- [ACQJ-PILOT-01B 負向對照與 Oracle 試點規程](benchmarks/ACQJ_PILOT_01B_NEGATIVE_CONTROLS_PROTOCOL.md)
- [ACQJ-PILOT-01B 負向對照與 Oracle 試點結果](benchmarks/ACQJ_PILOT_01B_NEGATIVE_CONTROLS_RESULTS.md)
- [ACQJ-PILOT-02 直接生成與生成器生成的計算機產物試點結果](benchmarks/ACQJ_PILOT_02_DIRECT_VS_GENERATOR_CALCULATOR_RESULTS.md)
- [ACQJ-PILOT-03 完整需求集零缺失誤報與注入缺失檢出規程](benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_PROTOCOL.md)
- [ACQJ-PILOT-03 完整需求集零缺失誤報與注入缺失檢出結果](benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_RESULTS.md)
- [ACQJ-PILOT-04 多重／相依缺失、措辭變體與未指定實作細節試點規程](benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_PROTOCOL.md)
- [ACQJ-PILOT-04 多重／相依缺失、措辭變體與未指定實作細節試點結果](benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_RESULTS.md)
- [ACQJ-PILOT-05 領域知識推導的隱含必要要求與非必要陷阱試點規程](benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md)
- [ACQJ-PILOT-05 領域知識推導的隱含必要要求與非必要陷阱試點結果](benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_RESULTS.md)
- [ACQJ-PILOT-06 推導有效性、證據品質與過度推論壓力測試規程](benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_PROTOCOL.md)
- [ACQJ-PILOT-06 推導有效性、證據品質與過度推論壓力測試結果](benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_RESULTS.md)
- [ACQJ-PILOT-07 標準版本演進、規範強度與條件式要求測試規程](benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_PROTOCOL.md)
- [ACQJ-PILOT-07 標準版本演進、規範強度與條件式要求測試結果](benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_RESULTS.md)
- [ACQJ-PILOT-08 範圍衝突、條件敏感性與判定穩定性測試規程](benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_PROTOCOL.md)
- [ACQJ-PILOT-08 範圍衝突、條件敏感性與判定穩定性測試結果](benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_RESULTS.md)
- [ACQJ-PILOT-09 成對反事實與語義不變性測試規程](benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_PROTOCOL.md)
- [ACQJ-PILOT-09 成對反事實與語義不變性測試結果](benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_RESULTS.md)
- [ACQJ-PILOT-10 獨立比較實驗架構與盲評設計規程](benchmarks/ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md)
- [ACQJ-PILOT-10 評估者評分手冊（草案）](benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md)
- [ACQJ-PILOT-10 開發集候選案例盤點](benchmarks/ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md)
- [ACQJ-PILOT-10 一般完整性提示詞比較組（B 組）](benchmarks/ACQJ_PILOT_10_GENERAL_COMPLETION_BASELINE_PROMPT.md)
- [ACQJ-PILOT-10 提示詞條件凍結登錄表（預備版）](benchmarks/ACQJ_PILOT_10_PROMPT_CONDITION_FREEZE_REGISTER.md)
- [ACQJ-PILOT-10 C 組 PEP 主提示詞凍結候選](benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md)
- [ACQJ-PILOT-10 開發集第一批 Task Packet／Scoring Key](benchmarks/development/pilot10/README.md)
- [ACQJ-PILOT-10 Claim Coding Sheet Template](benchmarks/templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md)
- [2026-12-11 PILOT-10 claim unitization／衝突案例 checkpoint](records/2026-12-11_PILOT10_CLAIM_UNITIZATION_AND_CONFLICT_CASES.md)
- [ACQJ Task Packet 模板（被測模型可見）](benchmarks/templates/ACQJ_TASK_PACKET_TEMPLATE.md)
- [ACQJ Scoring Key 模板（僅評估者可見）](benchmarks/templates/ACQJ_SCORING_KEY_TEMPLATE.md)
- [PILOT-02 可執行測試夾具](benchmarks/fixtures/acqj_pilot02/)
- [自動化、程式生成與 AI 系統：概念邊界](research/AUTOMATIC_PROGRAM_GENERATION_VS_AI_SYSTEMS_2026-12-10.md)
- [AI 直接生成與 AI 生成器產物之差異：生成路徑對照研究](research/AI_DIRECT_VS_GENERATOR_MEDIATED_OUTPUT_2026-12-10.md)
- [「差」存在於何處：生成路徑差異的定位與分解](research/WHERE_DIFFERENCE_EXISTS_GENERATION_CHAIN_2026-12-10.md)
- [差異的參照基準、目標與完成判定](research/DIFFERENCE_REFERENCE_TARGET_AND_COMPLETION_CRITERIA_2026-12-10.md)
- [外部研究蒐集：需求發現、AI 開發代理、環境準備與評估者一致性](research/RELATED_WORK_REQUIREMENTS_AGENTS_AND_RELIABILITY_2026-12-10.md)
- [2026-12-10 目標環境與決策交接研究更新紀錄](records/2026-12-10_DECISION_HANDOFF_UPDATE.md)
- [2026-12-10 差異參照基準與目標對齊研究增補紀錄](records/2026-12-10_REFERENCE_CRITERIA_UPDATE.md)
- [GHACT-01 GitHub 人類／AI 協作紀錄追蹤研究](methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md)
- [GHACT 事件級資料登錄表](case_studies/GHACT_EVENT_REGISTER.md)
- [ACQJ-APP-01 應用／遊戲概念擴散與完成覆蓋研究](methodology/APP_GAME_CONCEPT_DIFFUSION_AND_COMPLETION_COVERAGE.md)
- [ACQJ-CCDR-01 完成覆蓋、任務難度與 AI 命中關係研究](methodology/COMPLETION_COVERAGE_DIFFICULTY_RELATIONSHIP.md)
- [CCDR-02 受控實驗方案：要求數量、組合拓撲與整體命中](methodology/CCDR_CONTROLLED_EXPERIMENT_PROTOCOL.md)
- [CCDR-01 ComplexBench 任務級抽樣登錄表](case_studies/CCDR_TASK_SAMPLE_REGISTER.md)
- [2026-12-11 llama.cpp 乾淨 checkout 重建 checkpoint](records/2026-12-11_LLAMA_CPP_FRESH_CHECKOUT_CHECKPOINT.md)
- [2026-12-11 ACQJ 主線恢復與 llama.cpp 紀錄狀態更正](records/2026-12-11_MAINLINE_RETURN_AND_LLAMA_LOG_CORRECTION.md)
- [研究紀錄](records/RESEARCH_LOG.md)
- [案例登錄表](case_studies/CASE_REGISTER.md)
- [ACQJ-STD-01 研究標準審核與重新蒐集規程](methodology/STANDARD_AUDIT_AND_RECOLLECTION_PROTOCOL.md)
- [ACQJ-STD-02 第一輪重新蒐集標準 v0.2.0（內部試編碼凍結版）](methodology/ACQJ_STANDARD_V0_2_FREEZE_AND_PILOT.md)
- [ACQJ-R01 第一輪重新蒐集登錄表](research/ACQJ_RECOLLECTION_ROUND_01_REGISTER.md)
- [完成定義總登錄表](research/COMPLETION_DEFINITION_REGISTER.md)
- [Benchmark 規劃](benchmarks/README.md)

## 本機推論實驗環境

- [llama.cpp 本機 Vulkan 實驗環境與狀態](experiments/llama.cpp/README.md)
- [重裝系統／換電腦重建指南](experiments/llama.cpp/REBUILD.md)
- [可重現性清單、模型雜湊及工具鏈鎖定](experiments/llama.cpp/experiments/reproducibility-manifest-2026-12-10.md)
- [工具呼叫往返測試證據](experiments/llama.cpp/experiments/tool-call-roundtrip-evidence-2026-12-10.md)
- [2026-12-10 實驗環境保存紀錄](records/2026-12-10_LLAMA_CPP_REPRODUCIBILITY.md)

## 目前研究工作階段

目前先執行 R0「研究原始意圖與執行基準校準」，避免助手的整理方式或既有研究文件結構無意間取代研究者原意。R0 包含研究主線盤點、原始意圖事件表、研究方案與實際執行狀態核對，以及差距案例試編碼。詳見 [R0-01 研究原始意圖與執行基準](research/R0_INTENT_AND_EXECUTION_BASELINE.md)。

既有第一個正式調查階段仍為「完成定義盤點與缺失分析」：蒐集正式、操作性、隱含、情境／個人及 AI 特有的完成定義；分開追蹤定義成熟度與實際任務進度；分析定義缺失；再評估覆蓋度、判定難度、可操作性、可解釋性、易懂性、可驗證性等指標。R0 是跨主線的研究治理與追溯工作，不取代這項調查。

## 初始限制

本庫是研究起點，不是已證實的缺陷理論或已驗證的評分標準。分類、假設與方法都可能因實驗而修訂。

| 階段 | 狀態 |
|---|---|
| 問題提出與定位 | 初稿已建立；研究用途不預設，工作性定位待持續覆核 |
| 核心概念與邊界 | 待反例檢查 |
| 研究原始意圖與執行基準（R0） | 第一輪主線盤點、意圖事件表、核心文件狀態交叉核對及七組差距案例群（另含一項陰性對照）試編碼已完成；完整歷史抽取與全庫逐筆稽核未完成 |
| 領域評估方法 | 待研究 |
| 案例蒐集 | 定義來源與外部案例持續探索性擴充；尚未形成代表性樣本或領域飽和證據 |
| 實驗與基準測試 | CCDR-02 僅完成方案草案；自有模型實驗未開始 |
| 跨模型、跨領域驗證 | 未開始 |
| 研究結論 | 尚無 |

重大概念與評估規則變更必須記錄原因、影響及舊結果是否重算。不得把計畫文件建立、資料蒐集或 AI 自述視為研究問題已完成。
