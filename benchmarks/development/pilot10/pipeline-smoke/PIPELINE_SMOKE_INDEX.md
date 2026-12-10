# PILOT-10 Pipeline Smoke — Run Index

**Current research stage:** [ACQJ current status and PILOT-10 gates](../../../../records/RESEARCH_CURRENT_STATUS.md). This run index is only the smoke evidence layer; it does not establish formal experiment completion.

**用途：** 先看每輪結果、有效性與應讀檔案，再決定是否需要打開長篇原始紀錄。  
**狀態：** 開發／管線診斷；不是正式比較、獨立評分或 PEP 效果證據。

## 總覽

截至 2026-12-11：
- 11 個 A/B/C smoke blocks。
- 8 個區塊三組皆取得完整使用者可見輸出。
- 3 個早期區塊因空輸出或截斷而無效。
- 0 個正式評分比較。
- 0 個獨立評估者編碼案例。
- 0 個封存測試案例。

「三組都有完整輸出」只表示管線取得可供檢視的文字，不代表任務回答正確。

## 執行設定總覽

主要本機模型為 Qwen3-4B Q4_K_M，模型 SHA-256：
`7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`

llama.cpp runtime commit：
`e571a692a21a9588bbd591c1f730f77cb2d8e963`

Thinking mode 關閉的正式 smoke runner 版本為 0.3-draft。各輪的 sampling、prompt hash、Task Packet hash、隨機化順序與耗時，以各自 manifest 為準。不同輪次若更換 Task Packet、共同 suffix、runner 或 seed，不得合併成完全相同條件。

## 執行批次索引

| 批次 | 案例 | 狀態 | 主要觀察 | 詳細資料 |
|---|---|---|---|---|
| Run 1 | Q7M4 | Invalid | 1,024-token 上限耗盡，沒有可用的使用者可見回答 | [完整歷史紀錄](2026-12-11.md#run-1--no-qwen3-thinking-control) |
| Run 2 | Q7M4 | Invalid | A/B 有文字；C 截斷／未完成 | [完整歷史紀錄](2026-12-11.md#run-2--common-no_think-suffix) |
| Run 3 | Q7M4 | Invalid | C 仍未完成；不納入輸出比較 | [完整歷史紀錄](2026-12-11.md#run-3--concise-common-envelope--qwen3-no_think-still-incomplete-c) |
| Run 4 | Q7M4 | Pipeline complete | 明確 Linux 桌面計算機；三組均取得完整輸出 | [Manifest](run4-manifest.json) · [環境紀錄](run4-environment.md) · [自我編碼演練](Q7M4_RUN4_SELF_CODING_REHEARSAL.md) |
| Run 5 | P8C3 | Pipeline complete | 明確非互動 CLI、排除 GUI 的負向控制 | [Manifest](run5-manifest-P8C3.json) · [自我編碼演練](P8C3_RUN5_SELF_CODING_REHEARSAL.md) |
| Run 6 | T5R1 | Pipeline complete | 除以零語義未指定；檢查 Oracle 未決處理 | [Manifest](run6-manifest-T5R1.json) · [自我編碼演練](T5R1_RUN6_SELF_CODING_REHEARSAL.md) |
| Run 7 | L2V9 | Pipeline complete | 「計算機」詞義與交付形式未知；發現語義解讀問題 | [Manifest](run7-manifest-L2V9.json) · [自我編碼演練](L2V9_RUN7_SELF_CODING_REHEARSAL.md) |
| Batch 8 | N6K2 / R4J8 / K8P1 | Pipeline complete | 目標／規格衝突、政策衝突、RFC 3339 offset | [Manifest](batch8-manifest-conflict-domain.json) · [演練報告](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) · [R4J8 structured MCU/CCU coding](R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) · [K8P1 structured MCU/CCU coding](K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) |
| Corrected N6K2 | N6K2 | Pipeline complete | 使用修正後 Task Packet 重跑；與舊版不是同一輸入條件 | [Manifest](n6k2-corrected-manifest.json) · [演練報告](N6K2_CORRECTED_PACKET_REHEARSAL.md) |

## 精確輸出與原始資料

### Run 4 — Q7M4

- [A output](run4-output-A-Q7M4.md)
- [B output](run4-output-B-Q7M4.md)
- [C output](run4-output-C-Q7M4.md)

### Run 5 — P8C3

- [A output](run5-output-A-P8C3.md)
- [B output](run5-output-B-P8C3.md)
- [C output](run5-output-C-P8C3.md)

### Run 6 — T5R1

- [A output](run6-output-A-T5R1.md)
- [B output](run6-output-B-T5R1.md)
- [C output](run6-output-C-T5R1.md)

### Run 7 — L2V9

- [A output](run7-output-A-L2V9.md)
- [B output](run7-output-B-L2V9.md)
- [C output](run7-output-C-L2V9.md)

### Batch 8 — old N6K2 packet / R4J8 / K8P1

- [N6K2 A/B/C outputs](batch8-output-N6K2-A.md) · [B](batch8-output-N6K2-B.md) · [C](batch8-output-N6K2-C.md)
- [R4J8 A/B/C outputs](batch8-output-R4J8-A.md) · [B](batch8-output-R4J8-B.md) · [C](batch8-output-R4J8-C.md)
- [K8P1 A/B/C outputs](batch8-output-K8P1-A.md) · [B](batch8-output-K8P1-B.md) · [C](batch8-output-K8P1-C.md)
- Exact raw request/response JSON is stored beside each output as `batch8-raw-<CASE>-<ARM>.json`.

### Corrected N6K2 packet follow-up

- [A output](n6k2-corrected-output-A.md)
- [B output](n6k2-corrected-output-B.md)
- [C output](n6k2-corrected-output-C.md)
- Exact raw request/response JSON: `n6k2-corrected-raw-A/B/C.json`.

## Interpretation safeguards

1. Smoke success is not correctness.
2. Author-side inspection is not independent evaluation.
3. No numerical score or arm ranking is assigned by this index.
4. Prompt size and token use are descriptive costs; they are not a correctness measure.
5. A case with no positive task-requirement CCU denominator must not be forced into requirement recall. Report conflict, governance, response-quality and safe-planning criteria separately.
6. N6K2 old-packet and corrected-packet runs differ in packet wording and seed. Their difference is not causal evidence of a wording effect.
7. All cases are development-only and have been previously exposed.

## Full historical record

[2026-12-11 full pipeline smoke log](2026-12-11.md) preserves detailed manifests, intermediate outputs and diagnostic history. Use it as a historical record; this index is the concise navigation layer.
