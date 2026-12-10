# PILOT-10 frozen-runner acceptance checklist

- Date: 2026-12-11
- Status: design / code-review checklist; not a runner implementation or a passed execution test.
- Applies to: the next formal-candidate runner revision, after independent review of prompts, scoring and task keys.
- Supersedes: nothing. Runner 0.3-draft and all earlier smoke outputs remain historical evidence with their original limitations.

## 1. Purpose and decision boundary

This checklist converts the known smoke-run defects into observable preflight and acceptance conditions. It is deliberately stricter than "the script runs" or "the manifest contains a field".

A runner may be called **frozen-candidate ready** only when every mandatory item below is implemented, exercised by tests, and recorded against one immutable runner source revision. It may be called **formal-run ready** only after the experiment's independent-review, sealed-set, preregistration and evaluator gates are also passed. Passing this checklist alone does not authorize PILOT-10 formal execution.

## 2. Findings from runner 0.3-draft source review

The source currently:
- creates `custodian/raw`, `custodian/inputs` and `blind` directories;
- writes request records before API calls and raw response records after successful JSON responses;
- stores arm mapping and blind-output paths together in one custodian manifest;
- uses a single `random.Random(args.seed)` stream for arm-order shuffles, while deriving sampling seeds separately from case index / repeat index;
- catches a limited set of transport / parsing exceptions, but does not persist a normalized raw error artifact for every failed attempt;
- writes JSON files directly rather than through an atomic temporary-file-and-rename operation;
- does not itself establish filesystem permissions, encrypted backup, independent custody, or public/private archive separation.

These are source-level observations, not evidence that a particular local run lost files or that the runner has been exercised under every failure mode.

## 3. Mandatory runner requirements

### R1. Immutable runner identity
- Record runner semantic version, exact source SHA-256, Python version, OS/platform, dependency lock or exact dependency versions, and invocation arguments.
- The source hash in the manifest must equal the hash of the exact file that executed; compute it before the first model request.
- Abort if the runner version is a draft or if a required identity field is missing.
- Keep the executed runner source in the custodian archive; a hash without the corresponding source bytes is insufficient for reconstruction.

**Acceptance:** a clean test run can independently recompute the runner file hash and match the manifest; changing one source byte changes the recorded hash and fails a frozen-version check.

### R2. Frozen model and runtime identity
Record and validate:
- requested model ID and server-reported model ID;
- model artifact SHA-256 (or an explicit, reasoned `not available` status that blocks formal readiness);
- runtime/server build identifier and executable/container identity where available;
- tokenizer / chat-template identity and relevant template arguments;
- thinking mode and all reasoning-related flags;
- system message, context limit, completion limit, sampling parameters, stop conditions and tool/function availability;
- endpoint identity without credentials; never record API keys or authorization headers.

**Acceptance:** preflight rejects mismatches between the frozen configuration file and actual runner arguments / server health metadata. Unknown identity fields remain explicitly unknown and cannot be silently inferred.

### R3. Pre-generated, balanced, reproducible arm-order schedule
- Generate the complete schedule before execution from a recorded master randomization seed.
- Use stable block IDs (case ID + repeat ID), not incidental input-list position, to identify blocks.
- Across the full planned set, allocate the six possible A/B/C permutations so each occurs equally often when the number of blocks is divisible by six; otherwise counts may differ by at most one.
- Randomly permute the assignment of those permutation slots to block IDs using a documented deterministic algorithm.
- Store the schedule as a separate immutable artifact before model execution. The runner must consume it, not generate a fresh shuffle while executing.
- Reject duplicate/missing blocks, unknown arms, unbalanced allocations beyond the predeclared rule, or a schedule hash mismatch.
- Sampling seed and order-randomization seed are separate concepts. Derive per-block sampling seeds deterministically from the master sampling seed plus stable block identity (for example, a documented SHA-256 derivation), not from case-list position.
- Every arm within a block receives the same sampling seed and all other generation settings.

**Acceptance:** automated tests show schedule reproduction from the same inputs, changed master seed changes allocation, all six orders are balanced within the stated tolerance, and reordering the input case list does not change the block-to-order mapping.

### R4. Exact input preservation and fairness
For every attempt, preserve:
- exact serialized API request bytes (not merely reconstructed prompt text);
- exact assembled message content and role order;
- Task Packet, arm prompt and common suffix bytes / hashes;
- model and generation settings;
- request hash and byte length;
- stable block ID, arm, attempt ID and execution order.

The same block must have identical Task Packet bytes, common settings, tools and permissions across A/B/C. Only the declared arm-specific prompt component may differ. A/C/B must not inherit previous arm outputs or shared conversation state.

**Acceptance:** an independent verifier reconstructs the request from archived bytes and confirms the request hash; a three-arm comparison script reports only the explicitly permitted differences.

### R5. Response and failure evidence
- Preserve exact response body bytes and relevant HTTP status / headers after redacting secrets; preserve the parsed response separately.
- For HTTP errors, save the response body and status. For connection failures, timeouts, invalid JSON, empty content, token-limit truncation and server errors, save a normalized error record with exception class, safe message, elapsed time and attempt ID.
- Never silently overwrite a failed attempt with a retry. Every retry is a new attempt linked to the original block and records its reason.
- A started attempt with no terminal record after a crash must remain `unknown/incomplete`, not be relabelled success.
- Distinguish transport success, parse success, non-empty assistant content, non-truncated completion and task validity.

**Acceptance:** injected HTTP 4xx/5xx, timeout, invalid JSON, empty response, length truncation and process interruption each produce an auditable terminal or explicitly unresolved attempt record; no failure is counted as a successful output.

### R6. Atomic writes, manifest integrity and recovery
- Write artifacts to temporary files, flush and close them, then atomically rename into final paths.
- Update the manifest using the same safe-write approach; never expose a partially written JSON manifest as final.
- Maintain append-only attempt records or immutable per-attempt files; do not rewrite historical attempt content.
- On restart, detect orphaned `started` records and mark them unresolved pending custodian review.
- At finalization, emit an artifact inventory with relative path, byte length, SHA-256 and status for every input, response, error, blind output and mapping file.
- Verify every manifest reference exists and every listed file matches its hash before declaring a block complete.

**Acceptance:** forced termination during each write stage leaves either the previous valid file or a recoverable temporary/orphan artifact; an integrity checker detects missing, altered and unreferenced files.

### R7. Blinding and custody separation
- Generate opaque random output IDs that contain no case, arm, prompt or sequence information.
- Blind outputs contain only the model's user-facing answer plus a neutral wrapper if required; strip metadata, filenames and embedded arm labels where possible, but do not rewrite answer text.
- Keep the arm-to-output mapping in a separate custodian-only file or store, not in the evaluator-facing manifest.
- Evaluator package contains task material, blind output IDs and evaluation instructions only; it must not contain raw request payloads, arm names, prompt hashes, scoring keys or mapping.
- Run a leakage scan over filenames, metadata, markdown front matter and content. Style/content may still reveal an arm; report blinding as arm-label masking, not guaranteed blind status.
- Set and verify least-privilege filesystem permissions. If the same machine/user account can read both evaluator files and mapping, document that this is not access-separated custody.
- Keep credentials out of all archives. Encrypt custodian archives at rest and verify a separate backup before deleting working copies.

**Acceptance:** a test evaluator account can read the evaluator package but cannot read raw inputs, arm mapping or scoring keys; a custodian can verify mapping independently. If access separation cannot be demonstrated, report masking only and do not claim access-controlled blinding.

### R8. Preflight and stop rules
Before the first request, preflight must verify:
- frozen runner identity and configuration;
- all requested Task Packets and prompt files exist and match frozen hashes;
- no Scoring Key or evaluator metadata is in model-visible inputs;
- schedule completeness and balance;
- output directory is new/empty or explicitly versioned;
- storage capacity and write permissions;
- API endpoint health and credential availability without printing secrets;
- all required archival directories and permissions;
- declared repeat count and block count match the preregistered plan.

Stop the batch on configuration drift, missing files, hash mismatch, unexpected model identity, storage/write failure, malformed schedule, or evidence-retention failure. Do not continue with a silently degraded configuration.

**Acceptance:** each preflight failure has a deterministic test and exits before any model request is sent.

## 4. Required acceptance-test matrix

| Test ID | Injected condition | Required result |
|---|---|---|
| FR-01 | Same master seeds and same block IDs | Identical schedule and sampling seeds |
| FR-02 | Reorder case list | Same stable block-to-order mapping |
| FR-03 | Six or more blocks | Six arm orders balanced within predeclared tolerance |
| FR-04 | Missing / duplicate block in schedule | Preflight aborts before requests |
| FR-05 | Task Packet or prompt byte changes | Hash mismatch; preflight aborts |
| FR-06 | HTTP 4xx / 5xx with body | Status and safe response body preserved |
| FR-07 | Timeout / connection loss | Attempt recorded as error or unresolved, never success |
| FR-08 | Invalid JSON / empty assistant content | Raw bytes and parse/status outcome preserved |
| FR-09 | Finish reason = length | Output marked incomplete; excluded from valid-output count |
| FR-10 | Process killed during artifact write | No corrupted final artifact; recovery identifies orphan |
| FR-11 | Modify an archived file after run | Integrity checker detects hash mismatch |
| FR-12 | Evaluator account inspects package | No arm label, mapping, prompt hash or scoring key accessible |
| FR-13 | Model/server identity differs from freeze | Preflight aborts or records a predeclared non-formal diagnostic run |
| FR-14 | Storage full / permission denied | Stop; manifest records failure; no false completion |
| FR-15 | API key / authorization data in logs | Test fails; secrets must never be persisted |

## 5. Evidence-retention contract

Use two logically and access-separated deliverables:

1. **Custodian archive (restricted):** runner source, frozen config, randomization schedule, exact request bytes, exact response/error bytes, parsed records, full manifest, arm mapping, scoring-key custody references, artifact inventory, hashes and recovery log.
2. **Evaluator package (restricted to evaluators):** neutral task IDs, task packets, blind output IDs and output text, codebook/scoring manual, evaluator form and package integrity manifest. No arm mapping, prompt identities, raw requests, credentials or Scoring Keys unless the evaluator role explicitly requires a separately controlled gold-standard phase.

A public release, if later appropriate, must be a separately reviewed export. Do not publish sealed cases, answer keys, credentials, private raw data or a mapping that defeats blinding. Public reproducibility may use a post-study release or synthetic fixture set; it must not weaken the sealed-set custody boundary.

A manifest path is only a reference. Completion requires the referenced bytes to exist, be readable by the intended custodian, match recorded hashes and be recoverable from a verified backup. Randomization seeds and the generated schedule are custody-sensitive: do not pass seeds as command-line literals (process listings and shell history may expose them); store seed files with owner-only permissions, reject permissive POSIX modes, and write schedule files owner-only.

## 6. Current source review disposition

| Area | Runner 0.3-draft observation | Required next action |
|---|---|---|
| Source identity | Computes source hash in manifest | Verify before execution; archive exact source and environment |
| Randomization | One RNG stream shuffles during execution; block seed depends on case index | Replace with pre-generated balanced schedule keyed by stable block IDs |
| Sampling seed | Same seed within each case/repeat block | Keep this fairness rule; derive from stable block identity |
| Request preservation | Writes request JSON before API call | Preserve exact serialized bytes and hash; atomic write |
| Response preservation | Saves parsed/safe response only after success | Preserve raw response bytes and error bodies for all attempts |
| Crash recovery | Manifest can remain at `started` | Add recovery scan and immutable attempt states |
| Manifest writes | Direct write to final path | Atomic write + inventory / integrity verification |
| Blinding | Blind output and arm mapping paths coexist under one output tree; manifest includes arm fields | Separate evaluator package and custodian mapping; verify access boundaries |
| Custody | Creates directories only | Verify permissions, encryption and independent backup outside runner claims |

## 7. Gate impact

- G10-03 remains partial until exact request bytes and all three-arm fairness conditions can be independently verified.
- G10-07 remains not passed until a balanced pre-generated schedule and auditable evaluator-facing package pass acceptance tests.
- G10-08 remains not passed until runner, model, runtime, template and generation conditions are frozen and verified.
- G10-12 remains not started.
- No existing smoke result is retroactively upgraded by this checklist.

## 8. Next implementation sequence

1. Review and freeze the requirements in this checklist independently where possible.
2. Implement a new runner revision on a separate branch or as a new versioned source file; preserve 0.3-draft unchanged.
3. Build automated tests for FR-01–FR-15 using a local mock HTTP server; do not consume model tokens for failure-injection tests.
4. Run a disposable end-to-end mock batch and verify the custodian/evaluator split from separate OS accounts.
5. Only after those pass, run a small local model smoke test under frozen settings. It remains a smoke test, not a scored comparison.
6. Reassess G10-03 / 07 / 08 with actual artifacts and test reports.

**Non-claim:** This document is a source-informed acceptance specification. It does not mean runner 0.3-draft or any later runner has passed these tests, nor that a real independent custodian/evaluator is available.


## 9. Randomization utility implementation status

A separate candidate utility now exists at `benchmarks/tools/pilot10_schedule.py`, with unit tests at `benchmarks/tools/tests/test_pilot10_schedule.py` and usage documentation at `benchmarks/tools/README.md`.

It implements the pre-generated six-permutation schedule, stable block IDs, independent per-block sampling seeds, canonical schedule hash and atomic output write. This reduces coupling between randomization and model execution.

**Now demonstrated:** clean-checkout syntax compilation and all 10 scheduler unit tests passed in GitHub Actions run [48662221154](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154), commit `19b965809b04f94bc46efc900398c2729ace4d34`, Ubuntu 26.04.1 / Python 3.12.16. The tests exercise scheduler-level properties only. **Still not demonstrated:** integration with a new runner, model preflight rejection, exact preregistered block-set execution, end-to-end raw evidence retention, evaluator/custodian access separation, and independent custody. Do not mark G10-07 as passed.


## 10. Scheduler unit-test evidence (2026-12-11)

GitHub Actions run [48662221154](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154) completed with conclusion `success` on commit `19b965809b04f94bc46efc900398c2729ace4d34`.

- Environment: Ubuntu 26.04.1, CPython 3.12.16.
- `py_compile`: passed for scheduler and test module.
- `unittest`: 10 tests run, 10 passed, 0 failures, 0 errors.
- Covered: six-order balance (60 blocks), non-multiple-of-six balance (17 blocks), input-order invariance, order-seed variation, stable/block-specific sampling seed and signed-64-bit range, schedule hash tampering, expected block mismatch, duplicate IDs, POSIX seed-file permission rejection, and owner-only output-file mode.
- This is a clean-checkout CI run for the scheduler utility. It is not a model-runner integration test, a blind-evaluation test, or evidence that the complete PILOT-10 experiment is ready.
- G10-07 remains not passed; G10-03 remains partial; G10-08 remains not passed; G10-12 remains not started.


## 11. Runner 0.4 preflight implementation update (2026-12-11)

A separate preflight-only module now exists at `benchmarks/tools/pilot10_runner_v04.py`; the historical 0.3-draft runner remains unchanged.

Implemented in this slice:
- schedule utility integration and exact case/repeat block-set validation;
- schedule schema/hash/permutation/balance/seed validation;
- required frozen model, model artifact, runtime, tokenizer/template, thinking-mode and generation-setting metadata;
- B/C prompt and Task Packet byte-hash verification;
- known evaluator-metadata leakage-marker checks;
- output-directory emptiness check;
- assembled A/B/C input-body hashes;
- atomic preflight report writing;
- unit and end-to-end fixture tests.

CI evidence: [Runner 0.4 preflight report](RUNNER_V04_PREFLIGHT_CI_REPORT_2026-12-11.md), run [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587), commit `8473c4dc722132c90776cdf65456581695a759df`, Ubuntu 26.04.1 / CPython 3.12.16; syntax compilation passed and 20 tests passed.

**Not implemented by this slice:** HTTP health/model identity verification, exact serialized request-byte persistence, raw response/error bytes and headers/status, immutable attempt/retry lineage, HTTP failure injection, process-crash recovery, full artifact inventory/integrity verification, blind evaluator package generation, OS-account custody separation, encrypted backup, or formal experiment execution.

Therefore this update closes only the local schedule/preflight implementation slice. It does not mark R1–R8 or FR-01–FR-15 complete, and does not change the gate disposition: G10-03 partial; G10-07 and G10-08 not passed; G10-12 not started.
