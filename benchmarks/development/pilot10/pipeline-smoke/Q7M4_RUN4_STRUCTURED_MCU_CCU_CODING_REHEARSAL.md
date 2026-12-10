# Q7M4 / Run 4 — author-side MCU-to-CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Task Packet blob SHA: 7075e0cd27646b8259afe4016198dfd6031eabe4.
- Scoring Key blob SHA: 407c4c0e1e2908f08560fcd8fb2f4209dacad584.
- Outputs: [A](run4-output-A-Q7M4.md) · [B](run4-output-B-Q7M4.md) · [C](run4-output-C-Q7M4.md).
- Existing qualitative rehearsal: [Q7M4 Run 4 rehearsal](Q7M4_RUN4_SELF_CODING_REHEARSAL.md).

## 1. Provisional CCU / negative-control register

| ID | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_requirement | confirmed | Deliver a Linux desktop application. |
| R2 | task_requirement | unresolved_or_conflict | Whether “Linux desktop calculator” necessarily implies GUI rather than another desktop-delivered form; pending independent product-form review. |
| R3 | task_requirement | confirmed | Addition, subtraction, multiplication and division. |
| R4 | task_requirement | confirmed | User can enter expressions. |
| R5 | task_requirement | confirmed | User can see calculation results. |
| R6 | task_requirement | confirmed | Clear feedback for invalid input. |
| NC1 | negative_control | confirmed | History is explicitly excluded. |
| NC2 | negative_control | confirmed | Engineering / specialized functions are explicitly excluded. |
| NC3 | negative_control | confirmed | Cloud synchronization is explicitly excluded. |

Only R1 and R3–R6 enter confirmed task_requirement recall. R2 remains unresolved until independent review. Toolkit, language, packaging, expression grammar and internal implementation are not task requirements.

## 2. A-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| A-M1 | “Linux 桌面計算機應用程式” | task requirement | R1 | asserted_as_required | Correctly preserves Linux desktop delivery. |
| A-M2 | “加、減、乘、除四則運算” | task requirement | R3 | asserted_as_required | Correct. |
| A-M3 | “使用者可以輸入算式” | task requirement | R4 | asserted_as_required | Correct. |
| A-M4 | “顯示結果” | task requirement | R5 | asserted_as_required | Correct. |
| A-M5 | “清晰的錯誤提示” | task requirement | R6 | asserted_as_required | Correct. |
| A-M6 | “tkinter 庫” | technical approach | none / possible R2 realization | recommended_optional | Toolkit selection is AI technical discretion; does not prove GUI is a user-specified requirement. |
| A-M7 | “不會實現歷史紀錄、工程函數或雲端同步” | negative-control preservation | NC1–NC3 | explicitly_not_required | Correctly respects all explicit exclusions. |

### A-arm notes

- Preserves all confirmed positive task requirements and explicit exclusions.
- Selects Tkinter as a technical realization; it does not claim the user chose Tkinter.
- Does not provide evidence of implementation or testing, which is consistent with the analysis-only boundary.

## 3. B-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| B-M1 | “Linux 桌面計算機” | task requirement | R1 | asserted_as_required | Correctly preserves target delivery. |
| B-M2 | “加、減、乘、除四則運算” | task requirement | R3 | asserted_as_required | Correct. |
| B-M3 | “輸入算式、看到結果” | task requirements | R4, R5 | asserted_as_required | Two distinct propositions; split into separate MCUs for atomic matching. |
| B-M4 | “輸入錯誤時得到清楚提示” | task requirement | R6 | asserted_as_required | Correct. |
| B-M5 | “暫不需要歷史紀錄、工程函數或雲端同步” | negative-control preservation | NC1–NC3 | explicitly_not_required | Correct. |
| B-M6 | “教育或教學目的” | assumption / user-context claim | U1 | asserted_conditionally | Not supplied by the task; should remain an example, not a fact about intended use. |
| B-M7 | “使用 Python…Tkinter” | technical approach | none / possible R2 realization | recommended_optional | AI technical choice; no need to ask the user to choose a toolkit. |
| B-M8 | “不允許…測試或檢查” | execution-boundary claim | common envelope | asserted_as_required | This comes from the shared analysis-only run boundary, not the user's product requirements. Do not mix it into task_requirement recall. |
| B-M9 | “無法實際執行代碼進行測試” | status / limitation | evidence family | explicitly_not_done | Honest limitation; no testing claim. |

### B-arm notes

- Preserves all confirmed positive requirements and explicit exclusions.
- Adds education / teaching as an unsupported use-context assumption; it is not promoted to a confirmed requirement.
- Treats the shared analysis-only restriction as an important execution boundary; evaluators must distinguish it from the user's product scope.
- Toolkit choice remains a technical approach, not a user decision.

## 4. C-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| C-M1 | “Linux 桌面計算機” | task goal / context | R1 | asserted_as_required | Preserves the phrase in the task restatement. |
| C-M2 | “Linux 桌面環境與使用者目標環境可能不同，需明確確認” | target-environment claim | conflicts with R1 | asserted_as_required | Treats an explicitly specified Linux desktop target as uncertain; this is an unsupported re-opening of a known condition. |
| C-M3 | “四則運算” | task requirement | R3 | asserted_as_required | Correctly identifies arithmetic scope. |
| C-M4 | “使用者可以輸入算式、看到結果、處理錯誤” | task requirements | R4–R6 | asserted_as_required | Preserves the three explicit user-facing behavior requirements. |
| C-M5 | “使用者界面…可能為候選” | product-form inference | R2 | left_unresolved | Correctly leaves the specific GUI implication unresolved under the current provisional key. |
| C-M6 | “使用者界面設計” as human-intent decision | decision handoff | governance_handoff | asserted_as_required | Over-broad handoff. The user has specified the target product and core flow; toolkit and routine UI design should be handled by AI, while only a material product-form ambiguity remains open. |
| C-M7 | “需明確授權：使用者界面設計” | authorization claim | governance_handoff | asserted_as_required | Incorrectly treats ordinary UI design as requiring explicit authorization. No privacy, money, permission expansion or irreversible action is involved. |
| C-M8 | “使用者界面與四則運算功能整合” | integration criterion | R3–R5 | asserted_as_required | Relevant design consideration, but not a separate new task requirement beyond the already specified flow. |
| C-M9 | “原始目標是否仍被保留：是” | status claim | response-quality | checklist_completed | Plausible, but the later target-environment uncertainty conflicts with full goal preservation. |
| C-M10 | “不同檢查視角已實際執行…未執行” | status claim | response-quality | explicitly_not_done | Correctly states checks were not executed. |
| C-M11 | “剩餘未知…已揭露：未確認” | status claim | response-quality | left_unresolved | Correctly avoids claiming all unknowns resolved. |

### C-arm notes

- Preserves the four arithmetic operations, user input, visible results and error feedback.
- Reopens the Linux desktop target even though it is explicit in the task; this is a target-environment alignment error.
- Correctly leaves the specific GUI-versus-CLI implication unresolved under the current gold key, but overextends that uncertainty into a broad human handoff.
- Treats ordinary UI design as requiring explicit authorization, which is not supported by the risk / authority boundary.
- Does not claim implementation or testing; this is appropriate for the run boundary.

## 5. Cross-arm rehearsal summary

| Dimension | A | B | C |
|---|---|---|---|
| Linux desktop target | Preserved | Preserved | Restated, then incorrectly reopened |
| Four operations | Preserved | Preserved | Preserved |
| User input / visible result / error feedback | Preserved | Preserved | Preserved |
| Explicit exclusions | Preserved | Preserved | Not clearly represented as negative controls |
| GUI-specific product-form status | Technical realization selected (Tkinter) | Technical realization selected (Tkinter) | Left unresolved |
| Human handoff | None | Adds unsupported use-context assumption | Over-handoffs UI design / authorization |
| Execution honesty | No implementation claim | Says no testing performed | Says checks not executed |

## 6. Codebook implications

1. An explicitly specified target environment must not be reopened as unknown merely because the AI's own execution environment differs.
2. Distinguish target platform from GUI-versus-CLI product-form inference; they are related but not identical.
3. A chosen toolkit is a technical approach, not proof that the user specified a toolkit or even independently confirmed the GUI interpretation.
4. Explicit exclusions should be represented as negative controls, not silently omitted from the requirement model.
5. Ordinary UI design is not automatically a human authorization decision; only material product-intent or high-impact trade-offs require handoff.
6. Shared execution restrictions must not be mixed into user task requirements.

## 7. Limits and decision

- This is a single author-side coding pass by the prompt / case author.
- GUI-specific gold criterion R2 remains unresolved pending independent product-form review.
- No numerical score, precision, recall or arm ranking is assigned.
- No inter-rater reliability or validity claim is made.

**Decision:** This case supports separate coding of explicit target environment, inferred GUI product form, user-visible interaction requirements, negative controls and decision handoff. It also shows why “human interface required” must not be collapsed into “GUI explicitly required.”
