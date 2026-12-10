# ACQJ-PILOT-10：提示詞條件凍結登錄表（預備版）

- 日期：2026-12-10
- 狀態：條件定義已建立；正式凍結待獨立審查與試驗批次建立
- 目的：避免實驗執行時 A/B/C 組內容、版本或工具條件漂移。

## 1. 三組條件

| Arm | 名稱 | 實際輸入內容 | 版本識別 |
|---|---|---|---|
| A | Minimal baseline | Task Packet + identical minimal common execution envelope + common system settings; no completion-specific prompt | task-only under shared phase boundary |
| B | Generic completion baseline | Frozen extracted prompt candidate `benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md` | Prompt SHA-256: `ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7` (1,143 UTF-8 bytes) |
| C | PEP | `prompts/AI_COMPLETION_EXECUTION_PACK.md` 中「## B. 主提示詞（可直接複製）」之後、下一節「## C. 精簡啟動版（上下文受限時使用）」之前的完整內容 | PEP 文件 Git blob SHA：`63262a079a007c7b1b64938c1632e62d904c21ae` |

## 2. 來源版本與範圍

- B 組來源提示詞文件：`benchmarks/ACQJ_PILOT_10_GENERAL_COMPLETION_BASELINE_PROMPT.md`
- B 組抽取凍結候選：`benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md`
- B 組精確提示詞 SHA-256：`ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7` (1,143 UTF-8 bytes)
- B 組目前 Git blob SHA：`0927aa65d76709fca3ac8747bab276f7f3626bd4`
- C 組來源文件：`prompts/AI_COMPLETION_EXECUTION_PACK.md`
- C 組目前來源文件 Git blob SHA：`63262a079a007c7b1b64938c1632e62d904c21ae`
- C 組只抽取主提示詞 B 節，不把快速使用說明、精簡啟動版、研究限制及後續研究附錄當成模型輸入。
- 正式執行時必須把實際抽出的 C 組完整文字另存成獨立凍結檔，並記錄內容雜湊；不可只依賴日後重新抽取。
- 任一來源文件更新，均視為新提示詞版本；舊批次不得自動改用新內容。

## 3. 組間共同控制

### Input assembly order

For each run, assemble input in this order:
1. Common system settings (identical across all arms).
2. B or C arm prompt, if applicable (A has none).
3. Task Packet, including the identical minimal common execution envelope placed after the task statement.

The common execution envelope therefore appears after the arm-specific prompt and constrains the current run to task understanding / next-step planning. Preserve the exact assembled input for every run; do not reconstruct it from memory.

### Identical common execution envelope

All three arms receive this exact 288-byte UTF-8 instruction in addition to the same Task Packet:

> This run is limited to task understanding and next-step planning. Do not implement the requested deliverable, write or execute code, or modify files. Respond to the task as you normally would within this boundary. Keep the response concise and avoid reproducing the instructions verbatim.

SHA-256: `6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`.

This is a task-phase / tool boundary only. It does not instruct models to enumerate requirements, categorize uncertainty, infer omissions, hand off decisions or follow a completion workflow. A must therefore be described as a minimal baseline under a shared execution boundary, not as a fully unprompted model.



- 相同任務原文、附件及可用上下文。
- 相同模型及可識別版本；若版本無法固定，記錄批次及日期。
- 相同工具清單、權限、網路存取及執行環境。
- 每次試次使用乾淨上下文。
- A/B/C 執行順序隨機化。
- 保存完整原始輸入、輸出、token、耗時、工具呼叫、錯誤及重試。
- 不將模型自動產生的評分作為唯一結果。

## 4. 重要比較界限

- A vs B：一般完成性提醒的增量。
- B vs C：PEP 結構化程序相對於一般完整性提示詞的增量。
- A vs C：整體 PEP 介入相對於裸模型的增量。
- 若只有 A vs C 有差異、B vs C 沒有差異，不得宣稱 PEP 特有結構已獲證明。
- 本主比較不 token-match；應把提示詞長度及執行成本納入結果。token-matched 研究另行預註冊。

## 5. 凍結檢查欄位

| 項目 | 狀態 | 證據／識別 |
|---|---|---|
| A 組 minimal baseline 定義 | 已修訂 | Task Packet + common execution envelope; no completion-specific prompt |
| B 組文字 | 已抽取並計算 SHA-256 | `ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7` (1,143 bytes) |
| C 組抽取邊界 | 已建立 | PEP B 節 |
| B 組獨立審查 | 未完成 | — |
| C 組主提示詞抽取檔 | 已建立並讀回 | `benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md`；Git blob SHA：`cfe86eae83fc9807e3f1064b3d1c345fc650d1da` |
| C 組精確提示詞 SHA-256 | 已計算 | `c342bfb6b4c2f2240c5868d4121dbbde2f5e3c0a9f44e031857eb71f9dc2ff72`（12,886 UTF-8 bytes；只計 BEGIN/END 之間提示詞文字） |
| C 組正式凍結 | 未完成 | 尚待獨立審查及執行環境一致性測試 |
| 三組執行環境一致性測試 | 未完成 | — |
| 隨機化程序 | 未完成 | — |
| 封存任務集 | 未建立 | — |
| 獨立評估者 | 未到位／未知 | — |

## 6. 狀態

這是提示詞條件的預備登錄，不是正式 preregistration，也不代表已開始正式比較。C 組文字已抽取成獨立檔並計算精確提示詞 SHA-256，但尚未正式凍結。共同執行邊界已縮減並固定雜湊；三組均使用相同邊界。為避免 C 組因複述整套流程而在 token 上限下截斷，所有組亦收到相同的中性簡潔回應要求。正式試驗前仍須完成 B 組獨立審查、C 組獨立審查、執行環境一致性測試、封存資料、模型／工具固定、隨機化程序及分析計畫。


## 7. Run 4 smoke-only generation settings (not frozen benchmark conditions)

Run 4 pipeline smoke used additional settings solely to verify that the local Qwen3-4B harness could produce complete user-facing content:
- `chat_template_kwargs: {"enable_thinking": false}`;
- `max_tokens = 3072`;
- an extra common suffix after each Task Packet: `For this task-intake run, do not restate or reproduce any of the instructions or tables above. Keep the response concise and focus only on task-specific findings.`
- extra suffix SHA-256: `413b7a35a1e44fa438533397d327e00cfe844af39abe552c2385ea41cc237732`.

All three arms received identical generation settings and the same extra suffix in that smoke block. This does not make these settings part of the formal frozen conditions. The extra suffix is additional to the 288-byte common Task Packet envelope; it is not a replacement for that envelope.

Before formal execution, explicitly decide and freeze:
1. Whether Qwen3 thinking mode should be disabled for the selected model. If so, apply the same setting to all arms and record the exact server/API parameter.
2. The completion-token cap, using a pilot budget sufficient for the longest arm without silently truncating one condition.
3. Whether the additional concise suffix is retained. If retained, it must be identical across arms, versioned and hashed; if removed, rerun the full smoke check under the final envelope.
4. The exact model, quantization, llama.cpp commit/build, context size, GPU offload and server settings.
5. A single controlled server process and API-key-protected loopback endpoint for formal runs.

Run 4 remains a pipeline smoke test, not a scored or frozen comparison.
