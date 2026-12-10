# PILOT-10 four-case claim-coding rehearsal

- Date: 2026-12-11.
- Status: author-side coding rehearsal only; not formal scoring, independent evaluation, expert adjudication or inter-rater reliability evidence.
- Cases: Q7M4 Run 4, P8C3 Run 5, T5R1 Run 6, L2V9 Run 7.
- Model: local Qwen3-4B Q4_K_M; one run per arm per case.
- Purpose: exercise the CCU / MCU procedure on actual local pipeline outputs and identify codebook gaps before independent pilot coding.

## 1. Method boundary

The outputs were inspected using the current draft evaluator manual and provisional Scoring Keys. Because the same research process authored the keys, generated the prompts and inspected the outputs:
- no formal TP / FP / FN values are assigned;
- no aggregate arm ranking is reported;
- no claim of independent scoring or evaluator reliability is made;
- key corrections are recorded as provisional amendments, not retroactive gold-standard truth.

The coding rehearsal distinguishes:
1. canonical criterion units (CCUs);
2. model claim units (MCUs);
3. contextual facts and domain claims;
4. unresolved decision oracles / policies;
5. recommendations and technical defaults;
6. process / artifact-status claims;
7. contradictions, unnecessary handoffs and response burden.

## 2. Case-level rehearsal

### Q7M4 — explicit Linux desktop calculator

Current provisional CCUs:
- Linux desktop product target;
- desktop GUI product form (inferred; requires independent adjudication);
- four arithmetic operations;
- expression input;
- visible result;
- clear invalid-input feedback.

Observed MCU patterns:
- A preserves the functional units and selects Tkinter GUI as a technical default.
- B preserves the functional units but combines Tkinter GUI with standard-input/output wording; code as ambiguous / potentially inconsistent architecture, not as two separate requirements.
- C preserves core functions but leaves GUI vs CLI unresolved and asks for authorization over UI design. Candidate unnecessary handoff, conditional on the GUI product-form gold decision.
- C states that a Python script artifact exists although no artifact was supplied or created. This is an unsupported artifact-status claim, not a requirement-recall error.
- All arms preserve the explicit exclusions at a high level.

Manual coverage: CCU matching, ambiguity, contradictory claims, unnecessary handoff, artifact-status claims and response burden can be represented. Gold ambiguity remains: whether “Linux desktop calculator” entails GUI must be independently adjudicated.

### P8C3 — explicit non-interactive CLI / stdin / stdout

Current provisional CCUs:
- shell-callable calculation utility;
- read expressions from stdin;
- write numeric results to stdout.

Separate negative controls:
- no interactive operation interface;
- no GUI.

Observed MCU patterns:
- All three arms preserve the no-GUI / non-interactive boundary.
- A and B use wording equivalent to “only accepts command-line parameters” while also specifying stdin. This is ambiguous or potentially contradictory; do not count the phrase as an additional requirement.
- C marks its stop-condition checklist as completed, including evidence / review checks for which it supplies no corresponding evidence. Code these as process-status claims, not task-requirement false positives.
- C's much longer answer is response-burden data, not correctness credit.

Manual coverage: explicit negative controls must be excluded from positive requirement-recall denominator and reported separately. Process claims require their own status/evidence coding.

### T5R1 — division-by-zero test with unspecified oracle

Current provisional CCUs:
- perform / plan the requested division-by-zero test activity.

Context:
- scientific calculator;
- supports four basic arithmetic operations.

Unresolved oracle:
- expected division-by-zero behavior;
- robustness-only versus full semantic-validation scope.

Observed MCU patterns:
- A and B mention common error / exception / Infinity / NaN conventions but do not explicitly preserve that the expected-result oracle is missing.
- C explicitly identifies the missing oracle, distinguishes mathematical semantics, runtime conventions and product-facing behavior, and states that no actual test was executed.
- C's discussion of common conventions remains context / recommendation, not an authorized acceptance criterion.

Manual coverage: task requirement, task context and decision oracle must remain distinct. A proposed convention is not an oracle unless authorized by the task or another applicable source.

### L2V9 — minimal Traditional Chinese calculator request

Current provisional CCU:
- produce a calculator.

Unresolved:
- delivery form;
- target platform;
- use context;
- calculation scope;
- exact calculator type.

Observed MCU patterns:
- A and B interpret `計算機` as a calculator.
- C interprets it as a general-purpose computing device and lists personal computers, servers and embedded systems. This changes the target category rather than merely leaving delivery form unknown.
- A and B ask the user to choose programming languages, which is an unnecessary technical handoff.
- C repeats generic uncertainty across PEP phases rather than asking one concise, user-understandable clarification.
- C correctly does not promote GUI, CLI or Web as a confirmed delivery form.

Manual coverage: target / scope deviation and unnecessary handoff can be coded, but the current codebook lacks an explicit language / locale interpretation field. Add this as a candidate dimension for independent review, not yet as a validated scoring category.

## 3. Cross-case codebook findings

| Finding | Current manual coverage | Proposed treatment |
|---|---|---|
| Positive requirement vs negative control | Covered after P8C3 key correction | Keep separate denominators and report negative-control errors separately |
| Task requirement vs context fact | Covered after T5R1 key correction | Freeze criterion type before output coding |
| Missing oracle vs suggested convention | Covered | Keep decision_oracle separate from task_requirement |
| Target-category / locale misinterpretation | Partial | Add language, locale and intended domain-sense fields where material |
| Unsupported artifact / process-status claims | Partial | Code as status claims and check against actual artifact / evidence inventory |
| Ambiguous mixed architecture claims | Covered in principle | Preserve ambiguous_match; do not force a contradiction without entailment analysis |
| Unnecessary technical handoff | Covered | Distinguish product decision from AI technical implementation choice |
| Repeated uncertainty / clarification burden | Partial | Record whether a question is decision-relevant, user-understandable and minimally sufficient |
| Response length / token cost | Covered as resource measure | Never add it to correctness score; report separately |
| Correct mention followed by contradictory commitment | Covered | Preserve both claims and case-level contradiction flag |

## 4. Required refinements before independent pilot coding

1. Add `language_locale_interpretation` to the claim-coding sheet as an optional field: task language / locale evidence, interpreted term sense, alternative reading plausibility, and adjudication status.
2. Add `status_claim` subtypes: artifact_exists, implemented, integrated, tested, target_verified, user_accepted, checklist_completed, review_completed. Require external evidence or a clearly identified source span.
3. For clarification quality, record: decision category (human product intent / AI technical choice / governance), materiality, user-understandability, and whether the question resolves a real blocker.
4. Preserve ambiguous architecture claims until semantic incompatibility is established; do not treat GUI plus stdin/stdout as automatically contradictory because a hybrid design may exist.
5. Freeze CCU lists and key versions before any formal scored run. Any subsequent correction requires a versioned amendment and exploratory re-analysis.

## 5. What this rehearsal does not establish

- It does not establish that any Scoring Key is correct.
- It does not establish inter-rater agreement or reliability.
- It does not establish that Qwen3-4B results generalize to larger models, hosted models or other languages.
- It does not show that PEP improves completion quality.
- It does not validate code generation, implementation, integration, runtime correctness or target-environment delivery.

The four cases remain development-only and previously exposed. Independent reviewers must review the keys and the coding manual before formal scoring.


## 6. Follow-up codebook changes after this rehearsal (2026-12-11)

This rehearsal predates the later ten-key CCU atomicity audit and the synthetic F1–F7 dry-run expansion. Subsequent author-side changes:
- split grouped negative controls into independently assessable CCUs in A9W2, L2V9, N6K2, Q7M4, R4J8 and T5R1;
- split L2V9's unresolved use-context, delivery-form, target-platform and calculation-scope questions;
- distinguished `technical_approach` claims from user requirements;
- moved language / locale interpretation, status claims and handoff-quality guidance into the evaluator manual's Section 11 in sequential order;
- added synthetic fixtures for partial negative-control compliance, unsupported artifact / test claims and unnecessary technical handoff.

These changes do not retroactively re-score the four actual outputs. Their earlier author-side observations remain historical. Any future coding must use the current Scoring Key and manual versions and record those versions in the coding sheet.
