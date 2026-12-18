# AI 完成性與成果品質判定研究

**英文名稱：** AI Completion & Quality Judgment Research  
**研究代號：** ACQJ  
**目前狀態：** 探索性研究；完成差核心候選 v0.2；GHACT 既有事件的第一輪 episode／T↔A 盤點已完成，下一步為獨立重評準備；PILOT-10 為獨立介入分支  
**導覽修訂：** 2026-12-11（Navigation v1）

## 研究定位

**核心收斂方向（2026-12-11）：** 本研究以「完成差（Completion Gap）」為共同研究對象：AI 理解、宣稱、交付的狀態，與人類原始目標要求的實際達成狀態之間的偏離。跨領域完成定義與 AI／Agent benchmark 是觀察資料，不是彼此獨立的研究終點。參見 [完成差核心研究模型 v0.2](research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md)。


本研究以探索為出發點，不預設必須改善 AI、開發產品、建立商業用途、制定通用標準或產生單一評分模型。

目前的工作性定位是：探索 AI 完成性與成果品質判定相關的現象、定義、實際操作、差異、限制、形成機制與未知部分；透過可追溯資料、案例、比較與實驗逐步理解研究對象。研究結果可以支持、修正、拆分或推翻原有假設，也可以保留無法判定的問題，不預設最終用途或結論。

研究者後續明確修訂優先於助手整理的工作性表述。研究目的、階段執行目標與研究成果必須分開記錄。

> **核心探索問題：** AI 所宣告的完成，是否等同於使用者真正需要的目標已達成，而且成果品質足以支持這項宣告？這是目前的重要研究入口，不預先限制全部研究範圍。

## 快速入口

**先看目前研究狀態：** [當前研究狀態與階段門檻](records/RESEARCH_CURRENT_STATUS.md) — 區分已完成子階段、目前 PILOT-10 階段、正式啟動門檻及尚不可宣稱的事項。

| 我想做什麼 | 從這裡開始 | 類型 |
|---|---|---|
| 先理解整個研究庫 | [文件地圖](DOCUMENT_MAP.md) | 🗂️ 完整導覽 |
| **理解整個研究與原始意圖演變** | [研究整體整理與意圖縱向稽核](research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md) | 🟦 核心綜整 |
| 了解研究原始意圖與執行基準 | [R0 研究原始意圖與執行基準](research/R0_INTENT_AND_EXECUTION_BASELINE.md) | 🟦 研究治理 |
| 理解研究問題 | [問題定義](research/PROBLEM_DEFINITION.md) | 🟦 核心定義 |
| 查看完成定義蒐集 | [完成定義總登錄表](research/COMPLETION_DEFINITION_REGISTER.md) | 🟦 定義資料 |
| 查看評估與證據規則 | [評估方法](methodology/EVALUATION_METHODS.md) · [證據要求](methodology/EVIDENCE_REQUIREMENTS.md) | 🟩 方法 |
| 比較 UI 自我檢查表示方案 | [三種表示方案對照試點](research/TEXTUAL_SPATIAL_UI_THREE_WAY_COMPARISON_PILOT_2026-12-18.md) | 🟦 探索性比較 |
| 查看 UI 自我檢查第二階段規程 | [20 案例受控比較規程](research/TEXTUAL_SPATIAL_UI_CONTROLLED_COMPARISON_PROTOCOL_2026-12-18.md) | 🟩 尚未執行 |
| 查看 U01–U03 流程演練輸入 | [三案例 A／B／C 材料](benchmarks/development/ui-self-review/README.md) | 🟧 待審查 |
| 探索 AI 自我檢查 UI | [文本空間表示與 UI 自我檢查探索性試點](research/TEXTUAL_SPATIAL_UI_SELF_REVIEW_EXPLORATORY_PILOT_2026-12-18.md) | 🟦 探索性試點 |
| **直接使用提示詞執行包** | **[AI Completion Execution Pack（PEP）0.1.1-draft](prompts/AI_COMPLETION_EXECUTION_PACK.md)** | 🟪 提示詞執行包 |
| 了解 PEP 比較實驗 | [PILOT-10 開發集索引](benchmarks/development/pilot10/README.md) | 🟧 實驗資料入口 |
| 定位歷史研究紀錄 | [研究紀錄索引](records/RESEARCH_LOG_INDEX.md) | ⬜ 歷史日誌索引 |
| 查看 PILOT-10 本機 smoke 執行狀態 | [Pipeline Smoke 索引](benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md) | 🟧 開發管線紀錄 |

## 文件品質與維護

- [完整文件地圖](DOCUMENT_MAP.md) — 主類、文件副類與狀態索引。
- [文件中繼資料標準（候選）](DOCUMENTATION_METADATA_STANDARD.md) — 區分文件類型、狀態、可見性、來源與版本。
- [2026-12-11 文件結構稽核](DOCUMENTATION_AUDIT_2026-12-11.md) — 157 份 Markdown 的第一輪結構掃描；不等同語義審查。
- [導覽與資訊架構修訂紀錄](records/2026-12-11_DOCUMENTATION_INFORMATION_ARCHITECTURE_REORGANIZATION.md) — Navigation v1 的分類設計、已完成範圍與尚未完成的文件品質工作。
- [Navigation v1 後續可達性稽核](records/2026-12-11_DOCUMENTATION_NAVIGATION_FOLLOWUP_AUDIT.md) — 164 份 Markdown 的階層式索引可達性檢查及修正。

## 導覽分類

本研究庫採用「主類別 → 副類型 → 狀態」：

- 🟦 **研究核心**：問題、定義、研究問題、概念與相關研究。
- 🟩 **方法與規程**：研究設計、操作化、評估、實驗與治理程序。
- 🟨 **案例與資料**：案例、事件登錄、資料樣本與任務材料。
- 🟧 **基準與測試**：Benchmark、試點、測試集、評分手冊與測試工具。
- 🟪 **提示詞與工具**：PEP、實驗提示詞、分析程式及執行環境。
- ⬜ **紀錄與決策**：研究日誌、修訂紀錄、checkpoint 與 errata。
- 🟫 **延後支線**：已記錄但不阻擋目前主線的工作。

顏色只作視覺輔助；每個標籤均有文字，不能只靠顏色判讀。每份文件的完整用途、狀態及路徑請看 [文件地圖](DOCUMENT_MAP.md)。

## 目前研究主線（收斂版）

**唯一核心研究對象：完成差（Completion Gap），即在有界範圍、目標環境與時間下比較原始目標 T 與實際成果 A。**

既有研究工作流不再各自作為不同「完成理論」的終點，而統一定位為：

- **T 的建立與完整性：** 完成定義蒐集、CCDR、CCSH，研究必要條件如何形成、是否被識別及覆蓋。
- **T→I 的理解／轉譯：** CIGH、研究意圖縱向稽核，追蹤原始意圖是否在 AI 理解與方案中保留。
- **A 的環境與治理邊界：** TEIA、HADH，處理目標環境、授權與人機決策條件。
- **真實結果與時間證據：** GHACT、交付後維護、作品迭代、出版後更正及獨立重現，取得實際 A(t) 與判定證據。
- **形成背景與樣本分布：** 人類曝光／模型學習／部署判定分布、應用／遊戲概念擴散，作為可能解釋因素或抽樣偏差研究，不先當成根因。
- **介入方法支線：** PEP／PILOT-01–10，研究提示詞執行包能否改善完成差；不代表整個研究主線。

T↔A 是唯一結果差核心。I 用於有證據時診斷轉譯偏差；執行軌跡用於有證據時診斷實現偏差；J 用於檢查判定錯誤；C 用於檢查完成宣告是否超出證據。缺少必要過程或成果證據時，保留 unknown。

詳細整合、原始意圖與助手推導的區分、各工作流定位及成熟度見 [研究整體整理與意圖縱向稽核](research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md)。

## 目前研究主線與執行分支

研究主線不等同於 PILOT-10。PILOT-10 是驗證 PEP 候選的一條介入比較分支；Runner、CI、盲化與資料保存是支援該分支的研究基礎設施，不代表整個 ACQJ 研究進度。

**GHACT 既有事件的第一輪 episode／T↔A 證據盤點已完成。** 12 event rows 已重編為 14 個可辨認的 bounded T claims，並保留目標間關係；14 不代表統計獨立樣本。下一步是準備同一份封存證據包，進行真正獨立的 T／A／判定重評；若無法取得獨立評估者，則明確記錄未執行。跨領域定義、benchmark 欄位及來源分類只用於重建 T、辨識 A 與 J 證據邊界，不再擴張成不同完成理論。

來源整理與作者側試編碼仍保留為資料基礎，詳見 [跨領域完成定義綜合分析](research/CROSS_DOMAIN_COMPLETION_DEFINITION_SYNTHESIS_2026-12-11.md)、[完成主張分類架構試編碼](research/COMPLETION_CLAIM_SCHEMA_PILOT_2026-12-11.md) 及 [研究整體整理與研究意圖縱向稽核](research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md)。

## PILOT-10：PEP 候選比較分支

這條分支正在整理 A/B/C 三組比較流程：

- **A：** 裸模型／任務本身基線。
- **B：** 一般完整性提示詞比較組。
- **C：** PEP 提示詞執行包比較組。

目前工作集中於開發案例、提示詞條件、評分單位（CCU／MCU）、人機決策／衝突處理，以及本機執行管線的正確性。

**證據狀態限制：**
- 已有探索性試點與本機管線 smoke runs；它們不能直接當成正式效果比較。
- 開發案例曾被研究者或模型接觸，不是封存測試集。
- 評分手冊與 Scoring Keys 仍需獨立審查及試編碼。
- 尚未取得獨立評估者驗證或跨模型、跨領域的有效性證據。
- PEP 0.1.1-draft 是研究候選，可試用，但不能宣稱已驗證通用完成性標準。

詳細狀態、案例版本與限制見 [PILOT-10 開發集索引](benchmarks/development/pilot10/README.md)、[比較設計規程](benchmarks/ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md) 及 [開發案例盤點](benchmarks/ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md)。

## 初始研究原則

- **意圖可追溯：** 不得把原始目標偷換成較容易完成的任務；後續修訂需保留歷史。
- **證據優先：** 完成狀態由可追溯證據支持，不由執行者宣告。
- **研究用途不預設：** 不把改善 AI、建立工具或制定標準當成必須達成的終點。
- **領域差異：** 不假設美術、研究、交互、軟體可共用同一套品質尺度。
- **未知保留：** 證據不足時允許「尚不可判定」。
- **可反駁：** 每項主張列出反例、替代解釋與推翻條件。
- **角色分離：** 產出者不得成為唯一驗收者。
- **不預設成因：** 不先假設問題一定來自模型規模、推理、訓練、工具或上下文。
- **可重現：** 保存任務版本、模型與工具資訊、原始產物及評估依據。
- **過程可稽核：** 區分使用者原始意圖、後續修訂、助手推論、研究方案、實際執行、產出及驗收。

## 研究範圍與案例來源

初始領域：軟體與系統工程、視覺美術與設計、交互與使用者體驗、科學研究與實驗、跨領域整合。

初始案例來源：
- Mainspace：系統設計、繪圖系統、Graph Text、桌面交互及 Demo。
- Unified-AI-Project／Angela：模型、記憶、研究假設、實驗及整合。
- 外部公開案例：作為對照，記錄來源與版本。

案例來源不等於研究結論；不得以單一專案直接推論所有 AI。

### 近期主線研究

- [研究階段性成果、整體暫定結論與範圍凍結](research/RESEARCH_STAGE_SYNTHESIS_AND_SCOPE_FREEZE_2026-12-11.md)：整理目前能成立與不能成立的整體結論，固定下一階段任務及停止規則，防止研究無限擴張。

- [目標範圍依賴性真實案例比較](research/TARGET_SCOPE_DEPENDENCE_CASE_COMPARISON_2026-12-11.md)：三組真實事件比較支持局部交付與較廣目標必須分開判定；固定 T0／T1／T2 不足，改採有界目標主張紀錄（BTCR）候選。此階段已完成探索性比較，非效度驗證。

- [AI／Agent 完成判定定義比較](research/AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md)：第一輪比較 SWE-bench、OSWorld、WebArena、METR 與 OpenAI eval 方法；R-MAIN-02 部分完成，非通用完成標準。
- [完成差收斂與可檢驗命題](research/COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md)：將核心問題收斂為原始目標 T 與實際成果 A 的差距，並以 G1 目標轉譯、G2 執行實現、G3 判定失真作診斷；仍待反例與獨立驗證。
- [完成差跨領域重新映射試點](research/COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md)：以共同骨架重新編碼軟體、Agent、教育、醫療、建築與 V&V 案例；目前僅為作者側探索性試編碼。
- [GHACT 真實協作事件登錄表](case_studies/GHACT_EVENT_REGISTER.md)：4 repositories、12 event rows 的探索性登錄；截至 2026-12-11 已即時重核 MERIT #1004/#1005/#219、QWEN #11929→#16669、GOOSE #13736 及其他既有事件。結果單位採有界 T episode，不把 Issue／PR／CI 各自算成獨立任務；不能計算 AI 成功率或推論因果。
- [GHACT episode 與有界目標交叉表](case_studies/GHACT_EPISODE_AND_TARGET_CROSSWALK_2026-12-11.md)：完成既有 12 event rows 的第一輪去重，拆分為 14 個可辨認 T claims，補入 Goose #13672 與 Quantum-algos #350 的原始目標來源，逐項記錄 A、判定、關係與最小證據缺口；14 不代表統計獨立樣本。

## 研究成熟度總覽

| 項目 | 目前狀態 |
|---|---|
| 問題提出與定位 | 工作性定位已建立，持續覆核 |
| 核心概念與邊界 | 候選框架建立中，仍需反例檢查 |
| R0 研究原始意圖與執行基準 | 第一輪主線盤點與核心文件狀態核對完成；全庫逐筆稽核未完成 |
| 完成定義蒐集 | 探索性蒐集與登錄持續；尚無完整普查或代表性樣本 |
| 領域評估方法 | 仍在研究與操作化 |
| 自有受控實驗 | PILOT-10 開發／管線階段；尚不能作正式效果結論 |
| 跨模型、跨領域驗證 | 未完成 |
| 研究結論 | 尚無總體結論 |

## 歷史紀錄與狀態更正

[研究紀錄](records/RESEARCH_LOG.md) 保留研究歷史，可能包含後來已修正的中途快照。閱讀時應一併核對 [2026-12-11 主線恢復與 llama.cpp 紀錄狀態更正](records/2026-12-11_MAINLINE_RETURN_AND_LLAMA_LOG_CORRECTION.md) 及相關 checkpoint；不得把舊日誌中的過時 Next 清單當成目前狀態。

## 初始限制

本庫是研究起點，不是已證實的缺陷理論或已驗證的通用評分標準。分類、假設與方法都可能因資料、反例與實驗而修訂。


## 延後支線：跨專案架構構想

- [從 Skills／Connectors 到持續狀態的 AI 系統：跨專案架構構想](research/AI_SYSTEM_EXTERNALIZATION_AND_PERSISTENT_STATE_ARCHITECTURE_NOTE_2026-12-14.md) — 討論性文件，整理外部化能力、持續狀態、證據閉環與可遷移 AI 個體的候選架構；不屬於 ACQJ 完成差主線，也不是已驗證結論。

- [人類思考的外部表徵與長期觀察研究](exploratory_cognition/README.md) — 獨立探索支線；目前完成初始框架、來源盤點與 2026-12-14 對話的第一批 TTE 種子事件。尚未完成歷史專案逐一核查，也不代表已證實特殊認知機制。
