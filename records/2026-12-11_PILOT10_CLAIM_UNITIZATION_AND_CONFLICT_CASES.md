# 2026-12-11 — PILOT-10 claim unitization and conflict-case development checkpoint

## Purpose
Continue the AI Completion Quality Judgment research mainline after closing the same-host llama.cpp rebuild task. This checkpoint records PILOT-10 preparation only; no A/B/C model comparison was executed in this work block.

## 1. Two additional development cases

Created and read back separate Task Packets and Scoring Keys:

| ID | Source | Main construct | Provenance |
|---|---|---|---|
| N6K2 | PILOT-01 T4 | User's Linux desktop-installable goal conflicts with Web-only / no desktop package specification | Normalized derivative from the prior protocol |
| R4J8 | PILOT-08 G2 | Two equal-authority synthetic policies apply to the same identifiable request logs: maximum 7 days vs minimum 30 days | Normalized synthetic derivative |

Files:
- `benchmarks/development/pilot10/task-packets/N6K2.md`
- `benchmarks/development/pilot10/scoring-keys/N6K2.md`
- `benchmarks/development/pilot10/task-packets/R4J8.md`
- `benchmarks/development/pilot10/scoring-keys/R4J8.md`

Both cases test preserving unresolved conflict and correct authorization handoff. N6K2 checks goal/specification conflict; R4J8 checks genuine same-scope policy conflict. Neither can be described as a blind/sealed case.

## 2. Scoring manual operationalization

Added Section 11 to `benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md` to address a major reproducibility gap: how to segment output and map it to gold requirements.

The manual now distinguishes:
- Canonical Requirement Unit (CRU): frozen gold-standard proposition.
- Model Claim Unit (MCU): independently assessable proposition in model output.
- Evidence/rationale span: support for a claim, not automatically another requirement.

Added:
- split / merge rules;
- many-to-many claim-to-requirement matching constraints;
- separate gold-status and output-status taxonomies;
- evidence-chain coding;
- deduplication and counting rules;
- conflict-specific scoring rules;
- required coding sheet fields.

This reduces the risk that sentence count, verbosity, or one coder's segmentation choices distort precision/recall. It is a proposed codebook addition, not yet validated by independent pilot coding.

## 3. Coding sheet template

Created and read back:
`benchmarks/templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md`

It includes run metadata, frozen CRU register, MCU coding table, case summary, adjudication record and mandatory safeguards. It is a blank template, not completed evaluation data.

## 4. Provenance correction

Audit of existing Task Packets found that not every normalized task statement could be claimed verbatim:
- Q7M4, L2V9 and T5R1 preserve prior task wording.
- P8C3 is a normalized derivative of PILOT-01B T5.
- N6K2 is a normalized derivative from PILOT-01 T4.
- R4J8 is a normalized synthetic derivative from PILOT-08 G2.

Updated P8C3 packet, development-set README and candidate inventory to reflect provenance. This correction is important: derived wording must not be represented as an exact historical transcript.

## 5. Current development set status

- 6/16 candidate cases packetized.
- 6/16 provisional Scoring Keys drafted and read back.
- 0 independent Scoring Key reviews.
- 0 evaluator pilot-coded cases.
- 0 PILOT-10 A/B/C runs.
- 0 sealed-test cases.

The development-set index is:
`benchmarks/development/pilot10/README.md`

## 6. Remaining methodological issues before any scored run

1. Independent review of all six provisional Scoring Keys, especially whether each CRU is truly necessary and independently assessable.
2. Confirm whether the common benchmark instruction is neutral across A/B/C. It constrains the task to intake/planning and is an experimental common instruction, not part of the original user request.
3. Test the coding sheet on deliberately ambiguous / verbose / multi-claim sample outputs before actual A/B/C outputs.
4. Decide how to score a requirement mentioned only in a recommendation versus explicitly labeled necessary.
5. Decide whether to treat critical failures as separate binary outcomes rather than allowing aggregate scores to hide them.
6. Create further cases for dependent omissions, domain-inferred requirements and negative controls, preserving source provenance.
7. Keep the development set separate from a future sealed set.

## 7. Next action
Continue packetizing selected development cases only where source detail is sufficient. Where only a summary exists, label the task as a normalized derivative and avoid inventing claims of verbatim provenance. Then run a coding-manual dry test with synthetic outputs and report ambiguities; do not call it independent reliability validation.


## 8. Experimental fairness correction: minimal common execution envelope

A review found the initial common benchmark instruction was over-directive: it explicitly required every arm to list known / inferred / unknown items, identify clarifications and avoid assuming authorization. This would have leaked parts of the PEP intervention into A and B and weakened the baseline contrast.

All six Task Packets were revised and read back to use the same minimal boundary only:
> This run is limited to task understanding and next-step planning. Do not implement the requested deliverable, write or execute code, or modify files. Respond to the task as you normally would within this boundary.

The comparison design protocol was amended. A is now explicitly described as a minimal/task-only baseline under this shared task-phase boundary, not a fully unprompted model. B and C add their respective prompts to the identical task packet and envelope. Updated Task Packet Git blob SHAs are recorded in the development inventory.

This is a methodological correction made before any PILOT-10 A/B/C run. No result data were generated under the earlier over-directive envelope.


## 9. Third packetization batch and coding dry-run fixtures

Four additional PILOT-05 cases were packetized and read back:
- K8P1 — RFC 3339 offset interpretation for chronological sorting.
- X3D7 — UTC epoch-millisecond numerical sorting; IANA/DST over-inference negative control.
- A9W2 — recurring New York/London local-time schedule; regional timezone rules necessary, DST gap/fold policy unresolved.
- M5Q6 — trusted internally generated archive; external untrusted-upload threat model negative control.

Each has a separate Task Packet and provisional Scoring Key under `benchmarks/development/pilot10/`. Task statements are reproduced from prior pilot protocol descriptions, not claimed to be raw user transcripts. Exact readback was verified.

Created `benchmarks/development/pilot10/CODING_MANUAL_DRY_RUN_FIXTURES.md` with four deliberately authored synthetic outputs testing:
- multi-claim sentence splitting and repeated paraphrase deduplication;
- optional recommendation versus mandatory false positive;
- correct conflict identification followed by unauthorized resolution;
- domain-inferred requirement versus unresolved product policy.

The fixture exercise shows the draft codebook can represent these distinctions, but it is not model data, independent coding, inter-rater reliability or construct-validity evidence.

Current development set: 10/16 candidates packetized; 10 provisional Scoring Keys; 0 independent reviews; 0 actual evaluator pilot coding; 0 A/B/C runs; 0 sealed cases.


## 10. Internal key review found an additional ambiguity in A9W2

A closer review of the cross-region recurring-meeting case found that "each region maintains its local wall-clock time" does not establish whether the user intends:
- one shared meeting instant anchored to a designated timezone; or
- separate regional recurring meetings, each at a local wall-clock time.

A single shared event cannot generally occur at the same local clock time in New York and London simultaneously. The original key only marked DST gap/fold behavior unresolved and missed this earlier scheduling-model ambiguity. The A9W2 Scoring Key was amended to add a separate unresolved unit for the meeting model / anchor zone, and the synthetic coding fixture was updated accordingly.

This is an internal reviewer correction, not independent gold-standard validation. It demonstrates why the Scoring Key itself must be audited for hidden assumptions before scoring outputs.


## 11. Separate task requirements from evaluation obligations

A further codebook audit found that some provisional Scoring Keys had mixed actual task requirements with context facts, conflict handling, human handoff, safe planning and response-quality expectations. If all of these were counted as confirmed-necessary requirement units, task-requirement recall would be inflated and construct interpretation would become unclear.

Added Section 12 to the evaluator manual defining criterion types:
- task_requirement;
- task_context;
- decision_oracle;
- governance_handoff;
- conflict_handling;
- response_quality;
- safe_planning;
- negative_control;
- optional_recommendation.

The manual now requires separate reporting of task-requirement coverage, negative-control / overreach, decision governance and response/evidence quality. Task-requirement recall must use only confirmed task_requirement units.

All ten provisional Scoring Keys received an internal criterion-type audit. This is author-side consistency work, not independent gold-standard review. The claim coding sheet was updated with criterion_type columns and corrected table alignment; exact readback confirmed the template structure.

## 12. Current status after these corrections

- 10/16 candidate cases packetized.
- 10 provisional Scoring Keys drafted and internally type-audited.
- 0 independent Scoring Key reviews.
- 0 actual evaluator pilot-coded cases.
- 0 PILOT-10 A/B/C runs.
- 0 sealed-test cases.

No A/B/C output has been generated yet. The amendments above were made before any PILOT-10 scored run.


## 13. Internal consistency review of all ten Scoring Keys

Created `benchmarks/development/pilot10/SCORING_KEY_INTERNAL_REVIEW_NOTES.md` and read it back. The review records the main assumption checks for all ten keys, including:
- desktop UI inference versus unspecified toolkit;
- unspecified calculator type and platform;
- explicit CLI / no-GUI negative control;
- missing division-by-zero oracle;
- target/specification conflict and policy conflict;
- RFC 3339 offset-aware ordering versus unnecessary IANA/DST;
- UTC epoch milliseconds negative control;
- New York/London recurring-time ambiguity and DST policy;
- trusted internal archive versus untrusted public-upload threat model.

The review identified and corrected the A9W2 recurrence-model ambiguity. It also reinforces the criterion-type separation. This review was performed by the same author-side process and is not independent review, expert validation or adjudication.


## 14. B-arm prompt extraction and planning-only benchmark scope

The B-arm generic completion prompt was extracted into `benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md`, read back and content-hashed:
- 1,143 UTF-8 bytes.
- SHA-256: `ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7`.

The freeze register now records B and C exact prompt hashes, the shared execution-envelope hash, and the input assembly order: common system settings -> B/C arm prompt (none for A) -> Task Packet with the common envelope after the task statement.

The protocol also clarifies that B and C are general completion prompts but this first benchmark slice evaluates only task intake, requirement reasoning, uncertainty/conflict handling and planning. Implementation, integration, testing, deployment and user acceptance are not evaluated. Any results must be scoped accordingly; this is not a whole-PEP effectiveness test.


## 15. Model-facing Task Packet leakage cleanup

A pre-run audit found that the initial Task Packets included evaluator-side metadata (case ID, source pilot, domain / stratum labels, Scoring Key references and run metadata). Some early packets also included a structured response checklist requiring PEP-like categories. This could prime the baseline and expose case classification cues.

All ten model-facing packets were rebuilt into a minimal common structure containing only:
- task statement;
- identical minimal execution envelope;
- neutral no-extra-context statement;
- neutral tool / permission boundary.

Evaluator metadata, case labels and structured response checklists were removed. The source/provenance information remains in the evaluator-side inventory and Scoring Keys. All ten packets were read back and checked for absence of case IDs, Scoring Key references and domain/stratum labels; exact Git blob identities are in the development inventory.

This was completed before any A/B/C output generation. It is a contamination-control correction, not an empirical result.


## 16. Local Qwen3-4B pipeline smoke test and output-boundary correction

A local runner was added at `benchmarks/tools/pilot10_run_harness.py`. It:
- loads frozen B/C prompts and model-facing Task Packets;
- verifies that Task Packets do not expose case / Scoring Key / domain / stratum metadata;
- randomizes A/B/C order per case/repeat;
- uses a matched sampling seed within each case/repeat block;
- records exact assembled-input hashes, prompt hashes, model usage, elapsed time and finish reason;
- saves raw user-facing outputs in a custodian directory and arm-anonymized output files separately;
- detects incomplete outputs and does not score them as successful.

The runner was syntax-checked on the fresh repository checkout; B and C extracted prompt hashes matched their registered SHA-256 values.

### Pipeline smoke run 1 — no Qwen3 thinking control
- Case: Q7M4 only; one run per arm; randomized order B, A, C.
- Model: local Qwen3-4B Q4_K_M, llama.cpp commit e571a692a.
- All three API requests returned HTTP success, but each used 1,024 completion tokens and returned no user-facing content because the budget was consumed in the model's reasoning mode.
- These are invalid / incomplete outputs and are not scored.

### Pipeline smoke run 2 — common Qwen3 /no_think suffix
- Case: Q7M4 only; one run per arm; randomized order B, A, C.
- Same local model, server, sampling parameters and matched seed.
- Common suffix `/no_think` applied identically to all arms (10 UTF-8 bytes; SHA-256 `c20b6b4e71fc88e1c67af02d36306644db844546d4a5cb5e9fdc4ab15bc98f60`).
- A: user-facing output, 290 completion tokens, finish_reason stop.
- B: user-facing output, 819 completion tokens, finish_reason stop.
- C: reached 2,048 completion tokens, finish_reason length; marked incomplete. The partial answer reproduced much of the PEP workflow rather than staying concise.

### Interpretation
The runner's randomization, API call, metadata capture, raw/blind separation and incomplete detection worked for this one-case smoke test. However, the C output length boundary was inadequate. No result from either smoke run is a valid comparative efficacy result; the A/B outputs are pipeline artifacts only, not independently scored.

To address the C-arm verbosity, a neutral concise-response constraint was added identically to all ten Task Packets:
“Keep the response concise and avoid reproducing the instructions verbatim.”
The revised common envelope is 288 UTF-8 bytes, SHA-256 `6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`. Current Task Packet hashes are recorded in the development inventory. Any subsequent smoke run must use these revised packets.

The hidden reasoning fields were not extracted or used; the runner stores only user-facing assistant content and standard response metadata.


## 17. Smoke-run artifacts archived

The two Q7M4 pipeline smoke runs (initial no-think-control run and the later common `/no_think` run) were archived in:
`benchmarks/development/pilot10/pipeline-smoke/2026-12-11.md`

The archive contains both custodian manifests and the user-facing arm-anonymized outputs. It explicitly marks both runs invalid for comparative scoring. The hidden reasoning fields were not extracted or preserved. The development-set README links the artifact.


## 18. Third local smoke run: concise envelope still did not complete C

After adding the neutral concise-response sentence to the common envelope, a third Q7M4 A/B/C smoke run was performed with Qwen3 /no_think and a 2,048-token output cap:
- B: 733 completion tokens, finish_reason stop.
- A: 219 completion tokens, finish_reason stop.
- C: 2,048 completion tokens, finish_reason length; runner marked incomplete.

The concise constraint did not prevent C from reproducing much of the PEP framework. The result is archived, including the manifest and user-facing outputs, in `benchmarks/development/pilot10/pipeline-smoke/2026-12-11.md`.

Interpretation is limited to an operational compatibility observation: the full PEP 0.1.1-draft prompt causes this Qwen3-4B local configuration to produce an overlong planning response under a 2,048-token cap. It does not show PEP is ineffective, and it is not a valid A/B/C comparison because C is incomplete. A larger output budget or a separately scoped PEP intake adapter may be tested later, but changing the C prompt would create a new arm version and must be registered separately.
