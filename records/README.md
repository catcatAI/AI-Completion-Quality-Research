# 紀錄與決策導覽

本目錄保存研究歷史、執行 checkpoint、狀態更正及變更紀錄。歷史文件原則上不覆寫；若舊紀錄與目前狀態不同，應閱讀後續更正文件。

## 文件治理紀錄

- [2026-12-11 文件資訊架構重整](2026-12-11_DOCUMENTATION_INFORMATION_ARCHITECTURE_REORGANIZATION.md)
- [2026-12-11 文件結構稽核](../DOCUMENTATION_AUDIT_2026-12-11.md)
- [文件中繼資料標準（候選）](../DOCUMENTATION_METADATA_STANDARD.md)

## 目前優先閱讀

| 文件 | 類型 | 閱讀目的 |
|---|---|---|
| [當前研究狀態與階段門檻](RESEARCH_CURRENT_STATUS.md) | **當前狀態** | 一頁確認研究階段是否完成、PILOT-10 Gate、已完成與未完成工作 |
| [2026-12-12 對話研究內容與既有 ACQJ 主線對照](2026-12-12_DIALOGUE_RECONCILIATION_WITH_EXISTING_COMPLETION_RESEARCH.md) | 主線去重／研究紀錄 | 將本次對話概念映射回 CCET、PILOT-05–09 與 T↔A；避免重複立論 |
| [開發候選處置與早期試點規程可用性稽核](../benchmarks/development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md) | 研究資料稽核 | 16 個開發候選處置及五份早期規程歷史提交核驗／初次 404 判斷更正 |
| [2026-12-11 主線恢復與 llama.cpp 紀錄更正](2026-12-11_MAINLINE_RETURN_AND_LLAMA_LOG_CORRECTION.md) | 狀態更正 | 區分舊日誌快照與後續已完成事項 |
| [2026-12-11 PILOT-10 主張單位化與衝突案例 checkpoint](2026-12-11_PILOT10_CLAIM_UNITIZATION_AND_CONFLICT_CASES.md) | 研究 checkpoint | CCU／MCU、案例來源與方法修正 |
| [2026-12-11 llama.cpp 乾淨 checkout checkpoint](2026-12-11_LLAMA_CPP_FRESH_CHECKOUT_CHECKPOINT.md) | 實驗 checkpoint | 同機乾淨 checkout 的有限重建驗證 |
| [2026-12-11 PILOT-10 smoke／CCU／文件治理更新](RESEARCH_LOG.md#L2126) | 歷史日誌新增段落 | 11 個 smoke blocks、CCU 評分修正與文件治理後續 |

## 歷史與變更

- [研究紀錄索引](RESEARCH_LOG_INDEX.md) — 69 個主要章節的行號導覽（含 2026-12-11 後續 PILOT-10 與文件治理更新）。
- [研究紀錄總表](RESEARCH_LOG.md) — 長期日誌原文，保留當時判斷；部分中途快照已被後續更正。
- [2026-12-10 決策交接更新](2026-12-10_DECISION_HANDOFF_UPDATE.md) — HADH 方法修訂。
- [2026-12-10 參照基準與目標更新](2026-12-10_REFERENCE_CRITERIA_UPDATE.md) — 差異與判定概念修訂。
- [2026-12-10 llama.cpp 可重現性紀錄](2026-12-10_LLAMA_CPP_REPRODUCIBILITY.md) — 初始實驗環境保存。

**閱讀規則：** 舊日誌用來重建歷史，不用來直接判定目前狀態。遇到衝突時，依文件明確標示的後續更正、版本與證據判斷；不可刪除舊紀錄來製造從未出錯的假象。
