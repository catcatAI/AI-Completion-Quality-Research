# PILOT-10 runner 0.4 preflight CI report

- Date: 2026-12-11
- Scope: runner 0.4 schedule integration and local preflight only.
- Final tested commit: 8473c4dc722132c90776cdf65456581695a759df
- GitHub Actions run: [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587)
- Environment: Ubuntu 26.04.1, CPython 3.12.16.
- Result: syntax compilation passed; 20 tests passed, 0 failures, 0 errors.

## Test coverage

The suite combines the 10 existing scheduler tests and 10 runner/preflight tests:

- stable case/repeat block IDs under input-list reordering;
- duplicate and path-unsafe case IDs;
- required model artifact, runtime and tokenizer/template identity fields fail closed;
- exact A/B/C prompt-hash map and requested Task Packet hash-map shape;
- missing/extra schedule block rejection;
- schedule hash tampering detection;
- atomic report writing;
- complete temporary-repository preflight passes while explicitly sending no model request;
- Task Packet hash drift fails preflight;
- non-empty output directory fails preflight.

## Failure found and correction

The first end-to-end CI attempt (run 48667470720) exposed a validation bug: the validator treated an explicitly empty common suffix as a missing required field. An empty suffix is a valid frozen condition, so validation was corrected to allow that one field to be empty while continuing to require all identity fields. The final run above passed after the correction. The failed run is retained as development evidence, not erased.

## Evidence boundary

This establishes only scheduler integration into local preflight logic and the listed test behavior. It does not establish:

- HTTP health or server-reported model identity verification;
- actual A/B/C request execution or exact serialized request-byte retention;
- raw response/error body and HTTP header/status retention;
- retry lineage, timeout/connection-reset/429/5xx/partial-body failure injection;
- process-crash recovery, atomic attempt manifests or complete artifact inventory;
- blinded evaluator package generation or OS-account custodian/evaluator separation;
- model/runtime freeze in a real target execution environment;
- independent review, sealed test set, preregistration or formal PILOT-10 readiness.

Therefore G10-03 remains partial; G10-07 and G10-08 remain not passed; G10-12 remains not started. The existing smoke outputs remain exploratory only.
