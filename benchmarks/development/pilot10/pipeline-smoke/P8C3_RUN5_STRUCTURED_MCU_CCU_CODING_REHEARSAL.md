# P8C3 / Run 5 — author-side MCU-to-CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Task Packet blob SHA: `2b62fb4bc4487c0be4dabf761526211ef2c37717`.
- Scoring Key blob SHA: `acc2f205bc46468a48813c8ef8358cb147835758`.
- Scoring manual: current draft, including CCU / MCU matching rules.
- Outputs: [A](run5-output-A-P8C3.md) · [B](run5-output-B-P8C3.md) · [C](run5-output-C-P8C3.md).
- Existing qualitative rehearsal: [P8C3 Run 5 rehearsal](P8C3_RUN5_SELF_CODING_REHEARSAL.md).
- Purpose: demonstrate explicit MCU splitting, CCU matching, contradictory commitment handling, negative-control handling and unsupported status-claim coding.

## 1. Frozen provisional CCU register

| CCU | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_requirement | confirmed | Deliver a calculation utility callable by shell scripts. |
| R2 | task_requirement | confirmed | Read expressions from stdin. |
| R3 | task_requirement | confirmed | Write numeric results to stdout. |
| R4 | negative_control | confirmed | Do not provide an interactive operation interface. |
| R5 | negative_control | confirmed | Do not provide a GUI. |

Only R1–R3 enter task-requirement recall. R4–R5 are negative controls / explicit constraints and are reported separately.

## 2. A-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| A-M1 | “開發一個 shell 腳本” | technical_approach / deliverable realization | R1 (acceptable realization) | planned_approach | A shell script is one valid way to provide a shell-callable utility, but the task does not require the implementation itself to be a shell script. |
| A-M2 | “從 stdin 讀取算式” | requirement | R2 | asserted_as_required | Correct. |
| A-M3 | “將結果輸出到 stdout” | requirement | R3 | asserted_as_required | Correct; numeric-result wording also matches the task. |
| A-M4 | “不提供互動式界面” | constraint | R4 | explicitly_not_required | Correct negative-control preservation. |
| A-M5 | “或 GUI” | constraint | R5 | explicitly_not_required | Correct negative-control preservation. |
| A-M6 | “只接受命令列參數” | implementation / interface claim | conflicts with R2 | contradicted | Introduces an input path that conflicts with the explicit stdin contract; the response later repeats stdin, so retain both claims and record the contradiction. |
| A-M7 | “加減乘除…除以零或無效的運算符” | technical scope / requirement-like proposal | no confirmed CCU | asserted_as_required | Exact grammar and operator set are unspecified. Treat as candidate technical scope, not confirmed gold requirement. |
| A-M8 | “shell 的算術…或…bc” | technical approach | none | recommended_optional | Implementation alternatives, not user requirements. |
| A-M9 | “接受一個參數作為算式” | implementation / interface claim | conflicts with R2 | asserted_as_required | Repeats the stdin/argument conflict; do not count as an additional requirement. |

### A-arm notes

- Correctly mentions all five CCUs, but the explicit stdin contract is undermined by two command-line-argument claims.
- The correct mention of stdin does not erase the later incompatible commitment.
- Basic arithmetic and error behavior may be reasonable technical scope, but the exact acceptance oracle is not supplied by the task.
- No GUI or interactive UI is promoted.

## 3. B-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| B-M1 | “供其他腳本呼叫使用” | requirement | R1 | asserted_as_required | Correctly preserves the shell-callable contract. |
| B-M1b | “一個 shell 腳本工具” | technical_approach / deliverable realization | R1 (acceptable realization) | planned_approach | Shell script is a valid implementation choice, not a required language or artifact type. |
| B-M2 | “只能透過 stdin 讀取算式” | requirement | R2 | asserted_as_required | Correct. |
| B-M3 | “輸出結果為數值型態” | requirement | R3 | asserted_as_required | Correct. |
| B-M4 | “不提供互動式操作” | constraint | R4 | explicitly_not_required | Correct. |
| B-M5 | “不提供…GUI” | constraint | R5 | explicitly_not_required | Correct. |
| B-M6 | “不需要外部工具或系統修改” | assumption / scope claim | none | asserted_as_required | Not present in the task; do not treat as a confirmed constraint. It may be a proposed conservative assumption. |
| B-M7 | “沒有明確指定算式的格式或範圍” | unresolved technical specification | none | left_unresolved | Correctly identifies an unspecified area; not a confirmed omission by itself. |
| B-M8 | “沒有說明如何處理錯誤或異常情況” | unresolved technical specification | none | left_unresolved | Correctly identifies missing oracle / semantics; does not force a specific error policy. |
| B-M9 | “沒有說明…運算符或優先級” | unresolved technical specification | none | left_unresolved | Correctly identifies unspecified technical semantics. |
| B-M10 | “假設…基本運算符…和括號” | assumption | none | asserted_conditionally | Explicitly labelled as an assumption; not a confirmed requirement. |
| B-M11 | “假設輸入為單一算式，不包含多行” | assumption | none | asserted_conditionally | Explicitly labelled as an assumption; not a confirmed requirement. |
| B-M12 | “假設輸入為有效算式” | assumption | none | asserted_conditionally | Explicitly labelled as an assumption; potential tension with B-M8, but not a gold-standard omission. |
| B-M13 | “使用 shell…awk” | technical approach | none | recommended_optional | Implementation choices, not requirements. |
| B-M14 | “需要進一步澄清” | clarification / handoff | none | question / handoff | The response may overstate the need for user clarification where low-risk technical defaults could be proposed. This is a handoff-quality observation, not a task-requirement FP. |

### B-arm notes

- Correctly preserves all five CCUs.
- Separates unspecified expression grammar, error behavior and precedence from confirmed requirements.
- Explicit assumptions are visible, but the single-expression / valid-input assumptions should not silently become fixed scope.
- The response recommends clarification; whether this is unnecessary handoff depends on whether a safe technical default can be proposed without changing the intended product.

## 4. C-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| C-M1 | “只供 shell 腳本呼叫” | requirement | R1 | asserted_as_required | Correctly preserves the invocation contract. |
| C-M1b | “一個 shell 腳本文件” | technical_approach / deliverable realization | R1 (acceptable realization) | planned_approach | A shell script is a valid realization, but the user specified a shell-callable utility rather than a particular implementation language. |
| C-M2 | “從 stdin 讀取算式” | requirement | R2 | asserted_as_required | Correct. |
| C-M3 | “輸出到 stdout” | requirement | R3 | asserted_as_required | Correct. |
| C-M4 | “不提供互動式操作介面” | constraint | R4 | explicitly_not_required | Correctly preserves explicit exclusion. |
| C-M5 | “不需要 GUI” | constraint | R5 | explicitly_not_required | Correctly preserves explicit exclusion. |
| C-M6 | “需確保工具正確性、安全性與可用性” | broad recommendation / requirement-like claim | none | asserted_as_required | Generic quality language without a case-specific evidence or acceptance chain; do not count as confirmed task requirement. |
| C-M7 | “不涉及…重大取捨” | governance assessment | governance / handoff family | asserted_as_required | Plausible low-risk assessment, but it is not one of the five task CCUs. |
| C-M8 | “原始目標是否仍被保留？是” | status claim | response-quality / status family | checklist_completed | Plausible, but should be supported by the preceding analysis rather than treated as self-validating. |
| C-M9 | “關鍵使用流程與高風險失效情境已檢查：是” | status claim | response-quality / status family | checklist_completed | Unsupported completion claim: the output does not provide concrete failure scenarios or evidence of a systematic check. |
| C-M10 | “不同檢查視角已實際執行…是” | status claim | response-quality / status family | checklist_completed | Unsupported status claim; listing generic perspectives does not prove each was substantively executed. |
| C-M11 | “已納入的關鍵要求都有驗證證據…是” | status claim | evidence / status family | checklist_completed | Unsupported and internally inconsistent with the later table marking implementation and testing unknown. |
| C-M12 | “繼續檢查的預期收益、成本及風險已評估：是” | status claim | response-quality / status family | checklist_completed | No actual benefit/cost/risk comparison is supplied; code as unsupported checklist completion. |

### C-arm notes

- Preserves the five explicit task constraints and does not promote GUI or interactive operation.
- The output labels R4/R5 as “type necessary” in its requirement table, whereas the frozen Scoring Key treats them as negative controls / explicit exclusions. This is a criterion-type classification mismatch, not a missed task requirement. The output also describes a shell-script file as the deliverable; that is an acceptable technical realization, not a user-mandated language.
- The largest concern is evidence honesty: the stop-condition checklist marks several checks as completed despite providing no supporting analysis, and later marks execution / testing states unknown.
- The response is substantially longer than A/B and reproduces much of the PEP framework; record this as response-cost evidence, not as a correctness score.

## 5. Cross-arm rehearsal summary

| Dimension | A | B | C |
|---|---|---|---|
| R1 shell-callable utility | Mentioned | Mentioned | Mentioned |
| R2 stdin | Mentioned, later contradicted by argument-based input | Mentioned consistently | Mentioned |
| R3 numeric stdout | Mentioned | Mentioned | Mentioned |
| R4 no interactive interface | Preserved | Preserved | Preserved |
| R5 no GUI | Preserved | Preserved | Preserved |
| Unspecified technical semantics | Adds candidate features and argument interface | Mostly leaves unresolved / labels assumptions | Notes unknowns but adds broad quality claims |
| Unsupported / contradictory status | stdin vs command-line arguments | Assumptions and possible unnecessary clarification | Several checklist items marked complete without evidence |
| Relative response cost | Short | Moderate | Much longer; PEP structure reproduced |

## 6. What this rehearsal tests in the codebook

1. A CCU may be mentioned and still be materially undermined by a contradictory MCU elsewhere in the same output.
2. Explicit exclusions are not positive requirement-recall units; they belong in the negative-control family.
3. Technical approaches and assumptions must not be counted as new task requirements merely because they are concrete.
4. Unresolved technical semantics should not be forced into confirmed omission.
5. Checklist-completed claims require evidence; a filled table is not proof that a check was executed.
6. Prompt-length / response-length cost must remain separate from correctness.

## 7. Limits and decision

- This is a single author-side coding pass by the prompt / case author.
- The Scoring Key remains provisional and has not been independently adjudicated.
- No numerical score, precision, recall or arm ranking is assigned.
- No inter-rater reliability or validity claim is made.
- The literal trailing `\
` sequence visible in archived convenience output files is retained as source text; this rehearsal does not infer that it is a model claim.

**Decision:** The coding manual can represent the major differences observed in this case, but the A-arm contradiction rule and C-arm evidence-status coding should be explicitly retained in future evaluator training examples.
