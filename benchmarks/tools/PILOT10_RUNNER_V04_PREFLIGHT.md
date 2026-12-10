# PILOT-10 runner 0.4 — preflight stage

This is a new, preflight-only implementation. It does not modify the historical 0.3-draft runner.

## Checks

- Scheduler schema, canonical hash, six A/B/C permutations, balance, seed range and exact expected case/repeat block set.
- Stable path-safe case IDs and repeat identities.
- Exact SHA-256 of the frozen B/C prompt bodies and requested Task Packets.
- Known evaluator-metadata leakage markers in Task Packets.
- Frozen model ID, model artifact SHA-256, runtime build, tokenizer/template ID, thinking mode and generation settings.
- New or empty output directory.
- SHA-256 for each exact assembled A/B/C input body with the frozen common suffix.

The JSON report is written atomically; POSIX report permissions are owner-only.

## Frozen config fields

Required: model_id, model_artifact_sha256 (64 hex chars), runtime_build_id, tokenizer_template_id, thinking_mode (off/on/server-default), request_settings (temperature/top_p/top_k/max_tokens), common_suffix, prompt_sha256 (exact A/B/C keys; A=null), task_packet_sha256 (exact requested case IDs).

## Example

```bash
python benchmarks/tools/pilot10_schedule.py generate --case Q7M4 L2V9 P8C3 T5R1 --repeat 6 --order-seed-file /restricted/custodian/order.seed --sampling-seed-file /restricted/custodian/sampling.seed --output /restricted/custodian/arm-order-schedule.json

python benchmarks/tools/pilot10_runner_v04.py --repo-root . --case Q7M4 L2V9 P8C3 T5R1 --repeat 6 --schedule /restricted/custodian/arm-order-schedule.json --frozen-config /restricted/custodian/frozen-config.json --output-dir /restricted/custodian/pilot10-run-001 --report /restricted/custodian/pilot10-run-001-preflight.json
```

## Tests

Run: python -m unittest discover -s benchmarks/tools/tests -v

Tests are local and send no model requests.

## Deferred / not claimed

This revision does not execute models, check HTTP health/model identity, retain raw response bytes/headers, retry, recover crashes, generate a full artifact inventory or blinded evaluator package, or establish OS-account custody separation. It is not a frozen runner or formal-run-ready. Passing preflight establishes local input/configuration readiness only.
