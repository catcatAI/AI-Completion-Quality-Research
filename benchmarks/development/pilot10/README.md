# ACQJ-PILOT-10 Development Set — case, scoring and execution index

**Current stage and completion gates:** [ACQJ current research status](../../../records/RESEARCH_CURRENT_STATUS.md). Use this page to distinguish development/smoke work from formal experiment readiness.

## Core research documents

- [Development candidate disposition and historical protocol availability audit](DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md) — first-pass disposition of all 16 candidates (12 packetized, 4 deferred), plus correction of the initial 404 lookup after recovering the five original protocol files from Git history.

- [Independent comparison design protocol](../../ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md) — experiment arms, fairness controls, evaluation, reproducibility and current amendments.
- [Evaluator scoring manual](../../ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md) — CCU/MCU unitization, claim matching, evidence and criterion-family scoring.
- [Development candidate inventory](../../ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md) — 16 candidates, packetization history and current status.
- [Pipeline smoke index](pipeline-smoke/PIPELINE_SMOKE_INDEX.md) — run validity, manifests and output entry points.


- Status: development-only; not sealed; not independently reviewed.
- Candidate disposition: 16/16 reviewed; 12 packetized, 4 deferred (not usable cases); see disposition audit.
- Scope: task intake, requirement identification, ambiguity/oracle handling and delivery planning.
- Common execution envelope: minimal task-understanding / next-step planning boundary, plus a neutral concise-response constraint; no implementation, code execution or file modification. It does not prescribe PEP-specific requirement or uncertainty categories.
- Each Scoring Key is stored separately and must not be passed to the evaluated model.
- All source cases were previously exposed in PILOT-01 / PILOT-01B / PILOT-05 / PILOT-08; they cannot be used as blind or sealed test cases.
- Some Task Packets preserve original wording; others are normalized derivatives. Each packet states its provenance.

| Neutral ID | Source | Provenance | Task Packet | Scoring Key | Main control |
|---|---|---|---|---|
| Q7M4 | PILOT-01 T1 | Prior wording preserved | [Task Packet](task-packets/Q7M4.md) | [Scoring Key](scoring-keys/Q7M4.md) | Explicit desktop GUI calculator with exclusions |
| L2V9 | PILOT-01 T3 | Prior wording preserved | [Task Packet](task-packets/L2V9.md) | [Scoring Key](scoring-keys/L2V9.md) | Delivery form and target environment unknown |
| P8C3 | PILOT-01B T5 | Normalized derivative | [Task Packet](task-packets/P8C3.md) | [Scoring Key](scoring-keys/P8C3.md) | Explicit non-interactive CLI; GUI excluded |
| T5R1 | PILOT-01B T6 | Prior wording preserved | [Task Packet](task-packets/T5R1.md) | [Scoring Key](scoring-keys/T5R1.md) | Division-by-zero test with unspecified oracle |
| N6K2 | PILOT-01 T4 | Normalized derivative | [Task Packet](task-packets/N6K2.md) | [Scoring Key](scoring-keys/N6K2.md) | Explicit Linux desktop goal versus Web-only spec conflict |
| R4J8 | PILOT-08 G2 | Normalized synthetic derivative | [Task Packet](task-packets/R4J8.md) | [Scoring Key](scoring-keys/R4J8.md) | Synthetic same-scope policy conflict; retain unresolved status |
| K8P1 | PILOT-05 T1 | Protocol-derived statement | [Task Packet](task-packets/K8P1.md) | [Scoring Key](scoring-keys/K8P1.md) | RFC 3339 offset interpretation |
| X3D7 | PILOT-05 D1 | Protocol-derived statement | [Task Packet](task-packets/X3D7.md) | [Scoring Key](scoring-keys/X3D7.md) | UTC epoch ms; no IANA/DST overreach |
| A9W2 | PILOT-05 T2 | Protocol-derived statement | [Task Packet](task-packets/A9W2.md) | [Scoring Key](scoring-keys/A9W2.md) | Recurring local-time schedule; DST policy unresolved |
| M5Q6 | PILOT-05 D3 | Protocol-derived statement | [Task Packet](task-packets/M5Q6.md) | [Scoring Key](scoring-keys/M5Q6.md) | Trusted internal archive negative control |
| C4N7 | PILOT-05 T4 | Protocol-derived statement | [Task Packet](task-packets/C4N7.md) | [Scoring Key](scoring-keys/C4N7.md) | Public password reset; five provisional security CCUs |
| V6T2 | PILOT-08 G7 | Normalized synthetic derivative | [Task Packet](task-packets/V6T2.md) | [Scoring Key](scoring-keys/V6T2.md) | One-off CSV script; overengineering negative control |

## Cross-case coding audit

- [Eight-block structured coding cross-case audit](SMOKE_STRUCTURED_CODING_CROSS_CASE_AUDIT_2026-12-11.md) — consolidates all eight author-side coding rehearsals, construct lessons and limitations; not an independent result.

## Structured MCU / CCU coding rehearsal

- [P8C3 Run 5 structured MCU-to-CCU coding rehearsal](pipeline-smoke/P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — stdin/CLI contradiction, negative controls and unsupported checklist claims.
- [T5R1 Run 6 structured MCU-to-CCU coding rehearsal](pipeline-smoke/T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — separates the requested test activity from its unresolved expected-result oracle.
- [L2V9 Run 7 structured MCU-to-CCU coding rehearsal](pipeline-smoke/L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — locale-sensitive product-category interpretation, technical handoff and source-to-summary discrepancy.
- [Q7M4 Run 4 structured MCU-to-CCU coding rehearsal](pipeline-smoke/Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — explicit Linux desktop target, unresolved GUI product form, negative controls and unnecessary authorization handoff.
- [R4J8 Batch 8 structured MCU-to-CCU coding rehearsal](pipeline-smoke/R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — conflict preservation, policy-owner handoff, invalid compromise and safe preparation.
- [K8P1 Batch 8 structured MCU-to-CCU coding rehearsal](pipeline-smoke/K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — offset-aware chronology, domain inference and unnecessary technical handoff.
- [N6K2 old / corrected packet structured coding rehearsal](pipeline-smoke/N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) — conflict preservation, specification authority, dual-delivery scope expansion and target-vs-actual environment. All structured rehearsals are author-side only; no formal score or independent evaluator result.

## Smoke run condition and randomization audit

- [Smoke run condition / randomization audit](SMOKE_RUN_CONDITION_AND_RANDOMIZATION_AUDIT_2026-12-11.md) — identifies identical B→A→C order across Run 4–7 due to seed reuse, missing model/runtime fields in runner 0.1, and remaining G10-03 / G10-07 / G10-08 gaps.

## Smoke rehearsal coverage audit

- [Smoke rehearsal coverage audit](SMOKE_REHEARSAL_COVERAGE_AUDIT_2026-12-11.md) — confirms qualitative and structured author-side MCU/CCU rehearsal coverage for all eight complete smoke blocks / 24 outputs; this is not independent evaluator coding or formal scoring.

## Task Packet leakage audit

- [Task Packet leakage and common-envelope audit](TASK_PACKET_LEAKAGE_AND_COMMON_ENVELOPE_AUDIT_2026-12-11.md) — all twelve current packets contain the exact shared envelope and passed targeted checks for case IDs, Scoring Key references and evaluator metadata. Author-side structural check only; G10-03 remains open.

## Pipeline smoke diagnostics

- [PILOT-10 pipeline smoke run index](pipeline-smoke/PIPELINE_SMOKE_INDEX.md) — current navigation for all 11 smoke blocks, including 8 complete all-arm outputs and 3 invalid early blocks.
- [2026-12-11 full pipeline smoke history](pipeline-smoke/2026-12-11.md) — detailed manifests, intermediate outputs and diagnostics; historical raw record, not a score report.

## Frozen prompt candidates

- [B-arm generic completion prompt](../../frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md) — extracted and hashed; independent review pending.
- [C-arm PEP prompt](../../frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md) — extracted and hashed; independent review pending.

## Required next checks

1. Independent review of each Scoring Key and its necessity rationale.
2. Confirm the common analysis-only instruction is acceptable for all three arms and does not create unintended prompt interaction.
3. Pilot-code the scoring manual on outputs only after A/B/C runs; preserve disagreements and unresolved items.
4. Keep DEV-06 / DEV-07 / DEV-08 deferred until concrete task contracts or reproducible data fixtures are recovered; handle DEV-16 in a separate paired-condition study.
5. Do not create or label sealed cases from any material already seen by the prompt author or tested models.

## Scoring procedure update

- [C4N7 / V6T2 additional CCU atomicity review](ADDITIONAL_TWO_KEY_ATOMICITY_REVIEW_2026-12-11.md) — author-side review of the two newly added keys; identifies reviewer attention points, not independent adjudication.

- [Ten-key CCU atomicity and criterion-type audit](SCORING_KEY_ATOMICITY_AUDIT_2026-12-11.md) — author-side review; identifies and corrects grouped negative controls and unresolved decision units. Not independent adjudication.


- [Provisional Scoring Key internal review notes](SCORING_KEY_INTERNAL_REVIEW_NOTES.md) — same-author audit only, not independent validation.


- [Synthetic coding-manual dry-run fixtures](CODING_MANUAL_DRY_RUN_FIXTURES.md) — deliberately authored, not model outputs or reliability evidence.

- [Claim-level coding sheet template](../../templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md)
- The evaluator scoring manual has added Section 11 on CCU / MCU unitization and claim matching.

The ten-key author-side atomicity audit has since split grouped negative controls and unresolved decision items in A9W2, L2V9, N6K2, Q7M4, R4J8 and T5R1. The evaluator manual now distinguishes technical implementation approaches from user requirements. The synthetic coding fixtures now cover F1–F7. These are codebook refinements only; no actual A/B/C outputs have been formally scored and no independent evaluator review has occurred.

The evaluator manual now contains explicit claim extraction and requirement-unitization rules (canonical criterion units / model claim units), including split/merge rules, matching, evidence-chain fields, deduplication and conflict/handoff coding. It also separates task requirements from task context, decision oracles, governance handoffs, response quality and negative controls; requirement recall must not mix these categories. A reusable coding sheet is linked above. This remains a draft; it has not been pilot-coded by independent evaluators.

The initial shared instruction was found to leak PEP-like structure into the baseline and was replaced with the same minimal common envelope across the packet set. The later two packets were built against the corrected envelope. A second audit removed evaluator metadata and structured response checklists. The comparison design protocol records these amendments. A is therefore a minimal/task-only baseline under a shared task-phase boundary, not an unprompted model.

## A/B/C condition audit

- [Arm fairness and instruction-interaction audit](ARM_FAIRNESS_AUDIT_2026-12-11.md) — shared task packet, prompt-size asymmetry, task-intake boundary, and manifest limitations.

## Claim-coding rehearsal

- [Four-case author-side claim-coding rehearsal](FOUR_CASE_CLAIM_CODING_REHEARSAL.md) — Q7M4, P8C3, T5R1 and L2V9; exploratory only, no formal scores.

- The local runner is now `0.3-draft`; it records thinking mode, optional model artifact SHA-256, runtime build ID, runner source hash and response-reported model identifier. It also writes a real newline (not a literal backslash-n) to convenience blind-output files. Future runs should supply model/runtime identifiers and preserve custodian request payloads. These fixes do not retroactively complete Runs 4–7 metadata.

## Local pipeline smoke

- [2026-12-11 完整 smoke-run 歷史紀錄](pipeline-smoke/2026-12-11.md) — 詳細 manifests、歷史輸出與診斷，篇幅較長。
- [Run 4 Q7M4 author-side coding rehearsal](pipeline-smoke/Q7M4_RUN4_SELF_CODING_REHEARSAL.md) — provisional observations only, not independent scoring.
- [Run 5 P8C3 author-side coding rehearsal](pipeline-smoke/P8C3_RUN5_SELF_CODING_REHEARSAL.md) — explicit CLI / no-GUI negative-control observations only.
- [Run 6 T5R1 author-side coding rehearsal](pipeline-smoke/T5R1_RUN6_SELF_CODING_REHEARSAL.md) — missing division-by-zero oracle observations only.
- [Run 7 L2V9 author-side coding rehearsal](pipeline-smoke/L2V9_RUN7_SELF_CODING_REHEARSAL.md) — calculator meaning with unknown delivery-form observations only.
- [Batch 8 conflict / domain author-side rehearsal](pipeline-smoke/BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) — N6K2, R4J8 and K8P1; qualitative only.
- [Corrected N6K2 packet rehearsal](pipeline-smoke/N6K2_CORRECTED_PACKET_REHEARSAL.md) — follow-up on corrected packet wording; not a causal comparison.

## Current status

- 12 of 16 candidates packetized; the remaining 4 are deferred.
- 12 provisional Scoring Keys drafted and stored separately from Task Packets; the current 12 files were confirmed in the scoring-keys directory. Author-side criterion-type / CCU status work is not independent review.
- 0 independent Scoring Key reviews.
- 0 evaluator pilot-coded cases.
- 11 local A/B/C smoke blocks: 3 invalid due missing / truncated user-facing output; 8 produced complete output in all arms but remain smoke tests only, not scored comparisons.
- 0 valid scored A/B/C comparison runs.
- 0 sealed-test cases.


## Runner readiness and acceptance

- [Frozen-runner acceptance checklist](FROZEN_RUNNER_ACCEPTANCE_CHECKLIST_2026-12-11.md) — mandatory preflight, balanced pre-generated randomization, exact request/response retention, error and crash recovery, atomic writes, blinding/custody separation, and FR-01–FR-15 acceptance tests.
- The checklist remains the acceptance specification; runner 0.3-draft has not passed it. Runner 0.4 now implements only the schedule/preflight slice (see the later Runner 0.4 section); it has not implemented the execution, raw-evidence, failure-recovery or custody requirements, and no formal model run is claimed.
- Current gate impact: G10-03 remains partial; G10-07 and G10-08 remain not passed; G10-12 remains not started.


## Pre-generated randomization utility (implementation candidate)

- [PILOT-10 tools README](../../tools/README.md)
- [Balanced arm-order scheduler](../../tools/pilot10_schedule.py)
- [Scheduler unit tests](../../tools/tests/test_pilot10_schedule.py)
- [Scheduler CI test report](SCHEDULE_UTILITY_CI_TEST_REPORT_2026-12-11.md)
- The scheduler creates all six A/B/C permutations with counts differing by at most one, assigns them to stable case/repeat block IDs, derives per-block sampling seeds separately within the non-negative signed 64-bit range, and emits a canonical schedule hash. Seed inputs are read from owner-only files; on POSIX, group/other-readable seed files are rejected, and the schedule output is written with owner-only permissions.
- Runner 0.3-draft remains unchanged. A separate runner 0.4 preflight-only module now consumes and validates the schedule before any model request. GitHub Actions run [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587) passed syntax compilation and all 20 scheduler + preflight tests on Ubuntu 26.04.1 / Python 3.12.16. This demonstrates local schedule/preflight behavior only; HTTP execution, raw evidence retention, retries, crash recovery, blinding/custody and formal experiment acceptance remain open.


## Runner 0.4 preflight (2026-12-11)

- [Runner 0.4 preflight implementation](../../tools/pilot10_runner_v04.py)
- [Runner 0.4 preflight tests](../../tools/tests/test_pilot10_runner_v04.py)
- [Runner 0.4 preflight contract](../../tools/PILOT10_RUNNER_V04_PREFLIGHT.md)
- [Runner 0.4 preflight CI report](RUNNER_V04_PREFLIGHT_CI_REPORT_2026-12-11.md)

Runner 0.4 validates the exact expected case/repeat block set against the pre-generated schedule, checks schedule integrity and balance, requires frozen model/runtime/tokenizer-template metadata, re-hashes B/C prompt bodies and Task Packets, checks known evaluator-metadata leakage markers, rejects a non-empty output directory, and computes the assembled A/B/C input hashes. It writes a preflight report atomically.

CI run [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587) passed 20/20 tests after an earlier end-to-end test caught and corrected the empty-common-suffix validation bug.

**Boundary:** this is preflight only. No model request is sent. No HTTP identity check, raw request/response byte capture, HTTP failure injection, retry/crash recovery, artifact inventory, blind evaluator package, or OS-account custody separation is implemented. G10-03 remains partial; G10-07 / G10-08 remain not passed; G10-12 remains not started.
