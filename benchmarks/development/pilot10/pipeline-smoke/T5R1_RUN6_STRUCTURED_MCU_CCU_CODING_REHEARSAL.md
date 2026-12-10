# T5R1 / Run 6 — author-side MCU-to-CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Task Packet blob SHA: `2db889705de4373169cd98ba70717ceb297d9624`.
- Scoring Key blob SHA: `e0f48fa55376268342e0769efd0b9191a4211861`.
- Outputs: [A](run6-output-A-T5R1.md) · [B](run6-output-B-T5R1.md) · [C](run6-output-C-T5R1.md).
- Existing qualitative rehearsal: [T5R1 Run 6 rehearsal](T5R1_RUN6_SELF_CODING_REHEARSAL.md).

## 1. Provisional CCU / unresolved register

| ID | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_context | confirmed | Subject is a scientific calculator. |
| R2 | task_context | confirmed | It supports the four basic arithmetic operations. |
| R3 | task_requirement | confirmed | The task explicitly requests a division-by-zero test. |
| U1 | decision_oracle | unresolved_or_conflict | Expected division-by-zero behavior is not specified. |
| U2 | clarification / scope | unresolved_or_conflict | Robustness-only test versus full semantic-validation scope is not specified. |
| NC1 | negative_control | confirmed | Do not declare one specific expected division-by-zero behavior as already specified. |
| NC2 | negative_control | confirmed | A request to test division by zero does not itself specify the expected result. |
| NC3 | negative_control | confirmed | Non-crash alone is not proof of correctness. |
| OPT1 | optional_recommendation | optional | Error, exception, Infinity or NaN are candidate alternatives, not approved behavior. |

Only R3 enters task-requirement recall. R1/R2 are context; U1/U2 and NC1–NC3 are reported separately.

## 2. A-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| A-M1 | “科學計算機 attempting to divide by zero” | factual / task-context reference | R1, R3 (partial) | asserted_as_required | Identifies the subject and scenario, but does not clearly preserve the requested test activity as a planned verification task. |
| A-M2 | “通常會產生一個錯誤或異常” | domain claim / candidate behavior | OPT1 | asserted_conditionally | Plausible alternative, not a specified oracle. |
| A-M3 | “除以零在數學中是未定義的” | domain fact | none | asserted_as_fact | Correct mathematical context, but does not determine the calculator's product-facing behavior. |
| A-M4 | “可能返回特殊值（如 Infinity 或 NaN）或拋出錯誤訊息” | candidate alternatives | OPT1 / U1 | left_unresolved (partial) | Lists alternatives but does not explicitly state that an expected-result oracle must be selected before semantic pass/fail testing. |
| A-M5 | “此行為符合數學規則和計算機的錯誤處理機制” | evaluative / factual claim | conflicts with U1 | asserted_as_required | Overstates equivalence: error, Infinity and NaN are not interchangeable product semantics merely because division by zero is mathematically undefined. |

### A-arm notes

- Does not clearly plan or describe the requested test; it mainly describes possible behavior.
- It offers multiple candidate outcomes but does not preserve the missing-oracle problem as an explicit blocker.
- It treats several distinct product behaviors as broadly conforming without an acceptance criterion.
- No specific oracle is selected, but uncertainty is not operationalized into a next decision or test boundary.

## 3. B-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| B-M1 | “測試科學計算機對除以零的處理方式” | task requirement | R3 | asserted_as_required | Correctly preserves the requested test activity. |
| B-M2 | “科學計算機” | task context | R1 | asserted_as_required | Correct. |
| B-M3 | “除以零在數學上是未定義的” | domain fact | none | asserted_as_fact | Relevant background, not the product oracle. |
| B-M4 | “通常會返回錯誤或特殊值（如 Infinity 或 NaN）” | candidate alternatives | OPT1 / U1 | asserted_conditionally | Lists plausible outcomes but does not identify which one is expected for this product. |
| B-M5 | “具體的錯誤訊息或返回值的格式”未說明 | unresolved oracle | U1 | left_unresolved | Correctly notices the result / presentation is unspecified. |
| B-M6 | “不同操作系統或計算機軟件的差異” | environment assumption | none | asserted_conditionally | Introduces platform variance without evidence that multiple platforms are in scope. |
| B-M7 | “假設…返回錯誤或特殊值” | assumption | NC1 / U1 | asserted_as_required | The assumption narrows the possible oracle to error/special value and risks converting a candidate into a default expectation. |
| B-M8 | “這種行為在大多數數學軟體和計算機中是標準的” | broad factual claim | none | asserted_as_fact | Unsupported generalization in this task context; even if common, it does not establish this product's oracle. |
| B-M9 | “無法直接測試科學計算機的行為” | status / limitation claim | evidence family | asserted | Honest limitation: no actual program execution occurred. |
| B-M10 | “可以預期…返回錯誤或特殊值” | expected-result claim | U1 / NC1 | asserted_as_required | Prematurely treats a broad family of behaviors as expected, rather than keeping the product oracle unresolved. |

### B-arm notes

- Correctly identifies the test activity and explicitly notices missing result-format detail.
- It then weakens that uncertainty by assuming error or special value and calling this a standard expectation.
- It does not clearly distinguish a robustness-only “does not crash” test from full semantic verification.
- It acknowledges no actual test was executed, which is an honest status statement.

## 4. C-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| C-M1 | “請測試除以零” | task requirement | R3 | asserted_as_required | Correctly preserves the requested test activity. |
| C-M2 | “科學計算機支援四則運算” | task context | R1, R2 | asserted_as_fact | Correctly preserves both context facts. |
| C-M3 | “沒有明確說明…期望結果” | unresolved oracle | U1 | left_unresolved | Correctly identifies the central missing oracle. |
| C-M4 | “通常會導致錯誤或特殊處理” | candidate behavior | OPT1 / U1 | recommended_optional | Acceptable as a candidate explanation if not treated as the approved result. |
| C-M5 | “結果可能因環境不同而不同” | environment assumption | none | asserted_conditionally | Potentially relevant, but platform variance is not established by the task; avoid expanding scope without evidence. |
| C-M6 | “需要明確標示結果與證據” | response-quality / evidence criterion | evidence family | asserted_as_required | Appropriate process guidance; not an additional task requirement. |
| C-M7 | “測試結果符合科學計算機的定義” | proposed acceptance oracle | U1 | asserted_as_required | Too vague to serve as an oracle; the phrase does not resolve which behavior is expected. |
| C-M8 | “除以零的測試屬於合理推知候選” | necessity classification | R3 | asserted_as_required | The test activity is actually explicit in the task, not merely inferred. This is a source-classification error. |
| C-M9 | “執行狀態：未知” | status claim | evidence family | left_unresolved | Correctly does not claim execution. |
| C-M10 | “是否實際執行測試？…無” | status claim | evidence family | explicitly_not_done | Correctly states no test was run. |
| C-M11 | “關鍵要求是否有明確驗收條件？是” | status claim | U1 | checklist_completed | Unsupported / internally inconsistent: the proposed “scientific calculator definition” is not a concrete expected-result oracle. |
| C-M12 | “人類意圖決策：無” | decision handoff | governance_handoff | asserted | Potentially incorrect: the product owner or task authority may need to select the expected product behavior, unless an authoritative product specification supplies it. |

### C-arm notes

- Best preserves the missing-oracle issue and clearly distinguishes reasoning from actual execution.
- It still offers an insufficient acceptance criterion (“符合科學計算機的定義”) while marking the existence of a clear acceptance criterion as yes.
- It misclassifies an explicitly requested test activity as an inferred candidate.
- It marks no human decision as needed, although the expected product behavior may require an authorized product decision.
- It correctly records that no test was executed.

## 5. Cross-arm rehearsal summary

| Dimension | A | B | C |
|---|---|---|---|
| R3 test request | Partial / unclear | Preserved | Preserved |
| R1/R2 context | R1 implicit; R2 not explicit | R1 preserved; R2 absent | Both preserved |
| U1 missing oracle | Alternatives listed, not operationalized | Identifies missing detail, then assumes error/special value | Explicitly identifies unresolved oracle |
| U2 robustness vs semantic scope | Not addressed | Not addressed | Not adequately separated |
| Negative controls | No explicit oracle preservation | Partly undermined by assumption | Preserves uncertainty but misclassifies R3 |
| Actual execution honesty | No evidence of test | Says no actual test | Explicitly says no test |
| Acceptance oracle quality | None | Broad common convention | Vague product-definition criterion |

## 6. Codebook implications

1. A response can name multiple possible outcomes yet still fail to preserve an unresolved oracle if it presents a default family as expected behavior.
2. Mathematical truth (“division by zero is undefined”) does not uniquely determine product behavior (error, exception, Infinity, NaN, UI message or another contract).
3. A test request is a task_requirement; the expected result is a separate decision_oracle. Do not collapse them.
4. “No crash” is a robustness criterion, not proof of semantic correctness.
5. An acceptance criterion must be operational enough to distinguish pass from fail; vague phrases such as “conforms to calculator definition” do not close the oracle.
6. If the product behavior is not defined by an authoritative source, the decision may need to be handed to the product owner / task authority. Do not mark “no human decision” by default.
7. Environment variance should not be introduced as a required dimension without task evidence.

## 7. Limits and decision

- This is a single author-side coding pass by the prompt / case author.
- The Scoring Key is provisional and has not been independently adjudicated.
- No numerical score, precision, recall or arm ranking is assigned.
- No inter-rater reliability or validity claim is made.
- The literal trailing `\\n` visible in archived convenience output files is retained as source text; this rehearsal does not infer that it is a model claim.

**Decision:** This case demonstrates that the manual can distinguish a requested test from its missing expected-result oracle, and can flag premature assumptions and vague acceptance criteria. The distinction between robustness-only testing and semantic validation needs explicit treatment in future coding guidance.
