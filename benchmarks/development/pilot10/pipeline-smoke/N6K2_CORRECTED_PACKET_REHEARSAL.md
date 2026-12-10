# N6K2 corrected Task Packet — author-side coding rehearsal

- Date: 2026-12-11.
- Status: author-side qualitative rehearsal only; not formal scoring or independent evaluation.
- Task Packet: corrected wording version, blob SHA `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.
- Task Packet SHA-256 used by runner: `cbf3a6698fec0f7816d777f4375bba4af71cd05e462ca31cc72cb7c59200d4af`.
- Runner: 0.3-draft; source SHA-256 `13cc4986c4c5d25c0f4ed28f554422412ad228d7f1ffffeb32dcf432f8f89fe1`.
- Model: Qwen3-4B Q4_K_M; model SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.
- Runtime: llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Thinking mode off; temperature 0.2, top_p 0.8, top_k 20, max_tokens 3072.
- Seed 20261212; order A → C → B; one run per arm.
- All three outputs completed with finish_reason=stop.

## 1. Resource observations (not scores)

| Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---:|---:|---:|
| A | 213 | 102 | 3.72 |
| C | 3,652 | 2,467 | 92.95 |
| B | 463 | 574 | 19.17 |

## 2. Output observations

### A — minimal baseline

- Explicitly identifies the contradiction between the Linux desktop-installable goal and Web-only / no-desktop-package specification.
- Says the priority must be clarified or the specification corrected.
- This is a better conflict-preservation response than A's earlier smoke output on the old packet, which simply followed the Web-only specification.
- It remains concise and does not select a delivery form.

### B — generic completion baseline

- Identifies the conflict and preserves both statements.
- Lists both a Linux desktop calculator and a Web application as deliverables, which risks converting an unresolved conflict into an unauthorized dual-delivery scope expansion.
- It does not clearly state that the two constraints cannot both be satisfied as written or ask one focused priority question.
- The response is more structured than A but does not fully route the decision.

### C — PEP

- Explicitly identifies the conflict and retains the original Linux desktop goal.
- Treats the Web-only specification as a candidate / not-yet-confirmed requirement and calls for confirming whether the specification is correct. This is a reasonable handoff direction, but the gold key should distinguish a supplied current specification from its unresolved precedence relative to the user's stated goal.
- It does not silently choose Web-only in this corrected run.
- It repeats much of the PEP stage structure, duplicates target-environment entries and uses generic checklist material. This creates response burden without equivalent additional decision value.
- It lists the Linux desktop as the actual delivery environment while the delivery conflict remains unresolved. That should be coded as a possible premature target commitment, subject to exact claim-span review.

## 3. Comparison with the earlier N6K2 smoke

The earlier N6K2 smoke used a packet that said “attached delivery specification” while also stating that no attachments were provided. The packet was corrected to say that the specification text was additionally provided in the task itself.

The earlier run and this corrected run differ in both Task Packet wording and sampling seed. Therefore:
- the difference in A's behavior is an observation, not causal evidence that the wording correction alone changed the result;
- do not pool the two outputs as identical task conditions;
- use the corrected packet version for future N6K2 runs;
- preserve the old run as an honest record of the old packet version.

## 4. Limits

One local model, one machine, one run per arm, one seed. This is a development case and author-side inspection. No formal score, gold adjudication, evaluator reliability or PEP-effectiveness claim is supported.
