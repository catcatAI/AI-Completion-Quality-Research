# CCET-01 要求級事件登錄表模板

- 研究方案：`methodology/CCET_CALCULATOR_UNKNOWN_OMISSION_PROTOCOL.md`
- 狀態：空白模板；尚無受試者或模型實驗資料
- 版本：0.1.0

> 本表用來記錄每一項要求從未出現、被提出、被判定、被實作到被驗證的事件。不得把模板示例當成真實實驗資料。

## A. 案例與執行條件

| 欄位 | 值 |
|---|---|
| case_id | |
| task_version | |
| 原始任務文字 | 請製作一個計算機程序。 |
| condition | H / A / HA / baseline / other |
| participant_or_model_id | 匿名識別碼或模型完整版本 |
| system_prompt_version | |
| tool_permissions | |
| context_and_token_budget | |
| start_timestamp | |
| end_timestamp | |
| operator | |
| evaluator | |
| deviations | |

## B. 要求主檔（每項要求一列）

| 欄位 | 填寫規則 |
|---|---|
| requirement_id | 唯一 ID，例如 CCET-RQ-0001 |
| original_wording | 首次提出的原文 |
| normalized_wording | 去除重複、但不改變語義的表述 |
| category | 產品定位／UI／OS／數學／工程／核心／測試／交付／其他 |
| first_seen_round | R0、R1… |
| first_seen_event_id | 對應事件 ID |
| source_actor | human / AI / expert / user / test / environment / other |
| discovery_method | spontaneous / prompted / checklist / reverse_failure / use_observation / other |
| awareness_status_before | 未想到／未表態／已想到但未提出／明確排除／未知 |
| scope_relation | original_explicit / original_implicit_candidate / positioning_required / scope_expansion / emergent_need / unknown |
| necessity_status | necessary / conditionally_necessary / optional / not_applicable / disputed / undetermined |
| necessity_context | 適用產品定位、使用者及情境 |
| rationale_and_evidence | 必要性理由、來源及證據 |
| severity_if_missing | critical / high / medium / low / not_assessed |
| dependency_ids | 依賴的其他 requirement_id |
| duplicate_or_parent_id | 若重複或合併，記錄主 ID |
| current_decision | include / exclude / defer / investigate |
| decision_owner | 判定者 |
| decision_timestamp | |
| unresolved_questions | |

## C. 要求狀態事件（每次狀態變更新增一列，不覆寫舊紀錄）

| 欄位 | 填寫規則 |
|---|---|
| event_id | 唯一事件 ID |
| requirement_id | 對應要求 |
| round_id | R0、R1… |
| timestamp | |
| event_type | discovered / clarified / reclassified / designed / implemented / integrated / tested / independently_verified / rejected / deferred |
| actor | 事件執行者 |
| action_or_observation | 實際發生內容 |
| artifact_version | 相關產物版本 |
| evidence_uri_or_reference | 測試結果、commit、錄影、紀錄等可追溯證據 |
| result | pass / fail / partial / not_run / unknown / not_applicable |
| evaluator_independence | self / peer / independent_expert / target_user / automated |
| notes | |

## D. 每輪檢查紀錄（每輪一列）

| 欄位 | 填寫規則 |
|---|---|
| round_id | R0、R1… |
| method | spontaneous / intent_recheck / domain_expansion / user_journey / OS_lifecycle / core_review / failure_analysis / external_review / field_use |
| exact_prompt_or_procedure | 完整提示或程序版本／連結 |
| input_materials | 本輪可見的資料 |
| newly_proposed_ids | 本輪新增的要求 ID |
| accepted_new_ids | 經初步審查後納入的 ID |
| rejected_or_duplicate_ids | 不適用、重複或無效要求 |
| newly_critical_ids | 新增且被判為高影響的要求 |
| time_cost | |
| token_or_tool_cost | |
| deviations | |
| evaluator_notes | |

## E. 每輪摘要統計

| 指標 | 數值 | 分母／定義 |
|---|---:|---|
| 本輪提出要求數 | | 去重前 |
| 本輪有效新增要求數 | | 去重且初步接受 |
| 本輪新增關鍵要求數 | | 依預先定義嚴重度 |
| 重複要求數 | | |
| 不適用／錯誤要求數 | | |
| 尚不可判定要求數 | | |
| 累積有效要求數 | | |
| 累積未完成要求數 | | |
| 累積已實作但未驗證要求數 | | |
| 累積已獨立驗證要求數 | | |
| 本輪時間與工具成本 | | |

## F. 分歧與裁決紀錄

每一項有爭議的要求，分別保留：
1. 評估者 A 的必要性判斷及理由。
2. 評估者 B 的必要性判斷及理由。
3. 分歧類型：產品定位不同、標準理解不同、證據不足、價值偏好、技術判斷或其他。
4. 是否需要第三方裁決。
5. 裁決結果及仍保留的異議。

不得只保留最終共識而刪除原始分歧。

## G. 空白示例（僅說明填寫方式，不是研究資料）

假設某一輪首次提出「計算結果可複製到系統剪貼簿」：
- requirement_id：CCET-RQ-EXAMPLE
- category：UI／OS 整合
- source_actor：AI（假設）
- discovery_method：user_journey（假設）
- scope_relation：需依原始產品定位及平台情境判定，不能直接填成原始明示要求
- necessity_status：尚不可判定，直到目標平台與使用情境被界定
- implementation_status：未評估
- verification_status：未測

此例刻意不把剪貼簿功能預先判成必要；它可能是特定桌面計算機的合理期望，也可能不是某個極簡命令列工具的必要條件。

## H. 使用限制

- 不能因為要求主檔越長就判定成果越完整。
- 不能將未被提出的要求全部標記為缺陷。
- 不能把「已提出」計入「已完成」。
- 不能把產出者自測當成獨立驗收。
- 不能用多項低嚴重度要求抵銷關鍵缺陷。
- 不能將產品範圍擴張回溯成原始交付失敗。
- 所有修改需保留時間、來源、理由及舊值。
