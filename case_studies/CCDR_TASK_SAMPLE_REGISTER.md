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
