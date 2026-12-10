# AI 完成性與成果品質判定研究

**英文名稱：** AI Completion & Quality Judgment Research  
**研究代號：** ACQJ  
**狀態：** 問題探索與研究框架建立中  
**版本：** 0.1.0

## 研究目的

研究 AI 能否正確理解真正目標、建立適當品質標準、產生符合目的的成果，並可靠判斷成果是否完成。

> AI 所宣告的完成，是否等同於使用者真正需要的目標已達成，而且成果品質足以支持這項宣告？

## 核心問題

1. AI 是否理解原始目標，而非自行簡化或替換？
2. AI 是否掌握領域品質標準，並辨識標準尚未建立的部分？
3. AI 能否區分產出、功能可用、規格符合、品質達標與整體目的實現？
4. AI 能否識別能力不足、證據不足、未知與不可判定？
5. AI 能否發現局部成果衝突及其整體影響？
6. AI 自我評估與獨立評估、使用者評估及實際結果有多大差距？

## 研究原則

- 目的優先：不得把原始目標偷換成較容易完成的任務。
- 證據優先：完成狀態由可追溯證據支持，不由執行者宣告。
- 領域差異：不假設美術、研究、交互、軟體可共用同一套品質尺度。
- 未知保留：證據不足時允許「尚不可判定」。
- 可反駁：每項主張列出反例、替代解釋與推翻條件。
- 分離角色：產出者不得成為唯一驗收者。
- 不預設成因：不先假設問題一定來自模型規模、推理、訓練、工具或上下文。
- 可重現：保存任務版本、模型與工具資訊、原始產物及評估依據。

## 研究範圍

初始領域：軟體與系統工程、視覺美術與設計、交互與使用者體驗、科學研究與實驗、跨領域整合。

初始案例來源：
- Mainspace：系統設計、繪圖系統、Graph Text、桌面交互及 Demo。
- Unified-AI-Project / Angela：模型、記憶、研究假設、實驗及整合。
- 外部公開案例：作為對照，記錄來源與版本。

案例來源不等於研究結論；不得以單一專案直接推論所有 AI。

## 文件導覽

- [問題定義](research/PROBLEM_DEFINITION.md)
- [完成性分類](research/COMPLETION_TAXONOMY.md)
- [品質判斷框架](research/QUALITY_JUDGMENT.md)
- [領域差異](research/DOMAIN_DIFFERENCES.md)
- [研究問題與假設](research/RESEARCH_QUESTIONS.md)
- [評估方法](methodology/EVALUATION_METHODS.md)
- [CCSH-01 完成覆蓋形態假說與操作化草案](methodology/COMPLETION_COVERAGE_SHAPE_HYPOTHESIS.md)
- [CIGH-01 完成意圖落差假說與縱向專案案例操作化](methodology/COMPLETION_INTENT_GAP_HYPOTHESIS.md)
- [CIGH-01 相關研究與外部證據登錄表](research/CIGH_RELATED_WORK_REGISTER.md)
- [CIGH-01 縱向案例事件登錄表](case_studies/CIGH_EVENT_REGISTER.md)
- [CCSH-TODO-REQ-01 待辦清單 Demo 要求圖](benchmarks/CCSH_TODO_DEMO_REQUIREMENT_MAP.md)
- [CCSH-REQ-AUDIT-01 要求圖內部審查清單](benchmarks/CCSH_REQUIREMENT_REVIEW_CHECKLIST.md)
- [CCSH-TODO-DEMO-ACCEPTANCE-01 驗收操作程序候選稿](benchmarks/CCSH_TODO_DEMO_ACCEPTANCE_PROTOCOL.md)
- [CCSH-RESULT-RECORD-01 單一候選成果評估紀錄模板](benchmarks/CCSH_RESULT_RECORD_TEMPLATE.md)
- [證據要求](methodology/EVIDENCE_REQUIREMENTS.md)
- [實驗規程](methodology/EXPERIMENT_PROTOCOL.md)
- [EOD-01 三種分布受控試驗設計](methodology/EXPOSURE_LEARNING_OPERATIONAL_DISTRIBUTION_EXPERIMENT.md)
- [GHACT-01 GitHub 人類／AI 協作紀錄追蹤研究](methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md)
- [GHACT 事件級資料登錄表](case_studies/GHACT_EVENT_REGISTER.md)
- [ACQJ-APP-01 應用／遊戲概念擴散與完成覆蓋研究](methodology/APP_GAME_CONCEPT_DIFFUSION_AND_COMPLETION_COVERAGE.md)
- [ACQJ-CCDR-01 完成覆蓋、任務難度與 AI 命中關係研究](methodology/COMPLETION_COVERAGE_DIFFICULTY_RELATIONSHIP.md)
- [CCDR-02 受控實驗方案：要求數量、組合拓撲與整體命中](methodology/CCDR_CONTROLLED_EXPERIMENT_PROTOCOL.md)
- [CCDR-01 ComplexBench 任務級抽樣登錄表](case_studies/CCDR_TASK_SAMPLE_REGISTER.md)
- [研究紀錄](records/RESEARCH_LOG.md)
- [案例登錄表](case_studies/CASE_REGISTER.md)
- [ACQJ-STD-01 研究標準審核與重新蒐集規程](methodology/STANDARD_AUDIT_AND_RECOLLECTION_PROTOCOL.md)
- [ACQJ-STD-02 第一輪重新蒐集標準 v0.2.0（內部試編碼凍結版）](methodology/ACQJ_STANDARD_V0_2_FREEZE_AND_PILOT.md)
- [ACQJ-R01 第一輪重新蒐集登錄表](research/ACQJ_RECOLLECTION_ROUND_01_REGISTER.md)
- [完成定義總登錄表](research/COMPLETION_DEFINITION_REGISTER.md)
- [Benchmark 規劃](benchmarks/README.md)

## 目前研究工作階段

第一個正式調查階段為「完成定義盤點與缺失分析」：蒐集正式、操作性、隱含、情境／個人及 AI 特有的完成定義；分開追蹤定義成熟度與實際任務進度；分析定義缺失；再評估覆蓋度、判定難度、可操作性、可解釋性、易懂性、可驗證性等指標。詳見[完成定義總登錄表](research/COMPLETION_DEFINITION_REGISTER.md)。ACQJ-STD-02 v0.2.0 已完成內部單人試編碼並凍結，第一輪探索性重新蒐集已啟動。已建立跨領域完成定義總登錄表，涵蓋軟體／系統、專案管理、UX／無障礙、設計／建築、研究／資料、AI Agent、維運、自由藝術創作、文化資產保存及時間型／互動藝術。近期新增 ART-001–ART-004 與 RES-001–RES-004，分別涉及藝術創作、作品迭代／再啟動、研究報告、出版後更正／撤稿及獨立重現；來源數不等於獨立定義數，且部分是相鄰流程或案例，不可都視為正式完成定義。尚未完成外部專家審查與雙人編碼一致性檢驗，因此目前只允許報探索性描述，不得宣稱代表性或跨領域排名。詳見 ACQJ-STD-02 與第一輪登錄表。

## 初始限制

本庫是研究起點，不是已證實的缺陷理論或已驗證的評分標準。分類、假設與方法都可能因實驗而修訂。

| 階段 | 狀態 |
|---|---|
| 問題提出與定位 | 初稿已建立 |
| 核心概念與邊界 | 待反例檢查 |
| 領域評估方法 | 待研究 |
| 案例蒐集 | 定義來源與外部案例持續探索性擴充；尚未形成代表性樣本或領域飽和證據 |
| 實驗與基準測試 | 未開始 |
| 跨模型、跨領域驗證 | 未開始 |
| 研究結論 | 尚無 |

重大概念與評估規則變更必須記錄原因、影響及舊結果是否重算。不得無痕修改既有實驗標準。
