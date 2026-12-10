# PILOT-10 schedule utility CI test report

- Date: 2026-12-11
- Workflow: `PILOT-10 schedule utility tests`
- Workflow run: [48662221154](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154)
- Tested commit: `19b965809b04f94bc46efc900398c2729ace4d34`
- Job: `schedule-tests` (job ID `149565851871`)
- Environment: GitHub-hosted Ubuntu 26.04.1, CPython 3.12.16
- Result: **success**
- Syntax compilation: passed
- Unit tests: 10 run, 10 passed, 0 failures, 0 errors

## Test cases

| Test | Property | Result |
|---|---|---|
| `test_reordering_input_does_not_change_block_assignment` | Stable block assignment is invariant to input-list order | PASS |
| `test_six_orders_are_balanced` | 60 blocks allocate each of six permutations exactly 10 times | PASS |
| `test_non_multiple_of_six_differs_by_at_most_one` | 17-block allocation differs by at most one per permutation | PASS |
| `test_sampling_seed_is_stable_and_block_specific` | Per-block sampling seed is deterministic, block-specific and signed-64-bit safe | PASS |
| `test_order_seed_changes_assignment_for_fixture` | Different order seeds change the fixture allocation | PASS |
| `test_hash_tampering_is_detected` | Mutated schedule content invalidates the canonical hash | PASS |
| `test_missing_or_extra_block_is_detected` | Expected block-set mismatch is rejected | PASS |
| `test_duplicate_block_ids_are_rejected` | Duplicate stable block IDs are rejected | PASS |
| `test_seed_file_rejects_group_or_world_access` | POSIX seed files with group/other permissions are rejected | PASS |
| `test_atomic_schedule_file_is_owner_only` | Generated schedule file has POSIX mode 0600 | PASS |

## Evidence boundary

This report records the actual GitHub Actions run, not a locally inferred result. The tested scheduler and test files at the tested commit match the current main-branch blob contents at the time this report was prepared.

The run verifies scheduler utility behavior under the stated CI environment. It does **not** verify:
- integration with a model runner or exact A/B/C request payload fairness;
- preregistration of the actual experimental block set;
- API server/model/runtime identity or seed support in the target inference server;
- HTTP failure handling, retries, raw response retention or crash recovery;
- evaluator/custodian access separation, encryption or backup;
- independent evaluation, blinded scoring, or formal PILOT-10 readiness.

Accordingly, do not mark G10-07 as passed and do not count this as a scored model comparison. G10-03 remains partial, G10-08 remains not passed, and G10-12 remains not started.
