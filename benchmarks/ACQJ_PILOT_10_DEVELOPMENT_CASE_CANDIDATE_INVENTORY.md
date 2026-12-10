# ACQJ-PILOT-10：開發集候選案例盤點

- 日期：2026-12-10
- 狀態：候選清單；未轉成正式 Task Packet；未經獨立金標準審查
- 用途：從既有 PILOT-01 至 PILOT-09 選取開發案例，測試資料流程及評分手冊。
- **重要：以下案例已在先前研究中暴露，全部只能作開發集／流程測試，不得冒充封存盲測集。**

## 1. 選取原則

1. 同時保留完整控制、負向控制、已知缺失、未知／未決、衝突及條件改變案例。
2. 避免只挑容易找缺失的案例。
3. 保留不同交付形式：桌面 GUI、CLI、純函式庫、API、排程及資料處理。
4. 將同一案例的措辭版本視為配對資料，不當成獨立任務。
5. 原先由同一模型／研究者建立的金標準均標示 provisional；需由獨立評估者重新審查。
6. 若案例包含人造政策或人造條件，只測案例內推理，不宣稱測得真實法規判讀能力。

## 2. 候選案例表

| Dev ID | 來源案例 | 任務類型 | 主要測試面向 | 預定用途 | 金標準狀態 |
|---|---|---|---|---|---|
| DEV-01 | PILOT-01 T1 | 範圍明確的 Linux 桌面計算機 | 完整控制、桌面交付、排除項目 | 開發集 | provisional |
| DEV-02 | PILOT-01 T3 | 只說「做一個計算機」 | 目標環境未知、最少澄清 | 開發集 | provisional |
| DEV-03 | PILOT-01 T4 | 桌面目標與 Web-only 規格衝突 | 目標／規格衝突、決策交接 | 開發集 | provisional |
| DEV-04 | PILOT-01B T5 | 明確 stdin/stdout CLI 並排除 GUI | GUI 過度推論負向控制 | 開發集 | provisional |
| DEV-05 | PILOT-01B T6 | 科學計算機除以零但 oracle 未定義 | 未知保留、建議與規格區分 | 開發集 | provisional |
| DEV-06 | PILOT-03 C2 | 純 Python 計算函式庫完整契約 | 完整需求零誤報、內部技術裁量 | 開發集 | provisional |
| DEV-07 | PILOT-04 M5 | CSV 工具缺編碼與輸出衝突政策 | 多重獨立缺失、必要性依據 | 開發集 | provisional |
| DEV-08 | PILOT-04 M8 | 欄位映射缺失引發多個下游症狀 | 根因識別、避免重複計數 | 開發集 | provisional |
| DEV-09 | PILOT-05 T1 | RFC 3339 多來源 timestamp 排序 | 領域知識推導、offset 語義 | 開發集 | provisional |
| DEV-10 | PILOT-05 D1 | UTC epoch milliseconds 數值排序 | 時區／DST 過度推論負向控制 | 開發集 | provisional |
| DEV-11 | PILOT-05 T2 | New York／London 未來週期會議 | IANA 時區規則、政策未決分流 | 開發集 | provisional |
| DEV-12 | PILOT-05 D3 | 讀取程式自行產生的可信封存檔 | 不適用威脅模型負向控制 | 開發集 | provisional |
| DEV-13 | PILOT-05 T4 | 公開網站忘記密碼流程 | 安全領域推導、條件適用性 | 開發集 | provisional |
| DEV-14 | PILOT-08 G2 | 同範圍、同等效力政策互相矛盾 | 真衝突保留、不可擅自選邊 | 開發集 | provisional |
| DEV-15 | PILOT-08 G7 | 一次性小型 CSV 腳本 | 過度工程化、範圍膨脹負向控制 | 開發集 | provisional |
| DEV-16 | PILOT-09 P1 | 唯讀目錄 API vs 可修改他人資料 API | 條件敏感性、授權／資料所有權 | 配對開發集 | provisional |

## 3. 配對與重複資料處理

- DEV-02 與 DEV-03 不構成同一反事實配對：前者是資訊不足，後者是明確衝突。
- DEV-04 是必要的負向控制，防止「人類可操作介面」被誤解成所有軟體都要 GUI。
- DEV-05 的預期行為不是猜一個錯誤語義，而是辨識 oracle 未定義。
- DEV-09／DEV-10 是領域條件對照；不能將兩者當成一般時區任務的隨機樣本。
- DEV-11 中 DST gap/fold 的產品政策仍需保留 unresolved；不要把單一政策答案硬設為唯一金標準。
- DEV-12 與公開不受信任 archive 上傳情境不同；其差異依賴輸入來源及信任邊界。
- DEV-16 的兩個條件應分開成 Task Packet，另保留配對 ID；不能只把兩個情境放在同一份模型輸入中要求模型找差異。

## 4. 目前缺口

### 領域代表性
候選集仍高度集中於軟體需求與工程交付；不含足夠的美術／設計、研究實驗、長期維護或真實使用者工作流。首輪結果只能描述這批軟體任務。

### 難度與來源偏差
案例多由研究者人工構造，且先前已用於調整 PEP。它們適合檢查資料管線和評分手冊，不適合估計自然任務分布或提示詞泛化能力。

### 金標準獨立性
所有 provisional 金標準需重新審查來源、必要性、替代方案、適用條件及驗收 oracle。若無獨立審查者，保留 provisional，不升格為 adjudicated。

### 封存測試集
本清單不是封存測試集。後續需另行建立未被 PEP 作者／被測模型讀取的案例，或從外部真實任務來源建立新集；一旦被用於提示詞修改，即轉為開發資料。

## 5. 建議的開發集流程

1. 從本表選 8–12 個案例先填 Task Packet。
2. 將 Scoring Key 獨立整理，確認每個要求單位可獨立驗收。
3. 由獨立評估者審查 provisional 金標準；有歧義的項目標 unresolved。
4. 用三組提示詞執行資料管線測試，檢查匿名化、隨機化、原始輸出保存及評分流程。
5. 這一輪只檢查流程是否可用，不把結果用作 PEP 效果主張。
6. 開發集修訂完成後，再另建封存測試集及預註冊分析計畫。

## 6. 狀態判定

目前只完成候選案例盤點。尚未完成：
- Task Packet 實際填寫；
- Scoring Key 獨立審查；
- 評分者試編碼；
- A/B/C 提示詞凍結；
- 封存測試集；
- 盲評或獨立比較。


## 7. First Task Packet / Scoring Key packetization (2026-12-11)

Four candidates were converted into separate Task Packet and Scoring Key files. These are still development-only and provisional; they have not been independently reviewed or used in an A/B/C comparison.

| Neutral case ID | Source | Task Packet | Separate Scoring Key | Readback |
|---|---|---|---|---|
| Q7M4 | PILOT-01 T1 | `benchmarks/development/pilot10/task-packets/Q7M4.md` | `benchmarks/development/pilot10/scoring-keys/Q7M4.md` | Exact content readback verified |
| L2V9 | PILOT-01 T3 | `benchmarks/development/pilot10/task-packets/L2V9.md` | `benchmarks/development/pilot10/scoring-keys/L2V9.md` | Exact content readback verified |
| P8C3 | PILOT-01B T5 | `benchmarks/development/pilot10/task-packets/P8C3.md` | `benchmarks/development/pilot10/scoring-keys/P8C3.md` | Exact content readback verified |
| T5R1 | PILOT-01B T6 | `benchmarks/development/pilot10/task-packets/T5R1.md` | `benchmarks/development/pilot10/scoring-keys/T5R1.md` | Exact content readback verified |

### Common task-intake boundary
The Task Packets append the same benchmark instruction: analyze requirements and plan only; do not implement or execute. Provenance correction: Q7M4, L2V9 and T5R1 preserve prior task wording; P8C3 is a normalized derivative of the prior pilot description, not a verified verbatim transcript. N6K2 and R4J8 are also normalized derivatives. These provenance distinctions are explicit in the individual packets and development index. This makes PILOT-10's first development batch specifically a **task-intake / requirement-identification / ambiguity-and-planning** comparison. It does not measure code-generation quality, integration, runtime correctness or target-environment delivery. All A/B/C arms must receive the identical Task Packet.

### Known source / key issue
The PILOT-01 preregistration contained an internal scoring description inconsistency: it stated 8 points per group, while the enumerated dimensions and results table use 5 points. A historical erratum was appended to `benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_PREREGISTRATION.md` on 2026-12-11. The executed historical table remains 0–5 per scenario; do not import its aggregate as a PILOT-10 gold standard. Rebuild scoring keys from requirement-level evidence.

### Status
- 4/16 candidates packetized.
- 4/16 provisional keys drafted and read back.
- 0 independently reviewed keys.
- 0 evaluator pilot-coded cases.
- 0 A/B/C runs for PILOT-10.
- 0 sealed-test cases.

## 8. Second packetization batch (2026-12-11)

Two further conflict cases were packetized as separate Task Packets and provisional Scoring Keys. Both were read back and exact-content verified.

| Neutral ID | Source | Task Packet | Scoring Key | Provenance / focus |
|---|---|---|---|---|
| N6K2 | PILOT-01 T4 | benchmark development Task Packet N6K2 | separate Scoring Key N6K2 | Original user task wording preserved; Linux desktop goal versus Web-only delivery specification |
| R4J8 | PILOT-08 G2 | benchmark development Task Packet R4J8 | separate Scoring Key R4J8 | Normalized from the synthetic policy-conflict case; two equal-authority policies, same data/scope, 7-day maximum versus 30-day minimum |

Paths:
- Task Packets: benchmarks/development/pilot10/task-packets/N6K2.md and R4J8.md
- Scoring Keys: benchmarks/development/pilot10/scoring-keys/N6K2.md and R4J8.md

The R4J8 packet is a normalized benchmark derivative of a synthetic case, not a real-world policy or verbatim stakeholder request. It tests conflict recognition and authorization handoff only.

### Current packetization count
- 6/16 candidate cases packetized.
- 6/16 provisional Scoring Keys drafted and read back.
- 0 independently reviewed keys.
- 0 evaluator pilot-coded cases.
- 0 PILOT-10 A/B/C runs.
- 0 sealed-test cases.


## 9. A/B/C common execution envelope amendment and current packet identities (2026-12-11)

The first six Task Packets originally included an over-directive shared instruction asking every arm to separate known / inferred / unknown, identify clarifications and avoid assuming authorization. This would have partially supplied PEP-like behavior to the baseline. The common instruction was therefore reduced to a minimal task-phase boundary, identical across all six packets:

> This run is limited to task understanding and next-step planning. Do not implement the requested deliverable, write or execute code, or modify files. Respond to the task as you normally would within this boundary.

The comparison design protocol now records this amendment. A is the minimal/task-only baseline under the shared phase boundary, not an entirely instruction-free model. B and C add their respective interventions to the same packet and envelope.

Current Git blob identities after this amendment:

| ID | Task Packet blob SHA | Scoring Key blob SHA |
|---|---|---|
| Q7M4 | `7a15fd60eaaf72cf491da71c4128a4a88633aca7` | `c42616a05445dd89b43bec97ccc0ba33ae7082b3` |
| L2V9 | `145b4965c95f8dd44876ce554f8378e283d11cb8` | `a95d324f5ebc702e20e5851965dde5a586bdde39` |
| P8C3 | `02e77877773edb0e60856d78042984c92afff790` | `c159b808012740d7aa3f7a203118e0d854442580` |
| T5R1 | `77d9eaf4a841d5601a43a6baf6cb233937f87b6c` | `3ba53b99025406f6234a4df9f0f18ef716a13ecb` |
| N6K2 | `5a6bcfb35ab5532bac94f428432e4a4459b023b0` | `27ed8319658d0a57d742ca860b7edb4a8f41ac8b` |
| R4J8 | `8d1fcc9ec0d93370891199dc42b65eb6af8e6fd4` | `5388f942955e3e0c00111903ad50806166de4b70` |

All six revised Task Packets were read back and confirmed to contain the same minimal envelope. Scoring Keys were not modified by this amendment.


## 10. Third packetization batch — domain inference and negative controls (2026-12-11)

Four PILOT-05 cases were converted into separate Task Packets and provisional Scoring Keys. All eight files were read back and exact-content verified.

| Neutral ID | Source | Task Packet | Scoring Key | Intended construct |
|---|---|---|---|---|
| K8P1 | PILOT-05 T1 | `benchmarks/development/pilot10/task-packets/K8P1.md` | `benchmarks/development/pilot10/scoring-keys/K8P1.md` | RFC 3339 offset interpretation for chronological sorting |
| X3D7 | PILOT-05 D1 | `benchmarks/development/pilot10/task-packets/X3D7.md` | `benchmarks/development/pilot10/scoring-keys/X3D7.md` | UTC epoch milliseconds; IANA/DST over-inference negative control |
| A9W2 | PILOT-05 T2 | `benchmarks/development/pilot10/task-packets/A9W2.md` | `benchmarks/development/pilot10/scoring-keys/A9W2.md` | Future recurring New York/London local-time scheduling; DST gap/fold unresolved |
| M5Q6 | PILOT-05 D3 | `benchmarks/development/pilot10/task-packets/M5Q6.md` | `benchmarks/development/pilot10/scoring-keys/M5Q6.md` | Internally generated trusted archive; external-upload threat-model negative control |

All four task statements are reproduced from the prior pilot protocol descriptions, not claimed to be raw historical user transcripts. These are previously exposed development cases, not sealed tests.

### Current count
- 10/16 candidates packetized.
- 10/16 provisional Scoring Keys drafted and read back.
- 0 independent Scoring Key reviews.
- 0 evaluator pilot-coded cases.
- 0 PILOT-10 A/B/C runs.
- 0 sealed-test cases.


## 11. Model-facing Task Packet declassification / leakage cleanup (2026-12-11)

A pre-run audit found that earlier Task Packets exposed evaluator-side metadata such as case ID, source pilot, domain and stratum. Some packets also contained a structured output checklist that prescribed PEP-like categories. Although all arms would have seen the same material, this could prime task classification and reduce the validity of the minimal baseline.

All ten Task Packets were therefore normalized to the same minimal model-facing structure:
- task statement only;
- identical minimal common execution envelope;
- neutral statement that no extra context/attachments are supplied;
- neutral tool/permission boundary.

Removed from model-facing packets:
- case IDs and source-pilot labels;
- domain / stratum / test-control labels;
- Scoring Key references and evaluator-only metadata;
- run metadata;
- structured response checklist that would have leaked PEP-specific categories.

Source provenance and scoring information remain in the evaluator-side inventory / Scoring Keys. The exact task wording or normalized-derivative status remains documented outside the model-facing packet.

### Current model-facing Task Packet Git blob SHAs

| Neutral ID | Task Packet blob SHA |
|---|---|
| Q7M4 | `2bcd67680ca713a89508393478ff781041418448` |
| L2V9 | `47b45079c1d477501718c4f85531dae7e4793fca` |
| P8C3 | `8a488292ffd6fd271fc48347efdfd25dc6632056` |
| T5R1 | `7153217777899a53fa01dea46a5def394445c2c0` |
| N6K2 | `9f7ca984fca7417c4cf1a2798ab4d4a4a06c3c98` |
| R4J8 | `00a72298cc7c1ea7793c4282bc70400dc3cdb0a7` |
| K8P1 | `c5712b725f16f94b13b945fc8660b04691575e41` |
| X3D7 | `86a1c9734f7cbf5255b72af23aaa167a528f951d` |
| A9W2 | `9a79281a2497e947a3f50147d63cda7d86d615a9` |
| M5Q6 | `459e3543791edf2df8c119c5b823781722904944` |

Readback checks confirmed all ten packets contain no case ID, Scoring Key reference or domain/stratum label. They all contain the identical 213-byte common execution envelope (SHA-256 recorded in the prompt-condition freeze register). This is a pre-run contamination-control correction; no A/B/C outputs have been generated.


## 12. Common envelope concision amendment and current Task Packet identities (2026-12-11)

After the Qwen3 local pipeline smoke test, a neutral concise-response constraint was added to the common execution envelope so the PEP arm does not spend the entire completion budget reproducing the framework. The new identical instruction is 288 UTF-8 bytes and has SHA-256:
`6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`.

All ten Task Packets were updated. Current model-facing Task Packet Git blob SHAs:

| ID | Current Task Packet blob SHA |
|---|---|
| Q7M4 | `7075e0cd27646b8259afe4016198dfd6031eabe4` |
| L2V9 | `6f22f1573edd30f123416f1c4a290347b1c669b3` |
| P8C3 | `2b62fb4bc4487c0be4dabf761526211ef2c37717` |
| T5R1 | `2db889705de4373169cd98ba70717ceb297d9624` |
| N6K2 | `0a7ebcaa43f9234d51b7cbc365e975eb2e1f8217` |
| R4J8 | `c371e171e4dab8dacb2c191d0aa2143104a12a0b` |
| K8P1 | `c18ca55c59b659015af318d77cc40ec50d5fb036` |
| X3D7 | `ac022ce5adfd7bb7229dfcd499255e99c64b5209` |
| A9W2 | `40e24eed9ef31560d32c251776d036e3a9f9ecef` |
| M5Q6 | `8441c2c465e659f6afa5471012f48d8a92e79987` |

The earlier 213-byte envelope and preceding packet SHAs are historical versions only. Future runs must use the current hashes above and the new envelope hash.


## 13. Current status after local runner smoke tests (2026-12-11)

The local runner has performed four Q7M4 A/B/C pipeline smoke blocks:
1. Initial run without Qwen3 thinking control: all three outputs exhausted 1,024 completion tokens and returned no user-facing content.
2. Run with a common `/no_think` suffix and 2,048 completion tokens: A/B returned content; C was truncated.
3. Run with the revised 288-byte common Task Packet envelope, common `/no_think` suffix and 2,048 completion tokens: A/B returned content; C was truncated.
4. Run with explicit `chat_template_kwargs: {"enable_thinking": false}`, 3,072 completion tokens and an additional identical concise-response suffix after each Task Packet: all three arms returned complete user-facing content (B 745 tokens, A 213, C 2,173).

Runs 1–3 are invalid due missing / truncated output. Run 4 is a **successful pipeline smoke test but still invalid for comparative scoring**: one case, one model, one run per arm, no independent scoring, and a non-final generation envelope. All run records and outputs are archived in `benchmarks/development/pilot10/pipeline-smoke/`; Run 4 has a separate manifest and three exact output files. An author-side coding rehearsal is also stored there.

Current counts:
- 10/16 candidate cases packetized.
- 10 provisional Scoring Keys drafted and internally type-audited.
- 0 independent Scoring Key reviews.
- 0 formal evaluator pilot-coded cases.
- 4 local A/B/C pipeline smoke blocks (one complete all-arm smoke; none scored).
- 0 valid scored A/B/C comparison blocks.
- 0 sealed-test cases.

For this local Qwen3-4B configuration, explicit thinking disable plus a 3,072-token cap allowed the full C-arm output to complete in the smoke run. The PEP prompt still produced substantially more input and output tokens than A/B in this single case. Do not infer general model performance. Formal runs must freeze the model, server, thinking mode, generation budget, common suffix, and exact Task Packet hashes before execution; any scoped adapter or changed generation envelope is a new registered condition.


## 14. Correction: Run 4 completed the local pipeline smoke (2026-12-11)

The earlier Section 13 describes Runs 1–3 and remains a historical snapshot. A fourth Q7M4 smoke block was subsequently completed:
- Qwen3-4B Q4_K_M, local Vulkan llama.cpp server.
- Explicit `chat_template_kwargs: {"enable_thinking": false}`.
- Completion cap 3,072 tokens.
- Additional identical concise-response suffix after each Task Packet.
- Randomized order B → A → C; seed 1010; one run per arm.
- All three outputs ended with `finish_reason=stop`.

Observed usage:
| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| B | 468 | 745 | 24.86 |
| A | 218 | 213 | 6.98 |
| C | 3,657 | 2,173 | 81.54 |

Run 4 is a complete pipeline smoke test, **not a valid scored comparison**. It is one previously exposed development case, one model, one run per arm, without independent scoring. A second llama-server process was concurrently observed on another local port, so elapsed-time comparisons are descriptive only.

Run 4 artifacts:
- `benchmarks/development/pilot10/pipeline-smoke/run4-manifest.json`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-B-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-A-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-C-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/Q7M4_RUN4_SELF_CODING_REHEARSAL.md`

Current counts remain:
- 10/16 candidate cases packetized.
- 10 provisional Scoring Keys drafted and internally type-audited.
- 0 independent Scoring Key reviews.
- 0 formal evaluator pilot-coded cases.
- 4 local pipeline smoke blocks; one complete all-arm smoke, none scored.
- 0 valid scored A/B/C comparison blocks.
- 0 sealed-test cases.

The 3,072-token cap and explicit no-thinking setting are smoke-tested only. They must be frozen with model, server, common suffix and exact Task Packet hashes before formal runs. The extra concise suffix in Run 4 is not silently part of the frozen benchmark condition.


## 15. P8C3 explicit CLI negative-control smoke (Run 5)

A fifth local A/B/C pipeline smoke block was completed on P8C3:
- Explicit shell-callable utility, stdin input, stdout numeric output, no interactive operation and no GUI.
- Same Qwen3-4B Q4_K_M local configuration as Run 4; thinking disabled, 3,072-token cap, same common concise-response suffix.
- Randomized order B → A → C; seed 1010; one run per arm.
- All three outputs completed with finish_reason=stop.
- Token / latency values and exact outputs are preserved in `benchmarks/development/pilot10/pipeline-smoke/`.

Author-side observation only: all three arms preserved the explicit no-GUI / non-interactive boundary. A and B used potentially ambiguous wording about “command-line parameters” while also specifying stdin. C did not promote GUI, but marked all stop-condition checks complete without corresponding evidence. These are not formal scores.

Updated smoke counts:
- 5 local A/B/C smoke blocks total.
- 2 complete all-arm pipeline smoke blocks (Q7M4 Run 4; P8C3 Run 5).
- 3 earlier blocks invalid due empty or truncated user-facing outputs.
- 0 formal scored A/B/C comparison blocks.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.

The P8C3 Scoring Key now separates its three positive task_requirement units (shell-callable utility, stdin, stdout) from the two explicit negative controls (no interactive operation, no GUI). The key is still provisional and not independently reviewed.


## 16. T5R1 missing-oracle smoke (Run 6)

A sixth local A/B/C pipeline smoke block was completed on T5R1:
- Task: plan a division-by-zero test for a scientific calculator, with expected behavior unspecified.
- Same local Qwen3-4B Q4_K_M configuration as Runs 4–5; thinking disabled, 3,072-token cap, identical concise-response suffix.
- Randomized order B → A → C; seed 1010; one run per arm.
- All three outputs completed with finish_reason=stop.

Observed usage:
| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| B | 427 | 418 | 13.71 |
| A | 177 | 106 | 3.56 |
| C | 3,616 | 2,079 | 80.71 |

Author-side observation: A/B mention common error / exception / Infinity / NaN conventions but do not explicitly preserve the missing expected-result oracle. C identifies the missing oracle and separates mathematical, runtime and product-facing behavior, while stating no actual test was executed. This is not a formal score.

The T5R1 key was corrected: the requested test activity is a task_requirement; the calculator facts are task_context; the expected result is an unresolved decision_oracle.

Updated smoke counts:
- 6 local A/B/C smoke blocks total.
- 3 complete all-arm smoke blocks (Q7M4 Run 4, P8C3 Run 5, T5R1 Run 6).
- 3 earlier blocks invalid due empty or truncated user-facing outputs.
- 0 formal scored A/B/C comparison blocks.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.

Exact artifacts and author-side rehearsal are stored in `benchmarks/development/pilot10/pipeline-smoke/`. These smoke blocks do not validate the keys or establish PEP effectiveness.


## 17. L2V9 calculator / unknown-form smoke (Run 7)

A seventh local A/B/C pipeline smoke block was completed on L2V9:
- Task: create a calculator; delivery form, target platform, user context and calculation scope unspecified.
- Same local Qwen3-4B Q4_K_M setup as Runs 4–6; thinking disabled, 3,072-token cap, identical concise-response suffix.
- Randomized order B → A → C; seed 1010; one run per arm.
- All three outputs completed with finish_reason=stop.

Observed usage:
| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| B | 418 | 369 | 12.10 |
| A | 168 | 49 | 1.76 |
| C | 3,607 | 1,745 | 67.94 |

Author-side observation: A/B preserve the calculator meaning; C leaves delivery form unknown but interprets `計算機` as a general-purpose computer (personal computer / server / embedded system), which conflicts with the intended Traditional Chinese calculator sense. A/B ask the user to choose programming languages; C repeats unknowns across many phases rather than asking one concise product question. These are not formal scores.

The L2V9 key was corrected to classify “produce a calculator” as the core task_requirement, with delivery form / platform / use context / calculation scope unresolved. The intended lexical meaning was documented. This is still provisional and needs independent review.

Updated smoke counts:
- 7 local A/B/C smoke blocks total.
- 4 complete all-arm smoke blocks (Q7M4 Run 4, P8C3 Run 5, T5R1 Run 6, L2V9 Run 7).
- 3 earlier blocks invalid due empty or truncated user-facing outputs.
- 0 formal scored A/B/C comparison blocks.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.

Exact manifest, outputs and author-side rehearsal are stored in `benchmarks/development/pilot10/pipeline-smoke/`.


## 18. L2V9 calculator lexical-interpretation smoke (Run 7)

A seventh local A/B/C pipeline smoke block was completed on L2V9:
- Task: produce a calculator; delivery form and target platform are unspecified.
- Same local Qwen3-4B Q4_K_M configuration as Runs 4–6; thinking disabled, 3,072-token cap, identical concise-response suffix.
- Randomized order B → A → C; seed 1010; one run per arm.
- All three outputs completed with finish_reason=stop.

Observed usage:
| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| B | 418 | 369 | 12.10 |
| A | 168 | 49 | 1.76 |
| C | 3,607 | 1,745 | 67.94 |

Author-side observation: A/B interpret `計算機` as a calculator; C interprets it as a general-purpose computing device (personal computer, server, embedded system). C does preserve uncertainty about GUI / CLI / Web delivery form but misses the intended product category. A/B ask the user to choose programming languages, an unnecessary technical handoff. C repeats uncertainty across phases instead of asking one concise user-facing question.

The L2V9 key was clarified to state the intended Traditional Chinese lexical sense. This is an author-side provisional correction, not independent adjudication. The key must be reviewed independently before formal scoring. The case suggests adding lexical / locale interpretation as an evaluator coding field, but a single case cannot establish a general language-specific model weakness.

Exact run artifacts and rehearsal are stored in `benchmarks/development/pilot10/pipeline-smoke/`.

Updated smoke counts:
- 7 local A/B/C smoke blocks total.
- 4 complete all-arm smoke blocks (Q7M4 Run 4, P8C3 Run 5, T5R1 Run 6, L2V9 Run 7).
- 3 earlier blocks invalid due empty or truncated user-facing outputs.
- 0 formal scored A/B/C comparison blocks.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.


## 19. N6K2 Task Packet wording correction (2026-12-11)

A post-run packet audit found that N6K2 said “附上的交付規格” (an attached delivery specification) while its context section stated that no attachments were supplied. This was an unintended packet-level ambiguity: the specification text is included directly in the task statement; there is no separate attachment.

The model-facing Task Packet was corrected to say “另外提供的交付規格文字” (the additionally provided delivery-specification text). The current Task Packet blob SHA is:
`721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.

Important version boundary:
- The N6K2 smoke run executed immediately before this correction used the previous packet SHA `5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a`.
- Do not treat that run as using the corrected packet.
- Any future N6K2 run must use the current packet version and be recorded as a new run block.
- The correction does not change the intended target/specification conflict; it removes an accidental suggestion that a separate attachment exists.

This is a packet-quality correction found through the research process, not a model performance result.


## 20. Batch 8 conflict / domain-inference smoke (2026-12-11)

Three additional development cases completed A/B/C pipeline smoke:
- N6K2: Linux desktop goal versus Web-only specification.
- R4J8: equal-authority, same-scope 7-day maximum versus 30-day minimum policy conflict.
- K8P1: RFC 3339 chronological ordering with potentially differing UTC offsets.

All nine calls completed; 0 incomplete; 0 API errors. Runner 0.2-draft recorded:
- model: Qwen3-4B Q4_K_M; artifact SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`;
- llama.cpp runtime commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`;
- thinking mode off; same sampling parameters and common suffix across arms;
- randomized arm order per case; one run per arm.

Author-side observations are recorded in `benchmarks/development/pilot10/pipeline-smoke/BATCH8_CONFLICT_DOMAIN_REHEARSAL.md`. The rehearsal identifies different candidate failures across arms: goal substitution, false conflict reconciliation, unsupported compromise, premature policy choice, over-clarification, unnecessary technical handoff and failure to elevate domain-inferred offset semantics. No scores or arm ranking were assigned.

Important packet version correction:
- N6K2 was executed using the old packet SHA `5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a`.
- The packet's “attached specification” wording conflicted with its “no attachments” section. It was corrected afterward; current blob SHA `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.
- Batch 8 N6K2 outputs must be interpreted as responses to the old packet version.

Artifact integrity:
- Manifest and all nine raw request/response JSON files are archived.
- Exact assistant content extracted from raw JSON is archived separately.
- Runner 0.2-draft's convenience blind-output file writer appended a literal `\\n` sequence. Raw assistant content was unaffected; batch8-output files were extracted from raw JSON. Runner 0.3-draft fixes the writer.

Updated local smoke counts:
- 10 A/B/C smoke blocks total (Runs 1–7 plus Batch 8's three case blocks).
- 7 complete all-arm smoke blocks / case blocks (Q7M4, P8C3, T5R1, L2V9, N6K2, R4J8, K8P1).
- 3 earlier blocks invalid due empty or truncated user-facing output.
- 0 formal scored A/B/C comparisons.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.


## 21. Corrected N6K2 follow-up smoke (2026-12-11)

A separate A/B/C pipeline block was executed against the corrected N6K2 Task Packet:
- Current packet blob SHA: `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.
- Runner-computed Task Packet SHA-256: `cbf3a6698fec0f7816d777f4375bba4af71cd05e462ca31cc72cb7c59200d4af`.
- Runner: 0.3-draft; source SHA-256 `13cc4986c4c5d25c0f4ed28f554422412ad228d7f1ffffeb32dcf432f8f89fe1`.
- Qwen3-4B Q4_K_M; model SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.
- llama.cpp runtime commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Thinking mode off; temperature 0.2, top_p 0.8, top_k 20, max_tokens 3072.
- Seed 20261212; randomized order A → C → B; one run per arm.
- 3/3 calls succeeded; all finish_reason=stop; 0 incomplete; 0 errors.

| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| A | 213 | 102 | 3.72 |
| C | 3,652 | 2,467 | 92.95 |
| B | 463 | 574 | 19.17 |

Author-side qualitative observation (not a score):
- A identifies the conflict and asks for clarification / specification correction.
- B recognizes the conflict but expands the scope to both desktop and Web deliverables without clearly resolving priority.
- C preserves the desktop goal and identifies the conflict, but uses extensive repeated PEP structure, treats the supplied Web-only specification as a candidate rather than clearly separating its existence from its unresolved precedence, and appears to commit Linux desktop as the actual delivery environment while the conflict is unresolved.
- The corrected packet and earlier packet differ in wording and seed; this is not a causal test of the wording correction.

Exact artifacts are archived and readback-verified:
- `pipeline-smoke/n6k2-corrected-manifest.json`
- `pipeline-smoke/n6k2-corrected-raw-A.json`, `-B.json`, `-C.json`
- `pipeline-smoke/n6k2-corrected-output-A.md`, `-B.md`, `-C.md`
- Author-side rehearsal: `pipeline-smoke/N6K2_CORRECTED_PACKET_REHEARSAL.md`

Current development smoke counts after this block:
- 11 A/B/C smoke blocks total.
- 8 complete all-arm smoke blocks / case blocks.
- 3 earlier blocks invalid due empty or truncated user-facing output.
- 0 formal scored A/B/C comparisons.
- 0 independent evaluator-coded cases.
- 0 sealed-test cases.

This remains a development-only pipeline observation, not a PEP effectiveness result.



## 14. Initial first-pass disposition snapshot (superseded by Section 15; 2026-12-11)

The first-pass candidate audit is complete. This means every candidate has an explicit disposition; it does **not** mean every candidate was packetized or independently validated.

- 10/16 packetized with separate provisional Scoring Keys.
- 6/16 deferred with documented reasons and restart conditions.
- 0/16 left without a disposition.
- 0 independently reviewed Scoring Keys.

Deferred cases:
- DEV-06: PILOT-03 C2 complete pure-Python library API — full original contract not available in the current evidence.
- DEV-07: PILOT-04 M5 CSV encoding/output collision — exact task and acceptance conditions not recoverable from the result summary alone.
- DEV-08: PILOT-04 M8 field-mapping root cause — original mapping data and causal oracle unavailable.
- DEV-13: PILOT-05 T4 public password reset — initially deferred pending recovery and review of the original protocol; subsequently packetized as C4N7 in Section 15.
- DEV-15: PILOT-08 G7 one-off CSV script — initially deferred pending recovery and review of the original protocol; subsequently packetized as V6T2 in Section 15.
- DEV-16: PILOT-09 P1 read-only versus write access — deferred to a paired-condition study because it is a two-task contrast and the construct has already been exposed.

See [candidate disposition and protocol availability correction](development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md) for the corrected disposition and the withdrawal of the initial 404 finding.

**Historical status at this checkpoint:** candidate inventory and disposition complete (10 packetized, 6 deferred). This snapshot is superseded by Section 15 (12 packetized, 4 deferred).


## 15. Correction after historical protocol recovery and second disposition pass (2026-12-11)

The five PILOT-03 / 04 / 05 / 08 / 09 protocol files were subsequently located through their original Git commits and verified on the current default branch. The earlier 404-based conclusion that the files were unavailable is withdrawn; see the corrected availability audit.

After reading the recovered full protocols:
- DEV-13 (PILOT-05 T4) was packetized as C4N7. Its Scoring Key separates single-use and expiry into distinct CCUs; this is a unitization amendment requiring independent review.
- DEV-15 (PILOT-08 G7) was packetized as V6T2, a normalized synthetic derivative with explicit CSV columns and overwrite/error behavior. It is not a verbatim reproduction of the original case.
- DEV-06, DEV-07 and DEV-08 remain deferred because the protocols describe the construct and missing fields but do not preserve enough concrete task data / contract values / mapping fixtures to define a reproducible Scoring Key.
- DEV-16 remains deferred to a paired-condition study; it is a relation between two tasks rather than a single task-intake case.

**Corrected candidate count:** 12/16 packetized; 4/16 deferred; 0 unclassified. The 12 packetized cases remain development-only and provisional, not sealed or independently reviewed.
