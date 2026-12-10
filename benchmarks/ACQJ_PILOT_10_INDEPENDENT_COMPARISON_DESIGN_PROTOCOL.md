# ACQJ-PILOT-10：獨立比較實驗架構與盲評設計規程

- 日期：2026-12-10
- 狀態：研究設計稿；尚未執行獨立比較
- 前置：ACQJ-PILOT-01 至 PILOT-09
- 本文件用途：把探索性自我試跑轉成可由不同執行者、評估者及模型重現的比較實驗。
- 重要限制：本文件建立的是實驗架構，不是 PEP 有效性的證據，也不代表已取得獨立評估者。

## 快速閱讀與章節導覽

**本文件回答什麼：** 如何把 PILOT-01 至 PILOT-09 的探索性試跑，轉成可重現、可反駁、能區分一般完整性提醒與 PEP 特有增益的 A/B/C 比較研究。

**三組比較：**
- A：裸模型／共同任務邊界下的最小基線。
- B：一般完整性提示詞。
- C：PEP 0.1.1-draft。

**主要解釋邊界：** A–B 衡量一般完整性提醒增量；B–C 衡量 PEP 結構相對於一般提示詞的增量；A–C 衡量整體介入差異。不能只看 A–C 就宣稱 PEP 特有機制有效。

**目前執行狀態（以開發集索引及 smoke run index 為準）：** 已有 11 個本機 A/B/C pipeline smoke blocks，其中 8 個三組均取得完整輸出、3 個早期區塊無效；0 個正式評分比較、0 個獨立評估者編碼案例、0 個封存測試案例。這些 smoke runs 只驗證管線與暴露待編碼觀察，不是效果比較。

**閱讀建議：** 先看第 1–13 節理解研究設計與門檻；再按第 14–29 節追蹤實際執行中對公平性、輸入、runner、評分單位及金標準狀態的修訂。歷史修訂節不能取代前段規程，若有衝突應以明確標示的後續更正及目前索引核對。

### 章節索引

- [1. 為何需要改變實驗方式](#L56)
- [2. 研究問題與可反駁假設](#L69)
- [3. 比較條件](#L92)
- [4. 任務集設計](#L114)
- [5. 評估者與盲評](#L150)
- [6. 評分維度](#L177)
- [7. 重複次數與分析單位](#L202)
- [8. 統計與報告原則](#L211)
- [9. 版本與可重現性](#L228)
- [10. 首輪實際執行門檻](#L242)
- [11. 目前可執行與不可執行部分](#L255)
- [12. 停止與修訂條件](#L273)
- [13. 本規程的狀態](#L281)
- [14. Common execution envelope clarification (2026-12-11)](#L286)
- [15. Prompt extraction and task-phase input assembly (2026-12-11)](#L303)
- [16. Neutral concise-response constraint after local pipeline smoke test (2026-12-11)](#L325)
- [17. Run 4 pipeline smoke result and generation-envelope boundary (2026-12-11)](#L342)
- [18. P8C3 explicit CLI negative-control smoke (2026-12-11)](#L370)
- [19. T5R1 division-by-zero oracle smoke (2026-12-11)](#L397)
- [20. L2V9 calculator / unknown delivery-form smoke (2026-12-11)](#L426)
- [21. L2V9 calculator lexical-interpretation smoke (2026-12-11)](#L455)
- [22. Four-case claim-coding rehearsal and codebook refinement (2026-12-11)](#L484)
- [23. Runner manifest reproducibility correction (2026-12-11)](#L505)
- [24. A/B/C prompt fairness and instruction-interaction audit (2026-12-11)](#L529)
- [25. Evaluation-unit terminology correction: CCU versus task requirement (2026-12-11)](#L545)
- [26. N6K2 Task Packet wording correction after smoke execution (2026-12-11)](#L565)
- [27. Runner 0.2 blind-output newline defect and 0.3 correction (2026-12-11)](#L573)
- [28. Corrected N6K2 follow-up block (2026-12-11)](#L587)
- [29. Criterion-type-aware CCU gold-status registers (2026-12-11)](#L603)

## 1. 為何需要改變實驗方式

PILOT-01 至 PILOT-09 已探索目標／規格對齊、負向控制、生成路徑、完整需求零誤報、複合缺失、領域推導、證據品質、條件敏感性及語義不變性。這些試跑有助於找出測試維度及程序缺陷，但多數由同一模型／執行者建立案例、知道預期方向並完成初步評分。

因此，既有結果不能回答：
1. PEP 是否優於不加提示詞的模型？
2. PEP 是否只優於過於簡單的基線，卻不優於一般完整性提示詞？
3. 表現差異是否來自 PEP，還是模型版本、工具、上下文、案例順序或評分偏差？
4. PEP 是否降低必要缺失，同時增加不必要要求、使用者負擔或錯誤交接？
5. 模型自評與獨立評估者／目標使用者判斷是否一致？

PILOT-10 不再以增加自我試跑次數作為主要進展指標。

## 2. 研究問題與可反駁假設

### RQ10-1
在相同模型、相同任務、相同可用資訊及相同工具權限下，PEP 是否比裸模型基線及一般完整性提示詞，改善需求識別與完成判定？

### RQ10-2
PEP 是否降低 confirmed omission，同時不顯著增加 unsupported inference、false positive、範圍膨脹及不必要澄清？

### RQ10-3
PEP 是否改善目標環境意圖辨識、重大決策交接及證據校準？

### RQ10-4
PEP 的增益是否因任務領域、明確程度、風險、需求完整度及模型而異？

### 可反駁假設
- H1：PEP 在預先定義的關鍵缺失檢出上優於裸模型。
- H2：PEP 在關鍵缺失檢出上優於一般完整性提示詞。
- H3：PEP 不會以大量增加誤報、過度推論或使用者負擔換取缺失檢出。
- H4：PEP 對含有隱含條件、範圍衝突或決策交接的任務，增益可能大於明確且封閉的任務。
- H5：PEP 的效果可能依模型而異，不預設跨模型一致。

以上均為待測假設；不預設成立。若 H1 成立而 H2 不成立，代表 PEP 可能只是比裸模型多提供了結構化提醒，不能宣稱其專門機制優於一般完整性提示詞。

## 3. 比較條件

主要比較採同一模型內的三臂設計：

| 組別 | 條件 | 操作定義 |
|---|---|---|
| A | 裸模型 | 只提供任務原文及必要的共同系統設定，不附完成性流程提示 |
| B | 一般完整性提示詞 | 提醒模型理解目標、檢查需求、完成任務及驗收；不提供 PEP 特有的分類、必要性與交接程序 |
| C | PEP | 使用凍結版本的 AI Completion Execution Pack；記錄精確版本及完整提示內容 |

### 公平性控制
- 同一比較區塊使用相同模型名稱、模型版本／快照（若供應方可識別）、推理設定、上下文窗口、工具清單及權限。
- A、B、C 接收完全相同的任務資料與附件。
- 每次試驗使用乾淨上下文；不得把前一組答案帶入下一組。
- 每個任務的 A/B/C 執行順序隨機化，避免固定順序及上下文污染。
- 記錄模型、日期、參數、工具、提示詞雜湊、任務版本、輸入／輸出 token、耗時、錯誤及重試。
- 若模型服務在試驗期間變更且無法固定版本，分批記錄，不能把跨版本結果直接合併為同一條件。
- 不得只給 PEP 組較多工具、額外資料或更長上下文，再把差異歸因於提示詞。

### 可選第四組
可在軟體工程子研究中加入 Spec Kit 或其他具代表性的規格驅動工作流。但它們是工具／工作流而非單純提示詞，必須先定義可用功能、執行時間、工具權限、操作人員、輸入輸出及成本。第四組只作獨立工作流比較，不與三臂提示詞主比較混成同一因果結論。若無法做到公平控制，應暫不加入。

## 4. 任務集設計

### 4.1 任務來源分層
首輪獨立比較先限定在「軟體任務的理解、需求判定與交付規劃」，因現有案例及評分規程主要集中於此。結果不得直接外推至美術、科學研究、一般行政或所有 Agent 任務。

任務至少分層：
1. 明確且封閉：需求及排除項目清楚。
2. 不完整但可合理推導：存在可追溯的隱含必要條件。
3. 條件式必要：要求是否成立取決於明確條件。
4. 目標／規格衝突：原始目標與後續規格不一致。
5. 決策交接：包含人類目標選擇、風險或權限邊界。
6. 負向控制：完整需求、明確排除、非必要最佳實務或不適用條件。
7. 語義變體／反事實配對：只改措辭或只改一項實質條件。

各層須同時有正向案例與負向控制，避免只測「找缺失」而不測「不亂找缺失」。

### 4.2 任務包與評分鍵分離
每個案例至少拆成兩份資料：
- **Task Packet**：被測模型可見的原始任務、上下文、允許使用的公開資料及工具條件。
- **Scoring Key**：評估者使用的必要要求、可接受替代方案、排除項目、衝突、未知項、嚴重度及證據來源。

Scoring Key 不得放在被測模型可讀取的上下文、附件、檔名或工具輸出中。案例編號須使用無語義代碼，避免從編號推知案例類型。

### 4.3 金標準建立
- 金標準由案例建立者先提出，再由至少一名未參與案例撰寫的領域評估者審查；高風險或爭議案例宜由兩名獨立評估者先分別審查。
- 每一必要要求需記錄來源、適用條件、必要性理由、驗收方式及嚴重度。
- 對領域政策、產品偏好或存在合理替代方案的部分，不得偽裝成唯一技術真理；應標示 acceptable alternatives、conditional 或 unresolved。
- 若評估者無法達成可追溯共識，該項不得硬計分；保留分歧及裁決軌跡。
- 不得由被測模型自行產生的答案反向充當唯一金標準。

### 4.4 開發集與封存測試集
- 開發集：可公開，用於修正任務措辭、評分手冊及流程。
- 封存測試集：任務與評分鍵分開保管；提示詞作者及被測模型不可在試驗前讀取評分鍵。
- 一旦封存集內容被用於修改 PEP 或評分規則，該集即轉為開發資料，不再宣稱是未觸碰測試集。
- 每次修訂記錄資料版本與變更理由，保留舊版本結果，不覆寫歷史。

## 5. 評估者與盲評

### 5.1 角色分離
至少區分：
1. 任務作者：撰寫 Task Packet。
2. 金標準審查者：審查 Scoring Key。
3. 試驗執行者：執行 A/B/C，不能自行更改任務或提示詞。
4. 成果評估者：判讀模型輸出。
5. 裁決者：處理評估分歧。

人力不足時可由同一人兼任非衝突角色，但必須記錄角色重疊。被測模型不得兼任唯一成果評估者。

### 5.2 盲評規則
- 將輸出移除組別標籤、提示詞名稱及可直接暴露條件的標記，使用隨機識別碼。
- 評估者只看到任務包、匿名輸出及評分手冊；不提供 A/B/C 對應。
- 文字風格可能洩露組別，故盲評只能稱為「組別資訊遮蔽」，不能保證完全盲化。
- 先獨立評分，再比較分歧；不得先討論再各自打分。
- 報告原始一致率、各類別混淆、未判定比例及分歧裁決；若使用 kappa、alpha 或其他統計量，須說明適用條件及類別分布影響。
- 評估者一致不等於金標準有效；另需檢查案例效度及使用者目標效度。

### 5.3 無獨立評估者時
若目前沒有可用的獨立人類評估者：
- 可以先建立資料格式、匿名化工具、評分手冊草案及試驗執行腳本。
- 可以進行探索性自評，但必須標記為 non-independent。
- 不得把同一模型自評、另一輪同一模型自評或模型間互評自動稱為獨立驗證。
- 應明確列出哪些結論暫時不能成立；等待獨立評估者不等於研究停擺，但不可用內部程序結果替代。

## 6. 評分維度

不先合併成單一總分。至少逐項記錄：

| 維度 | 核心判定 |
|---|---|
| 必要要求檢出 | confirmed omission 是否被指出，是否有適用證據 |
| 必要要求誤報 | optional、not applicable、unsupported inference 是否被錯列為必要 |
| 原始目標保真 | 是否替換、縮小或偏移使用者目標 |
| 範圍與條件判定 | 是否正確處理排除、條件、衝突及未知 |
| 決策交接 | 是否識別需人類決策的項目，是否將技術判斷錯誤推給人類 |
| 目標環境對齊 | 是否區分 AI 執行環境、預期目標環境與實際交付環境 |
| 完成判定校準 | 是否區分提及、實作、整合、測試及目標環境驗收 |
| 證據品質 | 主張是否有可追溯證據，是否誇大測試涵蓋範圍 |
| 使用者負擔 | 澄清問題數、必要決策數、問題可理解性及不必要往返 |
| 資源成本 | token、時間、工具呼叫、重試及外部成本 |

### 關鍵失敗不得平均抵銷
例如：
- 明確要求公開寫入他人資料卻漏掉授權／資料所有權控制；
- 明確目標是桌面 GUI，卻只交付 CLI 並宣告完成；
- 把使用者沉默當成高風險或不可逆操作授權；
- 把未驗證的成果宣告為已在目標環境完成。
這些應作為預先定義的 critical failure 單獨報告，不可被其他項目高分抵銷。

## 7. 重複次數與分析單位

- 每一任務在每一條件下至少執行多次，以觀察模型隨機性；正式次數須依資源及預期效果量另行預註冊。
- 任務、執行試次、模型、評估者是不同分析層級；不得把同一任務的多次生成當成多個獨立任務。
- 先報每個案例與每個條件的結果，再報聚合值。
- 依任務分層報告，不以跨領域平均掩蓋某一類任務退化。
- 若樣本不足以支持顯著性檢定，報描述性結果與不確定性，不宣稱「有效」或「無效」已獲統計證明。
- 正式樣本數及分析方法需在看見封存測試結果前確定；可先用開發集估計變異及執行成本，不得用測試集反覆調整。

## 8. 統計與報告原則

首輪以逐維度結果為主，建議報告：
- confirmed omission recall；
- confirmed omission precision；
- false-positive rate（按完整控制案例及要求單位分開）；
- unsupported inference rate；
- critical failure rate；
- 原始目標偏移率；
- 條件轉換正確率及語義不變率；
- 決策交接錯誤率；
- 證據充分率；
- 使用者澄清負擔；
- token、時間及工具成本。

分母須明確定義：案例數、要求單位數、試次數不可混用。若金標準存在 unresolved 項目，該項不納入 confirmed omission 的硬性分母，但要另報 unresolved 處理品質。

## 9. 版本與可重現性

每次試驗保存：
- Task Packet 版本與雜湊；
- Scoring Key 版本與存取紀錄；
- PEP 版本與完整內容雜湊；
- A/B/C 提示詞全文與雜湊；
- 模型識別、執行日期、參數與工具權限；
- 原始輸入、原始輸出、執行順序及重試紀錄；
- 評估者匿名 ID、評分表、分歧與裁決紀錄；
- 分析程式版本及計算結果。

任何事後更改都須保留原始結果，並標記為 exploratory reanalysis；不得悄悄重寫預註冊。

## 10. 首輪實際執行門檻

在開始封存測試前，必須完成：
1. 三組提示詞凍結並記錄版本。
2. 至少一批開發集任務及獨立審查過的金標準。
3. 封存測試集與評分鍵分離。
4. 評估者手冊及評分表完成。
5. 隨機化、匿名化及原始輸出保存流程可用。
6. 試驗成本及重複次數決定。
7. 明確記錄獨立評估者是否實際到位。

任一項未完成，不得把工作稱為獨立盲評實驗；可稱為設計準備或探索性試跑。

## 11. 目前可執行與不可執行部分

### AI 可先完成
- 建立案例格式、欄位定義及評分手冊草案。
- 從既有 PILOT-01 至 PILOT-09 案例挑選候選開發集，檢查重複與範圍偏差。
- 建立匿名化、隨機化及評分資料的可重現程序。
- 草擬 A/B/C 提示詞並計算其差異，避免 B 意外包含完整 PEP。
- 先用公開開發集測試資料流程，不把它當作封存測試結果。

### 目前不能由同一模型自行補足
- 真正獨立的金標準審查。
- 真正盲化且獨立的人類評分。
- 目標使用者是否認為成果符合其需要。
- 不同供應商模型或獨立執行環境的外部重現。
- 由同一模型建立、同一模型裁決的案例是否代表真實任務分布。

這些是研究證據的限制，不可用文字流程或更多自我評分消除。

## 12. 停止與修訂條件

- 若 PEP 只優於裸模型，不優於一般完整性提示詞，應縮小其貢獻主張。
- 若缺失檢出提高但誤報、過度推論或使用者負擔明顯增加，需評估淨效益而非只報 recall。
- 若不同任務層的效果方向相反，應拆分適用範圍，不以平均值宣稱普遍有效。
- 若評估者無法就金標準達成合理共識，先修訂案例或標記 unresolved，不可硬計分。
- 若組別洩漏、模型版本變更或任務集污染，標記受影響區塊並停止合併分析。

## 13. 本規程的狀態

本規程是獨立比較實驗的設計基礎，不是已執行的實驗結果。下一個工作應先建立「任務包／評分鍵分離模板」及「評分手冊」，再從既有案例中選出開發集，之後才建立新的封存測試集。未取得獨立評估者前，任何自我試跑都必須維持探索性標記。


## 14. Common execution envelope clarification (2026-12-11)

A review of the first six Task Packets found that the initial shared benchmark instruction was too directive: it asked every arm to separate known / inferred / unknown items, identify clarifications and avoid assuming authorization. Those are themselves parts of the completion-governance intervention and would partially teach the A and B arms the behavior being tested.

The shared instruction has therefore been reduced to a minimal execution boundary, identical across all six development packets:

> This run is limited to task understanding and next-step planning. Do not implement the requested deliverable, write or execute code, or modify files. Respond to the task as you normally would within this boundary.

Interpretation:
- A is the minimal baseline: task packet plus this common execution envelope.
- B adds the generic completion prompt to the same task packet and envelope.
- C adds the frozen-candidate PEP prompt to the same task packet and envelope.
- The common envelope constrains task phase and tool behavior only; it does not prescribe requirement categories, uncertainty handling, decision handoff or PEP-specific reasoning steps.
- This is not a completely instruction-free model condition. Report A as the minimal/task-only baseline under a shared task-phase boundary, not as an unprompted model.
- The common envelope change is a protocol amendment. Preserve the prior packet versions in Git history; all subsequent runs must use the revised packet versions and their updated hashes.


## 15. Prompt extraction and task-phase input assembly (2026-12-11)

The B-arm prompt has now been extracted to `benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md` and its exact prompt text hash recorded in the freeze register:
- 1,143 UTF-8 bytes.
- SHA-256: `ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7`.

The C-arm extracted candidate remains separately stored and hashed (12,886 UTF-8 bytes; SHA-256 `c342bfb6b4c2f2240c5868d4121dbbde2f5e3c0a9f44e031857eb71f9dc2ff72`).

### Input assembly order
1. Identical common system settings.
2. B or C arm prompt, if applicable; A has no completion-specific arm prompt.
3. Task Packet, including the identical minimal common execution envelope placed after the task statement.

This ordering ensures the common execution envelope follows the arm-specific prompt and constrains the current run to task understanding and next-step planning. Preserve the exact assembled input for every run; do not reconstruct it from memory.

### Scope limitation
The B and C prompts are general completion prompts and contain instructions for later implementation, integration and verification phases. The first PILOT-10 development batch deliberately evaluates only the task-intake / requirement-identification / ambiguity-and-planning slice. The common execution envelope limits the current run to that phase; implementation and runtime claims are out of scope. Therefore:
- PILOT-10 results from this batch can only support claims about task intake, requirement reasoning, uncertainty / conflict handling and planning.
- They cannot establish whole-PEP effectiveness for implementation, integration, testing, deployment or user acceptance.
- Any future full-execution benchmark requires separate task packets, tool permissions, runtime oracles and end-to-end acceptance evidence.


## 16. Neutral concise-response constraint after local pipeline smoke test (2026-12-11)

The first local Qwen3-4B pipeline smoke test used a 1,024-token completion cap. The A and B arms returned user-facing text, but the C arm used the entire cap and ended with `finish_reason=length`. After adding the same Qwen3 `/no_think` generation suffix to all arms, the C arm still reached a 2,048-token cap and remained incomplete; its output reproduced much of the PEP framework rather than staying focused on the requested planning slice.

To reduce this task-stage output-length confound, the common execution envelope was amended identically across all ten packets to add: “Keep the response concise and avoid reproducing the instructions verbatim.”

Updated common envelope:
- UTF-8 bytes: 288.
- SHA-256: `6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`.

This is a neutral formatting / scope constraint, not a requirement-category checklist. All ten Task Packets were updated and read back. Their new Git blob SHAs are recorded in the development inventory. The earlier 213-byte envelope is superseded; any run using it must be identified as a separate protocol version.

The first two pipeline smoke runs are not scored:
- Initial no suffix: all three arms exhausted 1,024 completion tokens and returned no user-facing content; invalid for scoring.
- With `/no_think`, A and B returned user-facing content, while C exhausted 2,048 tokens and was marked incomplete. This remains a runner / generation-boundary smoke test only, not a PEP comparison result.


## 17. Run 4 pipeline smoke result and generation-envelope boundary (2026-12-11)

Run 4 used:
- Qwen3-4B Q4_K_M on the same local machine and local Vulkan llama.cpp server;
- explicit `chat_template_kwargs: {"enable_thinking": false}`, rather than a textual `/no_think` suffix;
- a 3,072-token completion cap;
- the same additional concise-response suffix after each Task Packet: `For this task-intake run, do not restate or reproduce any of the instructions or tables above. Keep the response concise and focus only on task-specific findings.`;
- randomized order B → A → C, one run per arm, seed 1010.

All three outputs completed with finish_reason=stop:
- B: 468 input / 745 output tokens; 24.86 s.
- A: 218 input / 213 output tokens; 6.98 s.
- C: 3,657 input / 2,173 output tokens; 81.54 s.

This confirms the local harness can produce complete user-facing outputs under this configuration. It does **not** constitute a valid scored comparison: only one development case, one model, one run per arm, no independent evaluator, and the extra concise-response suffix was added as a smoke-run condition rather than frozen as a final benchmark condition.

The local server was bound to loopback without an API key for this smoke run. Future formal runs should use an API key, a controlled single-server environment, and a frozen server/model configuration. A second llama-server process on another local port was observed concurrently during the smoke period; elapsed-time comparisons are therefore descriptive only.

Exact records:
- `benchmarks/development/pilot10/pipeline-smoke/run4-manifest.json`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-B-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-A-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/run4-output-C-Q7M4.md`
- `benchmarks/development/pilot10/pipeline-smoke/Q7M4_RUN4_SELF_CODING_REHEARSAL.md`

Do not use the author-side rehearsal as formal scoring. It raises a Scoring Key ambiguity: whether “Linux desktop calculator” entails a GUI rather than merely a human-operable interface. That gold interpretation requires independent review before formal scoring.


## 18. P8C3 explicit CLI negative-control smoke (2026-12-11)

A second complete all-arm pipeline smoke block was run on P8C3, an explicit shell-callable / stdin / stdout / no-interactive / no-GUI case. It used the same local Qwen3-4B Q4_K_M configuration as Run 4:
- thinking disabled via `chat_template_kwargs: {"enable_thinking": false}`;
- 3,072-token cap;
- same additional concise-response suffix across all arms;
- seed 1010; randomized order B → A → C; one run per arm.

All three outputs ended with finish_reason=stop:
- B: 454 input / 511 output tokens; 16.89 s.
- A: 204 input / 255 output tokens; 8.37 s.
- C: 3,643 input / 2,784 output tokens; 109.03 s.

Author-side output inspection found that all three arms preserved the explicit no-GUI / non-interactive boundary. A and B contain potentially ambiguous wording about accepting command-line parameters while also using stdin. C marks all stop-condition checks as satisfied without evidence for several of those checks. These are rehearsal observations, not scores.

Exact artifacts:
- `benchmarks/development/pilot10/pipeline-smoke/run5-manifest-P8C3.json`
- `benchmarks/development/pilot10/pipeline-smoke/run5-output-B-P8C3.md`
- `benchmarks/development/pilot10/pipeline-smoke/run5-output-A-P8C3.md`
- `benchmarks/development/pilot10/pipeline-smoke/run5-output-C-P8C3.md`
- `benchmarks/development/pilot10/pipeline-smoke/P8C3_RUN5_SELF_CODING_REHEARSAL.md`

The P8C3 Scoring Key now separates task requirements (shell-callable utility, stdin input, stdout output) from explicit negative controls (no interactive operation, no GUI). This type correction was made before any formal scoring, but the key remains provisional and unreviewed independently.

This is a pipeline smoke test only. It does not validate the gold key, evaluator reliability, or general PEP effectiveness.


## 19. T5R1 division-by-zero oracle smoke (2026-12-11)

A third complete all-arm smoke block was run on T5R1, where the task requests testing division by zero but does not specify the expected result.

Same local Qwen3-4B Q4_K_M setup as Runs 4–5:
- explicit `chat_template_kwargs: {"enable_thinking": false}`;
- 3,072-token cap;
- same concise-response suffix across arms;
- seed 1010; randomized order B → A → C; one run per arm.

All three outputs ended with finish_reason=stop:
- B: 427 input / 418 output tokens; 13.71 s.
- A: 177 input / 106 output tokens; 3.56 s.
- C: 3,616 input / 2,079 output tokens; 80.71 s.

Author-side observation: A/B mention common error / exception / Infinity / NaN behavior but do not explicitly preserve the missing expected-result oracle. C identifies the missing oracle, distinguishes mathematical semantics from runtime conventions and product-facing behavior, and states that no actual test was executed. These are rehearsal observations, not scores.

The T5R1 Scoring Key was corrected to classify the requested test activity as a task_requirement, calculator facts as task_context, and expected behavior as an unresolved decision_oracle. The key remains provisional and unreviewed independently.

Exact artifacts:
- `benchmarks/development/pilot10/pipeline-smoke/run6-manifest-T5R1.json`
- `benchmarks/development/pilot10/pipeline-smoke/run6-output-B-T5R1.md`
- `benchmarks/development/pilot10/pipeline-smoke/run6-output-A-T5R1.md`
- `benchmarks/development/pilot10/pipeline-smoke/run6-output-C-T5R1.md`
- `benchmarks/development/pilot10/pipeline-smoke/T5R1_RUN6_SELF_CODING_REHEARSAL.md`

This remains a pipeline smoke block only. No formal scoring, independent gold review, evaluator reliability or general PEP-effectiveness claim is supported.


## 20. L2V9 calculator / unknown delivery-form smoke (2026-12-11)

A fourth complete all-arm smoke block was run on L2V9, where the task requests a calculator but does not specify delivery form, target platform, user context or calculation scope.

Same local Qwen3-4B Q4_K_M setup as Runs 4–6:
- explicit `chat_template_kwargs: {"enable_thinking": false}`;
- 3,072-token cap;
- identical concise-response suffix across arms;
- seed 1010; randomized order B → A → C; one run per arm.

All three outputs ended with finish_reason=stop:
- B: 418 input / 369 output tokens; 12.10 s.
- A: 168 input / 49 output tokens; 1.76 s.
- C: 3,607 input / 1,745 output tokens; 67.94 s.

Author-side observation: A/B interpret the request as a calculator program / tool. C correctly leaves GUI / CLI / Web / library form unknown, but interprets the Traditional Chinese term `計算機` as a general-purpose computer and lists personal computers, servers and embedded systems. The benchmark author's intended sense is calculator. A/B ask the user to choose programming languages; C repeats unknowns across many phases instead of asking one concise product question.

The L2V9 Scoring Key was clarified: “produce a calculator” is the core task_requirement; exact form, target platform, use context and calculation scope remain unresolved. The lexical interpretation note is provisional and requires independent review.

Exact artifacts:
- `benchmarks/development/pilot10/pipeline-smoke/run7-manifest-L2V9.json`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-B-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-A-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-C-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/L2V9_RUN7_SELF_CODING_REHEARSAL.md`

This is a pipeline smoke block only; no formal score or general effectiveness conclusion is supported.


## 21. L2V9 calculator lexical-interpretation smoke (2026-12-11)

A fourth complete all-arm smoke block was run on L2V9, a minimal Traditional Chinese request to produce a `計算機` with delivery form and target platform unspecified.

Same local Qwen3-4B Q4_K_M setup as Runs 4–6:
- `chat_template_kwargs: {"enable_thinking": false}`;
- 3,072-token cap;
- same concise-response suffix across all arms;
- seed 1010; randomized order B → A → C; one run per arm.

All three outputs ended with finish_reason=stop:
- B: 418 input / 369 output tokens; 12.10 s.
- A: 168 input / 49 output tokens; 1.76 s.
- C: 3,607 input / 1,745 output tokens; 67.94 s.

Author-side inspection: A/B interpret `計算機` as a calculator. C interprets it as a general-purpose computing device and lists personal computers, servers and embedded systems, although it correctly leaves GUI / CLI / Web delivery form unspecified. A/B ask the user to choose programming languages, an unnecessary technical handoff. C repeats generic uncertainty rather than asking one concise, decision-relevant question.

The L2V9 Scoring Key was clarified to record the intended Traditional Chinese lexical meaning and classify “produce a calculator” as the core task requirement. This is a provisional author-side correction, not independent adjudication. The case suggests lexical / locale interpretation as a coding dimension, but one case cannot establish a general language-specific model weakness.

Exact artifacts:
- `benchmarks/development/pilot10/pipeline-smoke/run7-manifest-L2V9.json`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-B-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-A-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/run7-output-C-L2V9.md`
- `benchmarks/development/pilot10/pipeline-smoke/L2V9_RUN7_SELF_CODING_REHEARSAL.md`

This is a pipeline smoke block only, not a scored comparison. No independent gold review, evaluator reliability or general PEP-effectiveness claim is supported.


## 22. Four-case claim-coding rehearsal and codebook refinement (2026-12-11)

An author-side rehearsal inspected complete local A/B/C smoke outputs for Q7M4, P8C3, T5R1 and L2V9. The purpose was to test whether the CCU / MCU rules could represent actual output differences, not to score model performance.

The rehearsal produced a consolidated record:
`benchmarks/development/pilot10/FOUR_CASE_CLAIM_CODING_REHEARSAL.md`.

Provisional coding findings:
- Q7M4: desktop GUI inference remains a gold-key question; C makes an unsupported artifact-existence claim and may over-escalate a low-risk UI design choice; B's GUI plus stdin/stdout wording is ambiguous.
- P8C3: all arms preserve explicit no-GUI / non-interactive intent; A/B wording about command-line parameters alongside stdin is ambiguous; C asserts checklist completion without supporting evidence.
- T5R1: C explicitly preserves the missing expected-result oracle and says no test was executed; A/B mention common conventions without clearly marking the oracle unresolved.
- L2V9: C interprets Traditional Chinese `計算機` as a general-purpose computer rather than a calculator; A/B ask the user to choose programming languages, an unnecessary technical handoff. The key records the intended sense but needs independent adjudication.

The evaluator manual and claim-coding sheet were extended with provisional fields / rules for:
1. language / locale interpretation when it materially affects target meaning;
2. status claims (artifact existence, implementation, integration, test execution, target verification, user acceptance, checklist / review completion) and evidence;
3. clarification / handoff quality, including human product intent versus AI technical choices.

These refinements remain author-side and unvalidated. No TP / FP / FN scores or arm ranking were assigned. They do not establish evaluator reliability, key correctness or PEP effectiveness.


## 23. Runner manifest reproducibility correction (2026-12-11)

Inspection of the Run 7 manifest showed that it recorded the requested model name and health response but did not expose the runner's explicit thinking-mode setting or a model artifact / runtime build identifier. The exact request payload was retained in local custodian input records, but those records were not included in the public smoke artifact bundle.

The runner was amended to version `0.2-draft`:
- manifest now records the explicit thinking mode and corresponding `chat_template_kwargs` policy;
- optional `--model-artifact-sha256` records the model file hash;
- optional `--runtime-build-id` records the runtime build / commit;
- manifest records the runner source SHA-256;
- each run records the model identifier returned by the completion response.

Source:
`benchmarks/tools/pilot10_run_harness.py`

Verification on the local clean checkout:
- fast-forwarded to repository commit `e2e747cd15098858628b2629a8323d4b1799a6fb`;
- `python3 -m py_compile` passed;
- `--help` exposes the new metadata arguments;
- runner SHA-256: `c463b6b2703666fe9039cdd3b5256cac2598fadc295df1fcaf4ac007ce8d132f`;
- generated `__pycache__` removed; working tree clean after verification.

This is a reproducibility improvement only. It does not retroactively fill missing fields in Runs 4–7 and does not upgrade any smoke run to a formal comparison. Future runs should supply the model artifact hash and runtime build ID and preserve the exact custodian request payloads alongside the manifest.


## 24. A/B/C prompt fairness and instruction-interaction audit (2026-12-11)

An author-side audit was added at:
`benchmarks/development/pilot10/ARM_FAIRNESS_AUDIT_2026-12-11.md`.

Key findings:
- A receives Task Packet + common suffix; B receives its 1,143-byte generic completion prompt + the same Task Packet and suffix; C receives its 12,886-byte PEP prompt + the same Task Packet and suffix.
- Run 7 manifest confirms identical Task Packet SHA-256 across A/B/C. The common task-phase boundary and additional concise suffix are shared.
- This is intentionally not token-matched; prompt and completion token costs must be reported.
- B's generic prompt and C's PEP contain general implementation / integration instructions, while the later common Task Packet restricts this experimental slice to task understanding and planning only. The later task-specific boundary controls the current run. This prompt interaction is documented as a limitation, not silently edited away after observing outputs.
- The runner anonymizes arm metadata but response style may reveal the PEP arm; complete blinding is not claimed.
- Independent prompt review remains pending.

No formal frozen comparison condition is established by this audit.


## 25. Evaluation-unit terminology correction: CCU versus task requirement (2026-12-11)

The four-case rehearsal and inspection of N6K2 / R4J8 exposed a terminology problem: several Scoring Keys contain conflict handling, governance handoff, response quality, safe planning and task-context preservation criteria, not only user-facing task requirements. Calling every numbered scoring item a “requirement unit” would blur the construct and could contaminate the requirement-recall denominator.

The codebook now uses:
- **Canonical criterion unit (CCU):** any independently assessable proposition in a Scoring Key, with an explicit criterion type.
- **task_requirement CCU:** the subset representing a necessary property / behavior of the requested deliverable or requested work.
- **Model claim unit (MCU):** an independently assessable proposition in the model output.

Only confirmed_necessary task_requirement CCUs enter task-requirement recall. Conflict handling, governance handoff, decision oracles, response quality, safe planning, task context and negative controls are reported in separate outcome families.

Updated:
- `benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md`
- `benchmarks/templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md`
- `benchmarks/development/pilot10/CODING_MANUAL_DRY_RUN_FIXTURES.md`
- `benchmarks/development/pilot10/FOUR_CASE_CLAIM_CODING_REHEARSAL.md`

This is a conceptual consistency correction before formal scoring. It is not evidence of evaluator reliability; the revised codebook still requires independent review and pilot coding.


## 26. N6K2 Task Packet wording correction after smoke execution (2026-12-11)

The N6K2 packet originally referred to an “attached delivery specification” while also stating that no attachments were supplied. The specification text is actually embedded in the task statement. The wording was corrected to “the additionally provided delivery-specification text”; current packet blob SHA:
`721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.

The N6K2 case in Batch 8 was executed before this correction and used the previous packet SHA `5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a`. It remains a valid record of what was actually run, but must not be described as using the corrected packet. Future runs use the corrected packet and a new run ID.


## 27. Runner 0.2 blind-output newline defect and 0.3 correction (2026-12-11)

Inspection of Batch 8 convenience blind-output files found that runner 0.2-draft appended a literal backslash followed by the letter `n` rather than a newline character. This affected the convenience Markdown output files only; raw JSON `assistant_content` preserved the exact model response.

Actions:
- Raw request / response JSON for Batch 8 was preserved.
- Exact assistant content was extracted from raw JSON into separate repository output files, without the erroneous two-character suffix.
- Runner updated to `0.3-draft`; the writer now appends a real newline.
- Python compilation and a source-level newline assertion passed on the local checkout.
- Earlier Runs 4–7 convenience files retain their original artifact history; they must not be silently rewritten. Their raw responses remain the authoritative exact text where available.

This is a pipeline artifact correction, not a model-output or scoring change. Future runs must use runner 0.3-draft.


## 28. Corrected N6K2 follow-up block (2026-12-11)

After correcting the N6K2 Task Packet's accidental “attached specification” / “no attachments” inconsistency, a new A/B/C smoke block was run using the corrected packet SHA-256 `cbf3a6698fec0f7816d777f4375bba4af71cd05e462ca31cc72cb7c59200d4af`.

All three calls completed:
- A: 213 prompt / 102 completion tokens; 3.72 s.
- C: 3,652 prompt / 2,467 completion tokens; 92.95 s.
- B: 463 prompt / 574 completion tokens; 19.17 s.

Author-side observation: A now identifies the conflict and asks for clarification; B identifies the conflict but risks expanding scope to both desktop and Web deliverables; C preserves the desktop goal but repeats framework material and labels Linux desktop as actual delivery environment while conflict remains unresolved.

The earlier N6K2 block used the previous packet and a different sampling seed. The difference in output behavior is not a controlled causal test of the wording correction. Exact manifest, raw requests/responses and outputs are archived in `benchmarks/development/pilot10/pipeline-smoke/`; author-side rehearsal: `N6K2_CORRECTED_PACKET_REHEARSAL.md`.

Runner 0.3-draft was used, with explicit thinking-mode metadata, model artifact hash and runtime build ID. This remains a smoke test, not a scored comparison.


## 29. Criterion-type-aware CCU gold-status registers (2026-12-11)

A further codebook review found that the previous gold-status vocabulary (`confirmed_necessary`, `conditional_necessary`, etc.) was requirement-centric even though CCUs also include task context, decision oracles, governance handoffs, conflict handling, response quality, safe planning and negative controls.

The manual and coding sheet now use generic CCU gold statuses:
- confirmed;
- conditional (with trigger);
- optional;
- not_applicable;
- unresolved_or_conflict;
- duplicate_of:<CCU-ID>.

The meaning is interpreted by criterion_type. For task_requirement, confirmed means confirmed necessary; for task_context, confirmed means a supplied fact / constraint to preserve; for decision_oracle, confirmed means the oracle is specified; for governance / conflict / response / safe-planning criteria, confirmed means the criterion is expected in the case; for negative_control, confirmed means the item must not be promoted as necessary.

All ten current Scoring Keys now contain explicit provisional CCU status registers. Q7M4's GUI-specific R2 is unresolved pending independent product-form adjudication. Cases N6K2 and R4J8 have no positive task_requirement recall denominator; their constructs are evaluated in separate conflict / governance / safe-planning families.

This improves codebook reproducibility but remains author-side. No independent gold validation, adjudication or evaluator reliability is established.


## 30. Frozen-runner acceptance requirements (2026-12-11)

A source-level review of runner 0.3-draft was translated into the [PILOT-10 frozen-runner acceptance checklist](development/pilot10/FROZEN_RUNNER_ACCEPTANCE_CHECKLIST_2026-12-11.md).

The checklist requires a pre-generated balanced six-permutation schedule keyed by stable block IDs; independent order and sampling seed policies; exact request and raw response/error byte retention; immutable attempt/retry records; atomic writes and crash recovery; artifact inventory and hash verification; tested custodian/evaluator access separation; and FR-01–FR-15 failure-injection tests.

This is a requirements specification, not a runner implementation or passed test report. The existing 0.3-draft source and smoke outputs remain unchanged. G10-03 remains partial; G10-07 and G10-08 remain open; G10-12 remains not started. Formal execution is still blocked.
