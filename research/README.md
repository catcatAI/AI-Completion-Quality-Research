# 研究核心文件導覽

本目錄放置研究問題、概念、定義、相關研究及研究者原始意圖追溯文件。研究設計與操作程序請看 `methodology/`；實際案例及事件資料請看 `case_studies/`。

## 首先閱讀

0. [完成差（Completion Gap）核心研究模型](COMPLETION_GAP_CORE_MODEL_2026-12-11.md) — 本研究收斂後的共同比較基準；各領域定義與 Agent benchmark 都應回到此模型解釋完成差。\n0.1 [完成差收斂與可檢驗命題](COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md) — 以 T↔A 作唯一結果差核心；G1/G2 是成因診斷，G3 是判定誤差，C 是宣告可信度；候選命題。

1. [R0 研究原始意圖與執行基準](R0_INTENT_AND_EXECUTION_BASELINE.md) — 研究主線、研究者原意、助手推論與執行狀態。
2. [問題定義](PROBLEM_DEFINITION.md) — 研究問題的工作性邊界。
3. [完成性分類](COMPLETION_TAXONOMY.md) — 完成相關概念分類。
4. [品質判斷框架](QUALITY_JUDGMENT.md) — 成果品質與完成判斷。
5. [研究問題與假設](RESEARCH_QUESTIONS.md) — 待研究問題。

## 定義與核心概念

| 文件 | 類型 | 狀態／提醒 |
|---|---|---|
| [完成定義總登錄表索引](COMPLETION_DEFINITION_REGISTER_INDEX.md) | 資料索引 | 第一輪 12 筆來源及第二輪新增來源的導覽；第二輪行號待補 |
| [完成定義總登錄表](COMPLETION_DEFINITION_REGISTER.md) | 定義與來源資料 | 探索性蒐集，非完整普查 |
| [ACQJ-R01 第一輪重新蒐集索引](ACQJ_RECOLLECTION_ROUND_01_REGISTER_INDEX.md) | 來源索引 | 20 個來源項目的行號導覽 |
| [ACQJ-R01 第一輪重新蒐集登錄表](ACQJ_RECOLLECTION_ROUND_01_REGISTER.md) | 來源登錄 | 探索性蒐集，非代表性普查 |
| [領域差異](DOMAIN_DIFFERENCES.md) | 領域比較 | 候選框架 |
| [未表達要求的四種來源](UNEXPRESSED_REQUIREMENTS_FOUR_SOURCE_TYPES_2026-12-10.md) | 概念分析 | 候選分類 |
| [面向人類使用的交付物與 UI 完成層級](HUMAN_FACING_DELIVERABLE_INTERFACE_REQUIREMENTS_2026-12-10.md) | 交付／介面分析 | 候選操作化 |
| [差異的參照基準、目標與完成判定](DIFFERENCE_REFERENCE_TARGET_AND_COMPLETION_CRITERIA_2026-12-10.md) | 判定概念 | 工作性概念區分 |
| [自動化程式生成與 AI 系統的概念邊界](AUTOMATIC_PROGRAM_GENERATION_VS_AI_SYSTEMS_2026-12-10.md) | 概念邊界 | 研究分析 |
| [AI 直接生成與生成器中介產物差異](AI_DIRECT_VS_GENERATOR_MEDIATED_OUTPUT_2026-12-10.md) | 生成路徑比較 | 探索性 |
| [「差」存在於何處：生成鏈差異定位](WHERE_DIFFERENCE_EXISTS_GENERATION_CHAIN_2026-12-10.md) | 差異分解 | 候選框架 |

## 跨領域綜合分析

- [AI／Agent 完成判定定義比較](AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md) — SWE-bench、OSWorld、WebArena、METR 與 OpenAI eval 方法的 claim-level 抽取；另納入 evaluator 有效性批判。R-MAIN-02 第一輪部分完成，非通用完成標準。

- [完成主張分類架構第一輪試編碼](COMPLETION_CLAIM_SCHEMA_PILOT_2026-12-11.md) — 對 16 筆定義來源試編碼，發現來源層與完成主張層需分離；作者側探索性結果，非一致性證據。
- [多主張來源拆分試點](MULTI_CLAIM_SOURCE_DECOMPOSITION_PILOT_2026-12-11.md) — 將 NASA V&V、PM²、ART-001、MED-002 拆成 10 個 claim units；顯示流程結束、結果達成、接受及後續責任不可混為一談。

- [跨領域完成定義第二輪蒐集與主線綜合分析](CROSS_DOMAIN_COMPLETION_DEFINITION_SYNTHESIS_2026-12-11.md) — 新增建築、教育、醫療與 AI lifecycle 邊界來源；提出完成主張的候選描述欄位及下一輪主線研究。探索性，非通用標準。

## 相關研究與證據

| 文件 | 類型 | 用途 |
|---|---|---|
| [CIGH 相關研究登錄表](CIGH_RELATED_WORK_REGISTER.md) | 文獻登錄 | 意圖落差相關研究 |
| [提示詞、Agent 工作流與完成性方案比較](PROMPT_AGENT_WORKFLOW_AND_COMPLETION_PACK_LANDSCAPE_2026-12-10.md) | 方案比較 | 既有工具與研究方案 |
| [完成治理與 Outcome Alignment 深入比較](COMPLETION_GOVERNANCE_AND_OUTCOME_ALIGNMENT_DEEP_COMPARISON_2026-12-10.md) | 方案比較 | 治理與目標對齊 |
| [需求發現、開發代理、環境準備與評估者一致性](RELATED_WORK_REQUIREMENTS_AGENTS_AND_RELIABILITY_2026-12-10.md) | 外部研究整理 | 需求工程、Agent、可靠性 |
| [主張－來源－證據抽查矩陣](CLAIM_EVIDENCE_AUDIT_R0_01C.md) | 證據稽核 | 研究主張可追溯性 |

## UI 自我檢查探索支線

- [文本空間表示與 UI 自我檢查探索性試點](TEXTUAL_SPATIAL_UI_SELF_REVIEW_EXPLORATORY_PILOT_2026-12-18.md)
- [UI 自我檢查三種表示方案對照試點](TEXTUAL_SPATIAL_UI_THREE_WAY_COMPARISON_PILOT_2026-12-18.md) — 在同一 Mainspace 拖曳任務與三項錯誤注入下，對照程式碼、幾何規格、TSR 的自查路徑、優缺點及證據限制。 — 記錄文字位置與框線作為 UI 中間表示的探索，包含 AI 無使用者錯誤提示的多輪自我檢查示範；目前僅為探索性觀察，未經獨立評估或實際渲染驗證。
- [TSR for UI 的可視化性：第二項研究假設與測量方案](TSR_UI_VISUAL_READABILITY_HYPOTHESIS_2026-12-18.md) — 將「近似簡略圖片、可直接閱讀畫面」列為獨立假設，提出理解正確率、完全理解率、作答時間與格式解碼錯誤等測量；尚無獨立測量結果。
- [TSR for UI：圖片回譯、直接迭代與實作驗收閉環](TSR_UI_IMAGE_ROUNDTRIP_AND_ITERATION_LOOP_2026-12-18.md) — 提出圖片→TSR、TSR 直接修改、自查，以及實作截圖→TSR→設計差異比對的分階段研究；H5–H7 均待驗證。
- [UI 三表示互通：TSR ⇋ 幾何布局規格 ⇋ 傳統實作](UI_TRI_REPRESENTATION_INTEROPERABILITY_2026-12-18.md) — 定義三種表示的職責、六條轉換邊、資訊損失紀錄與 H8–H11 實驗路線；目前為草案。
- [三表示互通 E0 桌上型演練：聊天附件面板](UI_TRI_REPRESENTATION_E0_TABLETOP_PILOT_2026-12-18.md) — 已完成一個作者側簡化案例轉換演練；確認部分結構可映射及行為／視覺資訊缺口，非獨立評估或真實渲染測試。
- [三表示互通 E0-02：桌面系統列、禁用按鈕與附件來源保留](UI_TRI_REPRESENTATION_E0_02_CROSS_CHECK_PILOT_2026-12-18.md) — 第二個作者側案例，加入遮擋、命中區、disabled 狀態與資料副作用；比較三種表示的直接檢查能力，非盲測／非真實渲染。
- [E1-01～E1-06：桌面資料夾拖入聊天視窗的六方向轉換演練](UI_TRI_REPRESENTATION_E1_SIX_DIRECTION_CONVERSION_PILOT_2026-12-18.md) — 對 TSR、幾何與傳統實作的六條單向轉換逐項記錄保留、推定及損失；作者側手工演練，未做盲測或可執行 UI 驗收。
- [E2-01：TSR → 幾何布局規格 → TSR 往返保真試點](UI_TRI_REPRESENTATION_E2_01_TSR_GEOMETRY_ROUNDTRIP_PILOT_2026-12-18.md) — 固定格位 TSR 在作者側手工演練中完成結構往返；自由空白格式出現座標歧義。非盲測、非自動解析器測試、非真實渲染驗收。
- [E2-01c：TSR 固定格位解析失敗模式試點](UI_TRI_REPRESENTATION_E2_01C_TSR_PARSER_FAILURE_MODES_2026-12-18.md) — 建立九類對抗案例及 Parser 驗收要求；作者側案例設計，尚未執行真實解析器或獨立盲測。
- [E2-01d：TSR-F0 最小解析器原型與測試結果](UI_TRI_REPRESENTATION_E2_01D_MINIMAL_PARSER_IMPLEMENTATION_2026-12-18.md) — 建立 ASCII 固定格位子集 Parser／Renderer，12 項單元測試通過；僅是嚴格受限原型，非一般 TSR 解析器、非 AI 盲測、非真實 UI 渲染。\n- [E2-01d-2：TSR-F0 Parser／Renderer 對抗性程式碼審查](UI_TRI_REPRESENTATION_E2_01D2_ADVERSARIAL_CODE_AUDIT_2026-12-18.md) — 隔離重跑原有 12 項測試並重現標籤驗證、巢狀框輸出、文字換行資訊損失等問題；作者側第二輪審查，非第三方獨立審查。
- [UI 自我檢查三種表示方案第二階段受控比較規程](TEXTUAL_SPATIAL_UI_CONTROLLED_COMPARISON_PROTOCOL_2026-12-18.md) — 規劃 20 個案例、A／B／C 等價輸入、獨立上下文、盲評、負向控制及真實渲染驗收；目前為規程草案，尚未執行。
- [U01–U03 UI 自我檢查流程演練材料](../benchmarks/development/ui-self-review/README.md) — 三個案例各有 A／B／C 輸入；僅為開發演練材料，尚未完成獨立等價審查、盲化封存或真實渲染驗收。
- [U01–U03 輸入材料作者側結構等價稽核](../benchmarks/development/ui-self-review/U01_U03_INPUT_EQUIVALENCE_AUDIT_2026-12-18.md) — 記錄共同任務字串比對、TSR 尺寸檢查及材料修正；非獨立審查。

## 延後支線

- [PEP Human Capability Transfer](PEP_HUMAN_CAPABILITY_TRANSFER_DEFERRED_2026-12-10.md) — 已記錄、暫緩；不阻擋 PILOT-10 主線。
- [從 Skills／Connectors 到持續狀態的 AI 系統：跨專案架構構想](AI_SYSTEM_EXTERNALIZATION_AND_PERSISTENT_STATE_ARCHITECTURE_NOTE_2026-12-14.md) — 跨專案討論整理；探索性、非 ACQJ 主線、非已驗證架構。

完整研究庫導覽見 [根目錄文件地圖](../DOCUMENT_MAP.md)。


## 完成差主線：反例修訂後的閱讀順序

1. [完成差核心研究模型 v0.2](COMPLETION_GAP_CORE_MODEL_2026-12-11.md) — 唯一結果差核心 T↔A；成因、判定及宣告分開。
2. [成對反事實壓力測試](COMPLETION_GAP_COUNTERFACTUAL_STRESS_TEST_2026-12-11.md) — 八組合成反例及模型修訂理由。
3. [完成差收斂與可檢驗命題](COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md) — 候選命題。
4. [跨領域重新映射試點](COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md) — 作者側跨領域證據映射。
