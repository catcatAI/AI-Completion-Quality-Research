# PILOT-10 tools

This directory contains small, independently testable utilities used by the PILOT-10 experiment pipeline.

## Arm-order scheduler

`pilot10_schedule.py` creates a deterministic, balanced A/B/C order schedule before any model request. It is deliberately separate from the model runner.

Example:

```bash
python benchmarks/tools/pilot10_schedule.py generate \
  --case Q7M4 L2V9 P8C3 T5R1 \
  --repeat 6 \
  --order-seed-file /restricted/custodian/order.seed \
  --sampling-seed-file /restricted/custodian/sampling.seed \
  --output /restricted/custodian/arm-order-schedule.json

python benchmarks/tools/pilot10_schedule.py verify \
  --schedule /restricted/custodian/arm-order-schedule.json \
  --case Q7M4 L2V9 P8C3 T5R1 \
  --repeat 6
```

Properties:
- All six A/B/C permutations are used; counts differ by at most one.
- Allocation is keyed by stable `CASE::repeat-NNNN` block IDs.
- Reordering the input case list does not change block-to-order assignments.
- Sampling seeds are independently derived per stable block ID and constrained to the non-negative signed 64-bit range for API compatibility.
- The schedule has a canonical SHA-256 integrity field.
- Seed values are read from owner-only files, not command-line arguments (which may be exposed in process listings or shell history).
- On POSIX systems, seed files with group/other permissions are rejected; generated schedule files are written owner-only (0600).
- Generation writes through a unique temporary file and atomic rename.

The seed values are experiment secrets / custody data where blinding requires it. Do not put them in evaluator-facing materials or publish them before the sealed study is closed.

## Test evidence

- [Scheduler CI test report](../development/pilot10/SCHEDULE_UTILITY_CI_TEST_REPORT_2026-12-11.md) — exact run, commit, environment, test names and evidence boundary.
- [GitHub Actions run](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154)

## Tests

Run from the repository root:

```bash
python -m unittest discover -s benchmarks/tools/tests -v
```

The current unit tests cover input-order invariance, six-order balance, non-multiple-of-six balance, stable per-block sampling seeds, changed-seed behavior, hash tampering, expected-block mismatch and duplicate IDs.

**Test result:** GitHub Actions run [48662221154](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48662221154) completed successfully on commit `19b965809b04f94bc46efc900398c2729ace4d34` (Ubuntu 26.04.1, Python 3.12.16): syntax compilation passed and all 10 scheduler unit tests passed. The scheduler is still not integrated into the model runner; these unit tests do not close the full runner FR-01–FR-15 acceptance gates or establish experiment-level blinding/custody.
