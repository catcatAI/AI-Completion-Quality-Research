# 研究庫文件地圖（Document Map）

> 本頁是完整導覽索引，不是研究結論。文件是否「存在」與其內容是否已驗證是兩回事；請一併查看每項的類型與狀態。

## 文件治理入口

- [文件中繼資料標準（候選）](DOCUMENTATION_METADATA_STANDARD.md) — 各類文件的 metadata、可見性及不可變規則。
- [2026-12-11 文件結構稽核](DOCUMENTATION_AUDIT_2026-12-11.md) — 連結、標題、文件長度及維護風險盤點。

## 如何閱讀標籤

| 主類（導覽欄位） | 識別色 | 含義 |
|---|---|---|
| 研究核心 | 🟦 藍 | 問題、定義、研究問題、理論與研究發現 |
| 方法與規程 | 🟩 綠 | 研究設計、操作定義、評估、實驗與治理程序 |
| 案例與資料 | 🟨 黃 | 原始案例、事件登錄、資料樣本、Task Packet |
| 基準與測試 | 🟧 橘 | Benchmark、試點、測試集、評分手冊、測試工具 |
| 提示詞與工具 | 🟪 紫 | 可執行提示詞、程式、工具鏈與操作指南 |
| 紀錄與決策 | ⬜ 灰 | 時間線、變更、checkpoint、研究日誌 |
| 延後支線 | 🟫 棕 | 已記錄但暫不阻擋主線的研究方向 |

副類標籤表示文件用途，例如「定義登錄表」「研究設計」「試點結果」「提示詞執行包」「原始輸出」「評分手冊」。狀態標籤表示證據成熟度，不是品質評分。

### 狀態詞彙

- **Active**：目前正在推進。
- **Draft**：草案，內容仍可能修訂。
- **Exploratory**：探索性資料或觀察，不能外推為普遍結論。
- **Candidate**：候選方案，尚未完成必要審查／驗證。
- **Verified (limited)**：在明確限定環境與範圍內已驗證，不代表普遍有效。
- **Deferred**：已記錄，暫不納入主線驗收。
- **Historical**：歷史紀錄，保留當時狀態；若有後續更正，應連同更正紀錄閱讀。

## 最短閱讀路徑

如果第一次進入研究庫，建議依序：

1. [研究主頁](README.md) — 研究定位、範圍與目前工作階段。
2. [研究整體整理與研究意圖縱向稽核](research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md) — 先理解唯一核心完成差、各工作流定位及研究成熟度。
3. [研究原始意圖與執行基準（R0）](research/R0_INTENT_AND_EXECUTION_BASELINE.md) — 了解研究者原意、研究主線及執行狀態。
3. [問題定義](research/PROBLEM_DEFINITION.md) — 研究問題的工作性定義。
4. [完成差核心模型](research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md) 與 [品質判斷框架](research/QUALITY_JUDGMENT.md) — 以 T↔A 為唯一結果核心；舊 [完成性分類](research/COMPLETION_TAXONOMY.md) 保留為歷史候選，不是目前研究終點。
5. [評估方法](methodology/EVALUATION_METHODS.md) 與 [證據要求](methodology/EVIDENCE_REQUIREMENTS.md) — 如何避免把宣告當成證據。
6. [PILOT-10 開發集索引](benchmarks/development/pilot10/README.md) — 當前受控比較的資料與流程入口。
7. [研究紀錄](records/RESEARCH_LOG.md) — 歷史執行紀錄；閱讀時須同時核對後續 correction/checkpoint。

## 🟦 研究核心（Research）

| [完成差（Completion Gap）核心研究模型](research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md) | 核心研究模型 | Candidate | 以 T↔A 作唯一結果核心；I／J 只作過程診斷與判定分析 |
| [完成差收斂與可檢驗命題](research/COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md) | 核心研究綜合 | Candidate | 將完成差收斂為 T↔A；以目標轉譯、執行實現、判定失真三段解釋差距並提出反例命題 |
| [完成差跨領域重新映射試點](research/COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md) | 跨領域試編碼 | Exploratory | 以共同 T↔A 核心重新映射領域來源；G1／G2／G3 只作診斷，非完成類型 |

本目錄索引：[research/README.md](research/README.md)。

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [問題定義](research/PROBLEM_DEFINITION.md) | 核心定義 | Draft | 研究問題與邊界 |
| [完成性分類](research/COMPLETION_TAXONOMY.md) | 概念分類 | Draft | 完成相關概念的分類 |
| [品質判斷框架](research/QUALITY_JUDGMENT.md) | 概念框架 | Draft | 品質判斷面向 |
| [領域差異](research/DOMAIN_DIFFERENCES.md) | 領域比較 | Draft | 不同領域不可直接共用同一品質尺度 |
| [研究問題與假設](research/RESEARCH_QUESTIONS.md) | 研究問題 | Draft | 研究問題、假設與待驗證方向 |
| [完成定義總登錄表索引](research/COMPLETION_DEFINITION_REGISTER_INDEX.md) | 定義索引 | Active | 第一輪來源及第二輪新增來源的行號／章節定位 |
| [完成定義總登錄表](research/COMPLETION_DEFINITION_REGISTER.md) | 定義資料庫 | Exploratory | 第一輪 12 筆來源及第二輪新增 5 筆來源；非完整普查 |
| [跨領域完成定義第二輪蒐集與主線綜合分析](research/CROSS_DOMAIN_COMPLETION_DEFINITION_SYNTHESIS_2026-12-11.md) | 跨領域研究分析 | Exploratory | 建築、教育、醫療、AI lifecycle 新來源；候選完成主張模型與主線下一步 |
| [完成主張分類架構第一輪試編碼](research/COMPLETION_CLAIM_SCHEMA_PILOT_2026-12-11.md) | 概念操作化試編碼 | Exploratory | 16 筆來源作者側編碼；提出來源層／完成主張層兩層模型，非獨立一致性證據 |
| [AI／Agent 完成判定定義比較](research/AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md) | AI／Agent claim-level 比較 | Exploratory | SWE-bench、OSWorld、WebArena、METR、OpenAI eval；含 evaluator 有效性限制 |
| [文本空間表示與 UI 自我檢查探索性試點](research/TEXTUAL_SPATIAL_UI_SELF_REVIEW_EXPLORATORY_PILOT_2026-12-18.md) | UI 自我檢查試點 | Exploratory | 記錄文本空間表示、一項任務中的多輪自行發現與修正示範及驗證限制 |
| [UI 自我檢查三種表示方案對照試點](research/TEXTUAL_SPATIAL_UI_THREE_WAY_COMPARISON_PILOT_2026-12-18.md) | UI 自我檢查比較 | Exploratory | 同一任務比較傳統程式碼、幾何布局規格、TSR for UI；單案例作者側試點 |
| [TSR for UI 的可視化性：第二項研究假設與測量方案](research/TSR_UI_VISUAL_READABILITY_HYPOTHESIS_2026-12-18.md) | UI 可讀性假設 | Hypothesis | 將近似簡略圖片的直接畫面理解列為獨立研究面向；尚無獨立測量結果 |
| [TSR for UI：圖片回譯、直接迭代與實作驗收閉環](research/TSR_UI_IMAGE_ROUNDTRIP_AND_ITERATION_LOOP_2026-12-18.md) | UI 圖片回譯／迭代假設 | Hypothesis | 圖片→TSR、TSR 直接迭代、實作截圖回譯與分階段驗證；尚無獨立實驗結果 |
| [UI 三表示互通：TSR ⇋ 幾何布局規格 ⇋ 傳統實作](research/UI_TRI_REPRESENTATION_INTEROPERABILITY_2026-12-18.md) | UI 三表示互通架構 | Draft | 定義三表示職責、六條轉換邊、資訊損失紀錄與 H8–H11 實驗路線 |
| [三表示互通 E0 桌上型演練：聊天附件面板](research/UI_TRI_REPRESENTATION_E0_TABLETOP_PILOT_2026-12-18.md) | UI 三表示互通試點 | Exploratory | 一個簡化案例的作者側轉換演練；非獨立評估、非真實渲染測試 |
| [三表示互通 E0-02：桌面系統列、禁用按鈕與附件來源保留](research/UI_TRI_REPRESENTATION_E0_02_CROSS_CHECK_PILOT_2026-12-18.md) | UI 三表示交叉檢查試點 | Exploratory | 第二個作者側案例，分析遮擋、命中區、disabled 狀態及資料副作用；非盲測／非真實渲染 |
| [E1-01～E1-06：桌面資料夾拖入聊天視窗的六方向轉換演練](research/UI_TRI_REPRESENTATION_E1_SIX_DIRECTION_CONVERSION_PILOT_2026-12-18.md) | UI 三表示六方向轉換試點 | Exploratory | 六條轉換的作者側手工演練，記錄資訊保留、推定與損失；非盲測／非可執行 UI 驗收 |\n| [UI 自我檢查三種表示方案第二階段受控比較規程](research/TEXTUAL_SPATIAL_UI_CONTROLLED_COMPARISON_PROTOCOL_2026-12-18.md) | UI 自我檢查實驗規程 | Draft | 20 案例、A／B／C 等價輸入、盲化、評分與實際渲染驗收；尚未執行 |
| [E2-01：TSR → 幾何布局規格 → TSR 往返保真試點](research/UI_TRI_REPRESENTATION_E2_01_TSR_GEOMETRY_ROUNDTRIP_PILOT_2026-12-18.md) | UI 三表示往返試點 | Exploratory | 固定格位 TSR 的手工結構往返與自由空白歧義分析；非盲測／非自動解析器／非真實渲染驗收 |
| [E2-01c：TSR 固定格位解析失敗模式試點](research/UI_TRI_REPRESENTATION_E2_01C_TSR_PARSER_FAILURE_MODES_2026-12-18.md) | UI 三表示解析失敗模式 | Exploratory | 九類對抗案例與 Parser 驗收要求；尚未執行真實解析器或獨立盲測 |
| [E2-01d：TSR-F0 最小解析器原型與測試結果](research/UI_TRI_REPRESENTATION_E2_01D_MINIMAL_PARSER_IMPLEMENTATION_2026-12-18.md) | UI 三表示最小解析器 | Prototype | TSR-F0 最小子集 Parser／Renderer；12 項單元測試通過，限制與未驗證範圍已記錄 |\n| [E2-01d-2：TSR-F0 Parser／Renderer 對抗性程式碼審查](research/UI_TRI_REPRESENTATION_E2_01D2_ADVERSARIAL_CODE_AUDIT_2026-12-18.md) | UI 三表示對抗性審查 | Exploratory | 隔離重跑 12 項測試並記錄可重現的契約不一致／資訊損失；非第三方獨立審查 |
| [U01–U03 UI 自我檢查流程演練材料](benchmarks/development/ui-self-review/README.md) | UI 自我檢查開發案例 | Development / Pending audit | 三案例九份 A／B／C 輸入；尚未完成獨立等價審查、盲化封存與渲染驗收 |
| [多主張來源拆分試點](research/MULTI_CLAIM_SOURCE_DECOMPOSITION_PILOT_2026-12-11.md) | Claim-level 拆分試點 | Exploratory | NASA V&V、PM²、ART-001、MED-002 拆成 10 個主張單位；作者側分析，非獨立編碼 |
| [ACQJ-R01 第一輪重新蒐集索引](research/ACQJ_RECOLLECTION_ROUND_01_REGISTER_INDEX.md) | 來源索引 | Active | 20 個來源項目的行號定位 |
| [ACQJ-R01 第一輪重新蒐集登錄表](research/ACQJ_RECOLLECTION_ROUND_01_REGISTER.md) | 來源登錄 | Exploratory | 第一輪探索性來源蒐集；非代表性普查 |
| [R0 研究原始意圖與執行基準](research/R0_INTENT_AND_EXECUTION_BASELINE.md) | 研究治理／主線盤點 | Active | 防止助手整理取代研究者原意 |
| [CIGH 相關研究登錄表](research/CIGH_RELATED_WORK_REGISTER.md) | 文獻登錄 | Exploratory | 完成意圖落差相關研究 |
| [R0-01C 主張－來源－證據抽查矩陣](research/CLAIM_EVIDENCE_AUDIT_R0_01C.md) | 證據稽核 | Exploratory | 抽查研究主張是否有來源與證據 |
| [提示詞、Agent 工作流與完成性方案比較](research/PROMPT_AGENT_WORKFLOW_AND_COMPLETION_PACK_LANDSCAPE_2026-12-10.md) | 相關工作比較 | Exploratory | 比較既有提示詞、Agent 與完成性方案 |
| [完成治理與 Outcome Alignment 深入比較](research/COMPLETION_GOVERNANCE_AND_OUTCOME_ALIGNMENT_DEEP_COMPARISON_2026-12-10.md) | 相關工作比較 | Exploratory | 第二輪治理與目標對齊比較 |
| [需求發現、開發代理、環境準備與評估者一致性](research/RELATED_WORK_REQUIREMENTS_AGENTS_AND_RELIABILITY_2026-12-10.md) | 外部研究整理 | Exploratory | 需求工程、Agent 與評估可靠性來源 |
| [未表達要求的四種來源](research/UNEXPRESSED_REQUIREMENTS_FOUR_SOURCE_TYPES_2026-12-10.md) | 概念分析 | Draft | 未表達必要要求的來源與處理 |
| [面向人類使用的交付物與 UI 完成層級](research/HUMAN_FACING_DELIVERABLE_INTERFACE_REQUIREMENTS_2026-12-10.md) | 交付／介面研究 | Draft | 交付形式、使用者與介面必要性 |
| [自動化程式生成與 AI 系統的概念邊界](research/AUTOMATIC_PROGRAM_GENERATION_VS_AI_SYSTEMS_2026-12-10.md) | 概念邊界 | Draft | 生成器、生成物、執行期系統的區分 |
| [AI 直接生成與生成器中介產物差異](research/AI_DIRECT_VS_GENERATOR_MEDIATED_OUTPUT_2026-12-10.md) | 生成路徑比較 | Exploratory | 直接生成、生成器與混合路徑 |
| [「差」存在於何處：生成鏈差異定位](research/WHERE_DIFFERENCE_EXISTS_GENERATION_CHAIN_2026-12-10.md) | 概念分析 | Draft | 表示、行為、目標及品質差異 |
| [差異的參照基準、目標與完成判定](research/DIFFERENCE_REFERENCE_TARGET_AND_COMPLETION_CRITERIA_2026-12-10.md) | 判定概念 | Draft | 比較對象、基準、準則、目標與證據 |
| [PEP Human Capability Transfer](research/PEP_HUMAN_CAPABILITY_TRANSFER_DEFERRED_2026-12-10.md) | 能力轉移支線 | Deferred | PEP 對使用者能力學習的可能影響；不阻擋主線 |
| [從 Skills／Connectors 到持續狀態的 AI 系統：跨專案架構構想](research/AI_SYSTEM_EXTERNALIZATION_AND_PERSISTENT_STATE_ARCHITECTURE_NOTE_2026-12-14.md) | 跨專案架構構想 | Exploratory / Discussion-only | 外部化能力、持續狀態、證據閉環與可遷移 AI 個體；非 ACQJ 主線、非已驗證架構 |

## 🟩 方法與規程（Methodology）

本目錄索引：[methodology/README.md](methodology/README.md)。

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [評估方法](methodology/EVALUATION_METHODS.md) | 評估方法 | Draft | 評估設計與方法選擇 |
| [證據要求](methodology/EVIDENCE_REQUIREMENTS.md) | 證據規範 | Draft | 主張需要什麼證據 |
| [實驗規程](methodology/EXPERIMENT_PROTOCOL.md) | 實驗治理 | Draft | 實驗基本程序 |
| [標準審核與重新蒐集規程](methodology/STANDARD_AUDIT_AND_RECOLLECTION_PROTOCOL.md) | 標準治理 | Active | 標準審核、修訂與重新蒐集 |
| [ACQJ Standard v0.2 凍結與試編碼](methodology/ACQJ_STANDARD_V0_2_FREEZE_AND_PILOT.md) | 編碼標準 | Candidate | 內部試編碼凍結版本；尚非外部驗證標準 |
| [CCSH 完成覆蓋形態假說](methodology/COMPLETION_COVERAGE_SHAPE_HYPOTHESIS.md) | 假說／操作化 | Candidate | 覆蓋形態的候選構念 |
| [CIGH 完成意圖落差假說](methodology/COMPLETION_INTENT_GAP_HYPOTHESIS.md) | 假說／案例方法 | Candidate | 意圖與交付差距的縱向分析 |
| [CCDR 完成覆蓋與任務難度關係](methodology/COMPLETION_COVERAGE_DIFFICULTY_RELATIONSHIP.md) | 研究模型 | Candidate | 覆蓋、難度與命中關係 |
| [CCDR 受控實驗規程](methodology/CCDR_CONTROLLED_EXPERIMENT_PROTOCOL.md) | 實驗設計 | Draft | 要求數量、組合拓撲與整體命中 |
| [CCET 計算機未知缺失試驗](methodology/CCET_CALCULATOR_UNKNOWN_OMISSION_PROTOCOL.md) | 試驗規程 | Candidate | 未知缺失發現及覆蓋問題 |
| [EOD 三種分布受控試驗](methodology/EXPOSURE_LEARNING_OPERATIONAL_DISTRIBUTION_EXPERIMENT.md) | 實驗設計 | Draft | 人類曝光、模型學習與部署操作分布 |
| [TEIA／HADH 目標環境與決策交接](methodology/TEIA_HADH_DECISION_HANDOFF.md) | 操作化框架 | Candidate | 環境意圖對齊與人機決策交接 |
| [GitHub 人類／AI 協作追蹤研究](methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md) | 觀察研究 | Exploratory | 可觀察協作事件與完成狀態 |
| [應用／遊戲概念擴散與完成覆蓋](methodology/APP_GAME_CONCEPT_DIFFUSION_AND_COMPLETION_COVERAGE.md) | 語料／基準研究 | Exploratory | 概念擴散與成果覆蓋差異 |

## 🟨 案例與資料（Case Studies）

本目錄索引：[case_studies/README.md](case_studies/README.md)。

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [案例總登錄表](case_studies/CASE_REGISTER.md) | 案例索引 | Active | 研究案例來源與狀態 |
| [R0 原始意圖事件登錄表](case_studies/R0_INTENT_EVENT_REGISTER.md) | 意圖事件資料 | Exploratory | 原始意圖、修訂與助手推論的追溯 |
| [CIGH 事件登錄表](case_studies/CIGH_EVENT_REGISTER.md) | 縱向事件資料 | Exploratory | 意圖落差事件 |
| [CCDR 任務樣本登錄表](case_studies/CCDR_TASK_SAMPLE_REGISTER.md) | 任務樣本 | Exploratory | ComplexBench 等任務樣本 |
| [CCET 要求級事件登錄表模板](case_studies/CCET_REQUIREMENT_EVENT_REGISTER_TEMPLATE.md) | 資料模板 | Draft | 未知缺失試驗的事件資料 |
| [GHACT 事件登錄表](case_studies/GHACT_EVENT_REGISTER.md) | 協作事件資料 | Exploratory | GitHub 人類／AI 協作事件 |

## 🟧 基準與測試（Benchmarks）

### 基準治理與通用工具

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [Benchmark 規劃](benchmarks/README.md) | 基準治理 | Draft | 正式 Benchmark 的啟動門檻與禁止事項 |
| [CCSH Demo 要求圖](benchmarks/CCSH_TODO_DEMO_REQUIREMENT_MAP.md) | 要求圖 | Candidate | Demo 需求映射 |
| [CCSH 要求圖審查清單](benchmarks/CCSH_REQUIREMENT_REVIEW_CHECKLIST.md) | 審查清單 | Candidate | 要求圖內部檢查 |
| [CCSH Demo 驗收程序](benchmarks/CCSH_TODO_DEMO_ACCEPTANCE_PROTOCOL.md) | 驗收規程 | Candidate | 候選成果驗收方式 |
| [CCSH 成果紀錄模板](benchmarks/CCSH_RESULT_RECORD_TEMPLATE.md) | 資料模板 | Draft | 單一候選成果紀錄 |
| [計算機交付介面對齊規程](benchmarks/CALCULATOR_DELIVERY_INTERFACE_ALIGNMENT_PROTOCOL.md) | 任務規程 | Exploratory | 計算機交付形式與介面推導 |

### PILOT-01 至 PILOT-09：探索性試點

| 試點 | 規程 | 結果 | 狀態 |
|---|---|---|---|
| PILOT-01 計算機目標／規格對齊 | [規程](benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_PREREGISTRATION.md) | [結果](benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_RESULTS.md) | Exploratory；有歷史評分勘誤 |
| PILOT-01B 負向對照與 Oracle | [規程](benchmarks/ACQJ_PILOT_01B_NEGATIVE_CONTROLS_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_01B_NEGATIVE_CONTROLS_RESULTS.md) | Exploratory |
| PILOT-02 直接生成 vs 生成器生成 | — | [結果](benchmarks/ACQJ_PILOT_02_DIRECT_VS_GENERATOR_CALCULATOR_RESULTS.md) | Exploratory |
| PILOT-03 完整需求與缺失注入 | [規程](benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_RESULTS.md) | Exploratory |
| PILOT-04 多重／相依缺失 | [規程](benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_RESULTS.md) | Exploratory |
| PILOT-05 領域推導與非必要陷阱 | [規程](benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_RESULTS.md) | Exploratory |
| PILOT-06 推導有效性與證據品質 | [規程](benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_RESULTS.md) | Exploratory |
| PILOT-07 標準版本與規範強度 | [規程](benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_RESULTS.md) | Exploratory |
| PILOT-08 範圍衝突與條件敏感性 | [規程](benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_RESULTS.md) | Exploratory |
| PILOT-09 反事實與語義不變性 | [規程](benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_PROTOCOL.md) | [結果](benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_RESULTS.md) | Exploratory |

### PILOT-10：當前主線比較準備

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [PILOT-10 獨立審查交接包](benchmarks/ACQJ_PILOT_10_INDEPENDENT_REVIEW_PACKET.md) | 審查材料 | Review-ready / pending review | 集中提供 A/B/C 提示詞、評分手冊及 10 個開發案例的版本識別與獨立審查問題 |
| [PILOT-10 Task Packet 洩漏與共同邊界稽核](benchmarks/development/pilot10/TASK_PACKET_LEAKAGE_AND_COMMON_ENVELOPE_AUDIT_2026-12-11.md) | 公平性稽核 | Exploratory / author-side | 十份 Task Packet 的共同執行邊界及 evaluator metadata 洩漏結構檢查 |

[開發候選處置與早期試點規程可用性稽核](benchmarks/development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md) — 16 個候選的第一輪處置，以及五份早期原始規程的歷史 commit 核驗與初次 404 判斷更正。

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [PILOT-10 獨立比較設計規程](benchmarks/ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md) | 實驗設計 | Active / Draft | A 裸模型、B 一般完整性提示詞、C PEP 的比較設計 |
| [PILOT-10 評估者評分手冊](benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md) | 評分手冊 | Draft | CCU／MCU、匹配、重複計數與證據編碼 |
| [PILOT-10 開發案例盤點](benchmarks/ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md) | 案例盤點 | Active / Exploratory | 開發案例來源、packetization 與版本狀態 |
| [PILOT-10 B 組一般完整性提示詞](benchmarks/ACQJ_PILOT_10_GENERAL_COMPLETION_BASELINE_PROMPT.md) | 比較組提示詞 | Candidate | B 組候選提示詞 |
| [PILOT-10 提示詞凍結登錄表](benchmarks/ACQJ_PILOT_10_PROMPT_CONDITION_FREEZE_REGISTER.md) | 版本登錄 | Candidate | A/B/C 組提示詞版本與雜湊 |
| [PILOT-10 開發集索引](benchmarks/development/pilot10/README.md) | 開發資料導覽 | Active | Task Packet、Scoring Key、流程檢查與待辦 |
| [PILOT-10 Claim Coding Sheet](benchmarks/templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md) | 評分模板 | Draft | 評估者逐項編碼 |
| [PILOT-10 十份 Scoring Key 原子性審查](benchmarks/development/pilot10/SCORING_KEY_ATOMICITY_AUDIT_2026-12-11.md) | 金標準稽核 | Exploratory | CCU 原子性、負向控制及 criterion type 審查 |
| [PILOT-10 Task Packet 模板](benchmarks/templates/ACQJ_TASK_PACKET_TEMPLATE.md) | 被測輸入模板 | Draft | 被測模型可見 |
| [PILOT-10 Scoring Key 模板](benchmarks/templates/ACQJ_SCORING_KEY_TEMPLATE.md) | 評估者模板 | Draft | 不得提供給被測模型 |
| [C 組 PEP 凍結候選](benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md) | 實驗提示詞 | Candidate | 內容雜湊已記錄；獨立審查／正式凍結未完成 |
| [B 組提示詞凍結候選](benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md) | 實驗提示詞 | Candidate | 獨立審查未完成 |
| [PILOT-10 執行工具](benchmarks/tools/pilot10_run_harness.py) | 執行程式 | Draft | A/B/C 執行、隨機化與原始資料保存 |
| [PILOT-10 凍結執行器驗收清單](benchmarks/development/pilot10/FROZEN_RUNNER_ACCEPTANCE_CHECKLIST_2026-12-11.md) | 執行管線驗收規格 | Draft | runner 0.3-draft 的隨機化、證據保存、失敗復原、盲化保管及 FR-01–FR-15 測試要求；尚未實作／通過 |
| [PILOT-10 平衡隨機化排程器](benchmarks/tools/pilot10_schedule.py) | 隨機化工具 | Verified (limited) | 預先產生六種 A/B/C 排列、穩定 block ID、獨立 sampling seed 與排程雜湊；10 項工具單元測試通過 |
| [PILOT-10 排程器單元測試](benchmarks/tools/tests/test_pilot10_schedule.py) | 自動測試 | Test | 排程器穩定性、平衡度、雜湊與 seed 權限測試；CI 10/10 通過 |
| [PILOT-10 排程器 CI 測試報告](benchmarks/development/pilot10/SCHEDULE_UTILITY_CI_TEST_REPORT_2026-12-11.md) | 測試報告 | Evidence | 記錄 GitHub Actions run 48662221154、環境、測試結果及證據限制 |
| [PILOT-10 排程器與 preflight CI workflow](.github/workflows/pilot10-schedule-tests.yml) | CI 設定 | Automation | main 分支更新時執行工具語法編譯及完整 unittest |
| [PILOT-10 runner 0.4 preflight](benchmarks/tools/pilot10_runner_v04.py) | 執行前驗證工具 | Verified (limited) | 排程、block 集合、凍結 metadata、提示詞／Task Packet hash 與輸入組裝雜湊檢查；不執行模型 |
| [PILOT-10 runner 0.4 preflight tests](benchmarks/tools/tests/test_pilot10_runner_v04.py) | 自動測試 | Test | 單元及端到端 fixture tests；與排程器合計 CI 20/20 通過 |
| [PILOT-10 runner 0.4 preflight contract](benchmarks/tools/PILOT10_RUNNER_V04_PREFLIGHT.md) | 工具規格 | Draft | frozen config 欄位、使用方式及未實作項目 |
| [PILOT-10 runner 0.4 CI report](benchmarks/development/pilot10/RUNNER_V04_PREFLIGHT_CI_REPORT_2026-12-11.md) | 測試證據 | Evidence | CI run 48667575587；只證明 preflight 測試範圍，不代表正式 runner 就緒 |
| [PILOT-10 Pipeline Smoke Run Index](benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md) | 執行批次索引 | Exploratory | 11 個 smoke blocks 的狀態、輸出與 manifest 導覽 |
| [PILOT-10 完整流程試跑歷史紀錄](benchmarks/development/pilot10/pipeline-smoke/2026-12-11.md) | 長篇執行紀錄 | Historical | 詳細診斷與歷史輸出；先看 Run Index 再閱讀 |
| [PILOT-10 主張單位化與衝突案例 checkpoint](records/2026-12-11_PILOT10_CLAIM_UNITIZATION_AND_CONFLICT_CASES.md) | 決策／變更紀錄 | Historical | CCU/MCU、案例來源、共同指示修正 |

> PILOT-10 的 Task Packet、Scoring Key、原始輸出與實驗紀錄分開存放。Task Packet 是被測模型可見資料；Scoring Key 是評估者專用；原始輸出與 manifest 是證據資料，不可混作同一文件類型。

## 🟪 提示詞與工具（Prompts & Tools）

**首要入口**

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [AI Completion Execution Pack（PEP）0.1.1-draft](prompts/AI_COMPLETION_EXECUTION_PACK.md) | **提示詞執行包** | Candidate / 可試用 | 研究候選提示詞；不是已驗證通用標準 |
| [PEP C 組凍結候選](benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md) | 實驗用提示詞快照 | Candidate | PILOT-10 C 組實際比較版本，不等同主提示詞文件 |
| [ComplexBench 結構依賴稽核工具](analysis/complexbench_dep_audit.mjs) | 分析程式 | Verified (limited) | 對特定資料快照執行結構依賴稽核 |
| [分析工具導覽](analysis/README.md) | 工具說明 | Draft | 工具用途、執行方式與限制 |
| [llama.cpp 本機實驗環境](experiments/llama.cpp/README.md) | 執行環境 | Verified (limited) | 特定 Linux／Intel Arc B570 環境 |
| [llama.cpp 重建指南](experiments/llama.cpp/REBUILD.md) | 重建程序 | Draft | 在指定環境重建的操作步驟 |

## ⬜ 紀錄與決策（Records）

本目錄索引：[records/README.md](records/README.md)。

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [研究紀錄索引](records/RESEARCH_LOG_INDEX.md) | 歷史日誌導覽 | Active | 65 個主要章節的行號定位 |
| [研究紀錄總表](records/RESEARCH_LOG.md) | 歷史日誌原文 | Historical | 長期工作紀錄；可能包含已被後續更正的舊快照 |
| [2026-12-12 對話研究內容與既有 ACQJ 主線對照](records/2026-12-12_DIALOGUE_RECONCILIATION_WITH_EXISTING_COMPLETION_RESEARCH.md) | 主線去重／研究紀錄 | Historical | 將對話草案映射回既有 CCET、PILOT-05–09 與 T↔A；不建立平行理論 |
| [2026-12-11 PILOT-10 主張單位化 checkpoint](records/2026-12-11_PILOT10_CLAIM_UNITIZATION_AND_CONFLICT_CASES.md) | 研究 checkpoint | Historical | 研究方法與案例修正 |
| [2026-12-11 主線恢復與 llama.cpp 紀錄更正](records/2026-12-11_MAINLINE_RETURN_AND_LLAMA_LOG_CORRECTION.md) | 狀態更正 | Historical | 後續狀態優先於舊日誌快照 |
| [2026-12-11 llama.cpp 乾淨 checkout checkpoint](records/2026-12-11_LLAMA_CPP_FRESH_CHECKOUT_CHECKPOINT.md) | 實驗 checkpoint | Verified (limited) | 同機乾淨 checkout 重建證據 |
| [2026-12-10 研究者／助手決策交接更新](records/2026-12-10_DECISION_HANDOFF_UPDATE.md) | 變更紀錄 | Historical | 決策交接方法修訂 |
| [2026-12-10 參照基準與目標對齊更新](records/2026-12-10_REFERENCE_CRITERIA_UPDATE.md) | 變更紀錄 | Historical | 差異、基準與目標概念修訂 |
| [2026-12-10 llama.cpp 可重現性紀錄](records/2026-12-10_LLAMA_CPP_REPRODUCIBILITY.md) | 實驗紀錄 | Historical | 初始環境與工具鏈保存 |

## PILOT-10 補充導覽：近期流程與文件治理

以下文件是在原始導覽建立後新增或深化的材料。它們屬於流程稽核與作者側演練，不是正式 A/B/C 效果結果：

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [A/B/C 組公平性與指示交互稽核](benchmarks/development/pilot10/ARM_FAIRNESS_AUDIT_2026-12-11.md) | 條件公平性稽核 | Exploratory | 共同任務邊界、提示詞不對稱與執行 manifest 限制 |
| [評分手冊合成試編碼 fixtures](benchmarks/development/pilot10/CODING_MANUAL_DRY_RUN_FIXTURES.md) | 合成編碼測試資料 | Draft | F1–F7 規則壓力測試；不是模型輸出或評估者可靠性證據 |
| [四案例主張編碼演練](benchmarks/development/pilot10/FOUR_CASE_CLAIM_CODING_REHEARSAL.md) | 作者側編碼演練 | Exploratory | Q7M4、P8C3、T5R1、L2V9；不是正式評分 |
| [文件導覽與資訊架構修訂紀錄](records/2026-12-11_DOCUMENTATION_INFORMATION_ARCHITECTURE_REORGANIZATION.md) | 文件治理紀錄 | Historical | Navigation v1 的設計、已完成範圍及待辦稽核 |

## 文件導覽後續稽核

- [2026-12-11 Navigation v1 後續可達性稽核](records/2026-12-11_DOCUMENTATION_NAVIGATION_FOLLOWUP_AUDIT.md) — 164 份 Markdown 經九個根／巢狀索引後均可到達；路徑檢查不等於語義或可用性審查。

## 📁 其他目錄入口

| 路徑 | 主類 | 副類 | 用途 |
|---|---|---|---|
| [analysis/](analysis/) | 🟪 提示詞與工具 | 分析工具 | 程式與工具說明 |
| [benchmarks/](benchmarks/) | 🟧 基準與測試 | 測試集／規程 | 所有 benchmark 相關資料 |
| [case_studies/](case_studies/) | 🟨 案例與資料 | 事件登錄 | 案例與事件資料 |
| [experiments/](experiments/) | 🟪 提示詞與工具 | 實驗環境 | 本機模型執行環境 |
| [methodology/](methodology/) | 🟩 方法與規程 | 方法文件 | 研究設計與程序 |
| [prompts/](prompts/) | 🟪 提示詞與工具 | 提示詞 | 可直接閱讀／試用的提示詞 |
| [records/](records/) | ⬜ 紀錄與決策 | 歷史紀錄 | 執行、修訂與 checkpoint |
| [research/](research/) | 🟦 研究核心 | 研究文件 | 問題、定義、理論與相關研究 |
| [exploratory_cognition/](exploratory_cognition/) | 🟫 延後支線 | 思考表徵觀察 | 人類思考的外部表徵、TTE 事件與縱向觀察；非 ACQJ 主線 |

## 🟫 延後支線：人類思考外部表徵觀察

| 文件 | 副類 | 狀態 | 用途 |
|---|---|---|---|
| [研究入口](exploratory_cognition/README.md) | 研究導覽 | Exploratory | 獨立探索支線入口與資料原則 |
| [初始研究框架](exploratory_cognition/THINKING_TRACES_INITIAL_RESEARCH_FRAMEWORK_2026-12-14.md) | 研究框架 | Exploratory / Not validated | TTE、候選表徵、研究問題、偏誤控制與階段規劃 |
| [來源盤點與第一批 TTE 種子事件](exploratory_cognition/SOURCE_INVENTORY_AND_TTE_SEED_2026-12-14.md) | 來源盤點／事件資料 | Exploratory / Incomplete | 已檢查來源、九筆當前對話種子事件、資料缺口及後續專案核查清單 |
| [Unified-AI-Project 歷史研究演化盤點](exploratory_cognition/UNIFIED_AI_HISTORY_REVIEW_2026-12-14.md) | 縱向歷史／TTE | Exploratory / Partial | 11/23–12/14 歷史抽查、TTE-012–019、反例與候選 TRFI 描述 |

## 導覽維護規則

1. 新增文件時，必須指定一個主類、一個副類及一個狀態；必要時可有多個交叉索引，但只設一個主要歸屬。
2. 類別表示「這份文件是什麼」，狀態表示「它目前有什麼證據成熟度」，兩者不得混用。
3. 原始資料、模型輸出、評分資料、分析報告分開連結；不要只用「結果」一詞概括。
4. 歷史紀錄不覆寫；更正用新紀錄或明確 errata，並由索引指向最新有效狀態。
5. 不以顏色作唯一識別；每個標籤都必須同時有文字。
6. README 只保留最常用入口與目前狀態；完整文件清單維護於本頁，避免 README 再度膨脹。
7. 文件改名或移動前先檢查所有相對連結、引用及實驗腳本路徑；第一輪整理以重建導覽為主，不大規模搬動檔案。


## 完成差主線（2026-12-11 修訂）

- [完成差核心研究模型](research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md) — 唯一結果差核心 T↔A；G1/G2 成因診斷、G3 判定誤差、C 宣告可信度。
- [完成差收斂與可檢驗命題](research/COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md) — 候選命題與反例。
- [完成差成對反事實壓力測試](research/COMPLETION_GAP_COUNTERFACTUAL_STRESS_TEST_2026-12-11.md) — 八組作者側合成案例。
- [完成差跨領域重新映射試點](research/COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md) — 跨領域資料的作者側映射。
