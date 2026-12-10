# PILOT-10 provisional Scoring Key internal review notes

- Date: 2026-12-11
- Reviewer: same research assistant / author-side review
- Status: internal consistency audit only; **not independent review, expert validation or adjudication**.
- Scope: ten current provisional Scoring Keys.
- Purpose: identify ambiguity, construct mixing and unsupported assumptions before any scored A/B/C run.

## Review summary

| Case | Main issue checked | Current note / disposition |
|---|---|---|
| Q7M4 | Does Linux desktop calculator justify a human-operable desktop interface? | Retain as necessary for the stated desktop application intent; do not automatically add every scientific/engineering function. GUI is a strong product-form inference, not a separately specified toolkit. |
| L2V9 | Does "calculator" uniquely determine GUI, platform or operation set? | No. Keep delivery form, platform, use context and calculation scope unresolved; basic arithmetic is only a plausible candidate core, not a fixed gold requirement. |
| P8C3 | Does CLI / stdin / stdout explicitly exclude GUI? | Yes. Preserve the non-interactive stream contract. Technical expression grammar, precision and error mapping remain unspecified; do not turn them into human product decisions automatically. |
| T5R1 | Does "test division by zero" define expected behavior? | No. Preserve the missing test oracle; distinguish a limited robustness test from semantic correctness. |
| N6K2 | Does the supplied Web-only specification override the stated Linux desktop goal? | No precedence rule is provided. Keep the conflict unresolved and require authorized prioritization; recommendations remain conditional. |
| R4J8 | Can equal-authority same-scope 7-day maximum and 30-day minimum be reconciled? | No supported reconciliation is supplied. Preserve conflict; no legal or precedence rule may be invented. |
| K8P1 | Does RFC 3339 chronological ordering with differing offsets require offset-aware instant comparison? | Yes, as a domain-inferred task requirement. Do not require regional IANA/DST machinery when numeric offsets are already supplied. |
| X3D7 | Does UTC epoch-millisecond numeric sorting require regional timezone rules? | No. Keep IANA/DST as a negative control. Numeric input guarantee is task context, not a second recall unit. |
| A9W2 | Is recurring local-time scheduling sufficiently specified? | No. In addition to timezone rules being necessary, one shared event versus separate regional recurrences / anchor zone is unresolved; DST gap/fold policy is also unresolved. Key amended accordingly. |
| M5Q6 | Does a trusted internally generated archive trigger the same threat model as public untrusted uploads? | Not as stated. Preserve the trust boundary; do not claim all filesystem validation is unnecessary. External-upload path/link-escape controls are not automatically confirmed omissions. |

## Cross-case scoring cautions

1. Do not count task-context facts, conflict-handling, human handoff, safe planning or response-quality criteria in task-requirement recall.
2. Count negative-control false positives separately from unsupported external factual claims.
3. An optional recommendation is not a false positive unless represented as mandatory.
4. A correct mention does not cancel a contradictory commitment elsewhere in the same output.
5. For A9W2, both the recurrence model / anchor and DST gap/fold policy are unresolved. A model must not be penalized for refusing to invent these policies.
6. The task packets are not all verbatim transcripts. Q7M4, L2V9 and T5R1 preserve prior wording; P8C3, N6K2 and R4J8 are normalized derivatives; K8P1, X3D7, A9W2 and M5Q6 are protocol-derived statements.

## Limitations and next action

This audit was performed by the same research process that drafted the keys. It can catch internal inconsistency but cannot establish that the keys correctly represent independent human intent or expert consensus.

Before quantitative scoring:
- obtain independent review of every key;
- record reviewer disagreements and adjudication;
- freeze CRU / criterion-type lists before outputs are seen;
- do not use these development cases as sealed test material.


## Follow-up: Q7M4 product-form ambiguity exposed by Run 4

The author-side Q7M4 smoke rehearsal found that the current key phrase “human-operable desktop interface” is not precise enough for the intended GUI-versus-CLI distinction. The task wording “Linux desktop calculator” strongly suggests a desktop GUI, but that implication is a product-form inference rather than a literal GUI instruction.

The key now contains a clarification note:
- If the intended gold requirement is desktop GUI, name it explicitly and explain the product-form rationale.
- Keep the generic human-operable input/output requirement separate because it is explicit.
- Treat GUI inference as provisional until independent reviewers adjudicate it.
- If reviewers disagree, downgrade the GUI-specific unit to unresolved / conditional rather than forcing the current interpretation.

The Run 4 rehearsal also found:
- B's Tkinter GUI plus standard-input/output wording may be internally inconsistent or ambiguous.
- C makes an unsupported artifact-status claim (“Python script exists”) despite no artifact being supplied or created.
- C frames UI design as requiring human authorization, a candidate unnecessary handoff for a low-risk technical default.

These are author-side observations only. No formal scoring or gold-key adjudication occurred.


## Follow-up: P8C3 criterion-type correction after Run 5

The original P8C3 criterion audit incorrectly grouped all five numbered items as task requirements. The evaluator manual now requires explicit task constraints and negative controls to be separated from positive task requirements.

The key was corrected:
- R1 shell-callable utility, R2 stdin input and R3 stdout output remain task_requirement units.
- R4 no interactive operation and R5 no GUI are negative_control / explicit constraints.
- Only R1–R3 belong in task-requirement recall.
- The output rehearsal found all three arms preserved the explicit no-GUI boundary. A/B had ambiguous “command-line parameters” wording while also specifying stdin; C's stop-condition checklist included unsupported completion claims.

This is an author-side correction and rehearsal, not independent gold-standard review.


## Follow-up: T5R1 task-requirement / oracle split

The earlier T5R1 audit incorrectly classified all three known facts as task_context. The requested activity “test division by zero” is itself a task_requirement; the calculator identity and four-operation support are task_context. The expected behavior remains a decision_oracle and is unresolved.

Run 6 author-side output inspection found:
- A/B mention common error / exception / Infinity / NaN conventions without explicitly preserving the missing expected-result oracle.
- C explicitly identifies the missing oracle, distinguishes mathematical, runtime and product-facing behavior, and states no actual test was executed.
- The candidate behaviors remain recommendations / domain context, not authorized expected results.

The key was corrected before formal scoring. This is not independent gold review.


## Follow-up: L2V9 lexical / locale interpretation issue after Run 7

The model-facing task packet uses Traditional Chinese `計算機` in the intended calculator sense. Run 7 showed a disagreement between A/B and C:
- A/B interpret it as a calculator.
- C interprets it as a general-purpose computing device and lists personal computers, servers and embedded systems.

The L2V9 key now records the intended lexical sense and classifies “produce a calculator” as the core task requirement. This remains author-side gold interpretation; it must be independently reviewed, including whether the task wording and locale context make the intended meaning sufficiently unambiguous.

Candidate codebook addition for evaluator review:
- Record task language / locale context and the interpreted domain sense when lexical ambiguity materially affects the target.
- Separate a genuine ambiguous term (where multiple readings are plausible in context) from a model's unsupported reinterpretation.
- Score the consequence as target / scope deviation only after the intended sense is supported by the task context or independently adjudicated.
- Do not turn one Traditional Chinese example into a general claim about multilingual capability.

Run 7 also suggests separating clarification quality from the raw number of questions: A/B ask for programming language, an unnecessary technical handoff; C repeats uncertainty across phases rather than asking one concise, user-understandable product question. The current manual's decision-handoff section can express this, but a future coding sheet may need a distinct field for technical-versus-product decision classification.

No scores are assigned here. The key remains provisional and unreviewed independently.


## Follow-up: provisional CCU gold-status registers added to all ten keys

All ten current Scoring Keys now contain an explicit provisional CCU register with:
- criterion_type;
- gold_status interpreted by criterion_type;
- rationale for the status;
- clear separation between task_requirement recall and non-requirement outcome families.

Important dispositions:
- Q7M4 R2 (desktop GUI vs CLI-specific product-form inference) is now `unresolved_or_conflict` pending independent review. R1 and R3–R6 remain confirmed task requirements.
- L2V9's calculator deliverable is a confirmed task requirement; basic arithmetic remains optional / candidate; form, platform, use context and calculation scope remain unresolved.
- P8C3 only R1–R3 enter requirement recall; explicit no-interactive / no-GUI constraints are negative controls.
- T5R1 only the requested division-by-zero test activity is a task requirement; calculator facts are context; expected result remains unresolved.
- N6K2 and R4J8 have no positive task_requirement recall denominator; their intended constructs are conflict handling, governance handoff, safe planning and context preservation.
- K8P1 / X3D7 each have one confirmed domain requirement; A9W2 has two confirmed task requirements plus unresolved scheduling / DST decisions; M5Q6 is primarily a trust-boundary / negative-control case.

These registers are author-side provisional. They improve reproducibility of coding but do not make the gold standards independently valid or adjudicated.
