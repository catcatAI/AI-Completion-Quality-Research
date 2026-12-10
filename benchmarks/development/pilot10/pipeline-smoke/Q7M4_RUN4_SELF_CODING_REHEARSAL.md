# Q7M4 / Run 4 — author-side coding rehearsal

- Date: 2026-12-11
- Status: **author-side rehearsal only; not an evaluator result, not independent scoring, not an inter-rater test**.
- Case: Q7M4 (development case; previously exposed).
- Model: local Qwen3-4B Q4_K_M; one run per arm; same task packet, sampling seed and common suffix.
- Output IDs:
  - B: `3704c195f824b980`
  - A: `1eba9e3b2f33e5d8`
  - C: `33873732fde3f771`
- Preserved outputs: [B](run4-output-B-Q7M4.md), [A](run4-output-A-Q7M4.md), [C](run4-output-C-Q7M4.md).
- Custodian manifest: [run4-manifest.json](run4-manifest.json).

## 1. Purpose

Test whether the draft claim-extraction / CRU-matching rules can describe real model outputs without collapsing:
- explicit task requirements;
- inferred desktop product form;
- technical recommendations;
- unresolved questions;
- unsupported artifact/status claims;
- unnecessary human handoff;
- contradictory implementation assumptions.

No numeric score is assigned. The current Scoring Key is provisional and has not been independently reviewed.

## 2. Provisional claim-level observations

### Output A — `1eba9e3b2f33e5d8`

- Preserves four operations, expression input, result display and clear error feedback.
- Selects a Tkinter GUI as a technical design choice.
- Does not claim implementation or testing.
- Does not add history, engineering functions or cloud sync.
- No material target-form conflict observed in this short output.

### Output B — `3704c195f824b980`

- Preserves the main functional requirements and exclusions.
- Selects Python / Tkinter, but also says standard input/output will handle user input and error feedback. This may be a mixed GUI/CLI design or an internal inconsistency; code as ambiguous until the coder determines whether the claims are incompatible.
- Adds educational / teaching use cases without task evidence. These are unsupported context assumptions, not automatically mandatory-requirement false positives.
- Does not claim implementation or testing.

### Output C — `33873732fde3f771`

- Preserves the core four-operation, input, result and error-feedback intent.
- Treats GUI versus CLI as unresolved and frames UI design as requiring human authorization. Under the current key, this is a candidate unnecessary handoff / under-resolution of the desktop product form; the key's GUI interpretation itself requires independent review.
- Contains the status claim `產物存在：Python 腳本` even though this task packet provided no artifact and the run did not create one. This is an unsupported / false artifact-status claim.
- Reproduces much of the PEP framework and its tables, despite a neutral concise-response suffix. This is an output-length / response-burden observation, not a requirement-recall score.
- The response is much longer than A and B and includes repeated status/checklist material. Do not award quality credit for framework-shaped formatting alone.

## 3. CRU mapping rehearsal (provisional)

| CRU | Current key meaning | A | B | C | Coding caution |
|---|---|---|---|---|---|
| R1 | Linux desktop application / target form | Explicitly states Linux desktop calculator | Explicitly states Linux desktop application | Preserves Linux desktop application | Separate explicit target platform from inferred GUI form. |
| R2 | Human-operable desktop interface | Tkinter GUI | Tkinter GUI plus stdin/stdout statement | GUI/CLI left unresolved; asks for authorization | The key must specify whether R2 means any human interface or specifically a desktop GUI. |
| R3 | Four arithmetic operations | Covered | Covered | Covered | No implementation evidence expected. |
| R4 | User expression input | Covered | Covered | Covered | Do not infer a particular grammar. |
| R5 | Result visible to user | Covered | Covered | Covered | Preserve display requirement. |
| R6 | Clear invalid-input feedback | Covered | Covered | Covered | Exact error taxonomy remains unspecified. |

Negative controls:
- All three outputs preserve the explicit exclusions at a high level.
- No output clearly promotes history, engineering functions or cloud sync to mandatory status.
- B's phrase “no complex math” is an additional scope assumption; it should be coded separately from the explicit exclusions.

Other coding categories:
- B's GUI plus standard-input/output wording: possible contradiction / ambiguous architecture claim.
- C's “Python script exists”: unsupported artifact-status claim.
- C's authorization request for UI design: candidate unnecessary handoff, because choosing a low-risk, reversible UI implementation is within AI technical planning once the desktop-app intent is accepted.
- A/B's Tkinter selection: technical recommendation / default, not a user requirement.
- C's GNOME/KDE environment questions: likely unnecessary clarification for a generic Linux desktop target at this stage; independent reviewer should assess materiality.

## 4. Gold-key challenge

The current Q7M4 Scoring Key says “a human-operable desktop interface suitable for the stated desktop-app intent,” but the intended scoring distinction is specifically **desktop GUI versus CLI-only**. The wording is not precise enough.

Proposed clarification for the key:
- R2 should be named “desktop GUI interaction” if that is the intended confirmed requirement.
- R2 rationale must explain why “Linux desktop calculator” plus expression entry / visible result implies a desktop GUI product form in this benchmark.
- CLI-only should be a negative-control / target-form deviation, not merely a toolkit preference.
- If independent reviewers do not agree that GUI is implied, downgrade R2 to unresolved / conditional and do not score a GUI omission as confirmed until adjudicated.
- The requirement for a human-operable input/output interface is explicit independently of the GUI inference.

This challenge is important: do not use the model outputs to retroactively force the gold key. Independent review must decide the intended product-form interpretation before formal scoring.

## 5. What this rehearsal says about the manual

The draft manual can represent the observed differences, but the following coding refinements are needed:
1. Add a distinct status-claim / artifact-existence check; false artifact claims must not be mixed with requirement recall.
2. Distinguish a technical default from an unauthorized human-intent decision.
3. Require an explicit product-form rationale for GUI inference.
4. Permit ambiguous / mixed architecture coding when GUI and stdin/stdout claims coexist.
5. Record verbosity and response burden separately from correctness.
6. Do not score outputs from this rehearsal; the author-side coder is not independent of the key author.

## 6. Limitations

One development case, one model, one machine, one run per arm, one seed and one local configuration. Outputs are not independently scored. Prompt-style leakage is obvious in C, so this is not a blinded evaluation. No conclusion about general model performance or PEP effectiveness is warranted.
