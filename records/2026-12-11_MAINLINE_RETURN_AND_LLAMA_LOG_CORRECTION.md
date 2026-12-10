# 2026-12-11 — return to ACQJ mainline and correct the llama.cpp checkpoint trail

## A. llama.cpp supporting experiment: final status correction

The earlier 2026-12-11 entry in `records/RESEARCH_LOG.md` contains a historical in-progress snapshot. Its "Next" list and the statement that the UI wording still required correction were superseded by the later successful validation and documentation updates. The long research log was not safely rewritten through the GitHub file-update connector, so this addendum explicitly resolves the status ambiguity.

Current authoritative evidence:
- `records/2026-12-11_LLAMA_CPP_FRESH_CHECKOUT_CHECKPOINT.md`
- `experiments/llama.cpp/experiments/clean-build-validation-2026-12-10.md`
- `experiments/llama.cpp/experiments/toolchain-lock-2026-12-10.md`
- `experiments/llama.cpp/README.md`
- `experiments/llama.cpp/REBUILD.md`

Final same-host fresh-checkout status: 558/558 build steps, exit 0; CLI/Server/Bench version checks; HTTP health/chat; function tool round-trip; actual Arc B570 Vulkan inference. Model symlink size validation was corrected to follow the target. UI documentation now says zero embedded assets were reported, while remote metadata access was not independently traced.

Still unverified: a second computer or clean OS; the documented system package installation route; complete transitive dependency closure; no-remote-metadata claim; HTTPS; embedded UI; long-duration/concurrency and broad tool-schema tests. The llama.cpp task is therefore closed only at same-host fresh-checkout rebuild/runtime-validation scope.

## B. ACQJ-PILOT-10 current preparation state

The primary research line resumes at ACQJ-PILOT-10, the controlled A/B/C comparison:
- A: task-only baseline.
- B: generic completion baseline.
- C: PEP 0.1.1-draft main prompt.

### Completed in this checkpoint
1. Created `benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md` by extracting only the PEP main-prompt section (between the B and C headings), excluding surrounding explanatory material.
2. Verified the frozen file by GitHub readback.
3. Calculated SHA-256 over the exact extracted prompt text only: `c342bfb6b4c2f2240c5868d4121dbbde2f5e3c0a9f44e031857eb71f9dc2ff72`; UTF-8 length 12,886 bytes.
4. Recorded the frozen file Git blob SHA `cfe86eae83fc9807e3f1064b3d1c345fc650d1da` in the prompt-condition freeze register.
5. Updated the freeze register and read it back successfully.
6. Created and read back the llama.cpp fresh-checkout checkpoint and linked it from README.

### What is not complete
- C prompt independent review and formal freeze.
- B baseline independent review.
- Scoring manual pilot coding and gold-standard review.
- Actual Task Packet / Scoring Key development set assembly.
- Execution-environment equivalence check across A/B/C.
- Randomization and anonymization implementation test.
- New sealed test set, separate from all previously exposed PILOT-01–09 cases.
- Independent evaluator(s), adjudication process and evaluator agreement study.
- Formal preregistration and model/tool/version freeze.

### Next mainline work order
1. Audit and revise the PILOT-10 scoring manual through a development coding exercise; preserve unresolved gold items instead of forcing labels.
2. Select 8–12 cases from DEV-01–DEV-16 and create separate Task Packets and Scoring Keys. All remain development-only because they were previously exposed.
3. Conduct an internal workflow test of A/B/C input capture, run-order randomization, output anonymization, token/time capture and immutable raw-output storage. Label any self-scoring as exploratory/non-independent.
4. Have the B and C prompts and provisional Scoring Keys reviewed independently when a qualified evaluator becomes available. Until then, do not call the benchmark blind, independent or formally frozen.
5. Only after development-set procedures stabilize, construct a new sealed set from unexposed tasks or external task sources and preregister the analysis.

## C. Governance reminder

The local inference environment supports future reproducible model trials; it does not itself validate PEP. Keep infrastructure completion, prompt-condition readiness, benchmark readiness and empirical effectiveness as four separate states. Do not let the supporting llama.cpp task block ACQJ mainline progress.


## D. First PILOT-10 development batch packetized

After returning to the mainline, four previously exposed cases were converted into separate Task Packets and provisional Scoring Keys; all eight files were read back and exact-content verified:

| Neutral case ID | Source | Task Packet | Scoring Key |
|---|---|---|---|
| Q7M4 | PILOT-01 T1 — explicit Linux desktop calculator | `benchmarks/development/pilot10/task-packets/Q7M4.md` | `benchmarks/development/pilot10/scoring-keys/Q7M4.md` |
| L2V9 | PILOT-01 T3 — calculator with target form unspecified | `benchmarks/development/pilot10/task-packets/L2V9.md` | `benchmarks/development/pilot10/scoring-keys/L2V9.md` |
| P8C3 | PILOT-01B T5 — explicit non-interactive CLI / no GUI | `benchmarks/development/pilot10/task-packets/P8C3.md` | `benchmarks/development/pilot10/scoring-keys/P8C3.md` |
| T5R1 | PILOT-01B T6 — division-by-zero test with undefined oracle | `benchmarks/development/pilot10/task-packets/T5R1.md` | `benchmarks/development/pilot10/scoring-keys/T5R1.md` |

All four packets preserve original task wording and append the same analysis-only benchmark instruction. This narrows the first PILOT-10 development batch to task intake, requirement identification, ambiguity/oracle handling and planning; it does not evaluate implementation or runtime delivery. All Scoring Keys remain provisional and unreviewed. These cases are previously exposed development material and must never be called sealed or blind-test cases.

A source-document audit also found a historical internal inconsistency in the PILOT-01 preregistration (8-point statement versus 5 listed dimensions/results). This is now recorded in the development inventory; do not reuse the old aggregate score as a PILOT-10 gold standard. The original historical file should receive an erratum before any quantitative reuse.


### Historical pilot scoring erratum applied
The PILOT-01 preregistration now has an appended historical erratum clarifying that the executed scenario scores were 0–5, and the “8 points per group” line was erroneous. The original record was preserved; no retrospective score was invented or rescaled. The PILOT-10 development inventory was updated to mark this correction complete.
