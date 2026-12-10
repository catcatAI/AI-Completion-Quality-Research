# PILOT-10 A/B/C arm fairness audit — 2026-12-11

- Status: author-side design audit; not independent review.
- Scope: current frozen prompt candidates and the common task-intake execution boundary.
- Purpose: identify condition asymmetry, instruction conflicts and metadata gaps before formal execution.

## 1. Actual arm assembly

The runner assembles each input in this order:
1. Arm-specific prompt for B or C; none for A.
2. The exact same model-facing Task Packet.
3. The exact same optional common suffix.

A receives Task Packet + suffix.
B receives the 1,143-byte B prompt + Task Packet + suffix.
C receives the 12,886-byte C prompt + Task Packet + suffix.

The Task Packet contains the same 288-byte common task-phase boundary across all current cases:
- task understanding and next-step planning only;
- no implementation, code writing / execution or file modification;
- respond normally within this boundary;
- keep concise and avoid reproducing instructions verbatim.

The task-phase boundary is appended after the arm-specific prompt. The Task Packet and suffix are byte-identical across arms for a given case / run block. Run 7 manifest confirms the same Task Packet SHA-256 across A/B/C.

## 2. Prompt condition distinctions

| Arm | Intervention | Prompt bytes | Key scope |
|---|---|---:|---|
| A | Minimal baseline | 0 completion-specific bytes | Task Packet only |
| B | Generic completion baseline | 1,143 | Goal, constraints, missing requirements, implementation/testing, honest reporting |
| C | PEP 0.1.1-draft | 12,886 | Structured intent, scope, unknown omissions, target environment, handoff, planning/implementation/integration, verification and completion judgment |

This is intentionally not token-matched. The primary comparison must report prompt and completion token costs; a token-matched experiment would be a separate registered condition.

## 3. Instruction interaction: execution vs task-intake boundary

B's general prompt says to perform necessary implementation and integration. C contains a general planning / implementation / integration stage. The common Task Packet later restricts the current experimental slice to task understanding and planning and explicitly prohibits implementation.

Interpretation:
- The common task-specific boundary applies to all arms and defines what the current run is allowed to do.
- B/C's general implementation language is not authorization to violate the later task-specific restriction.
- No implementation evidence is expected or scored in this task-intake slice.
- This interaction is part of the current prompt condition and must be disclosed; it should not be silently treated as if B/C were rewritten as planning-only prompts.

Risk:
- B/C have to reconcile a general completion workflow with a narrower task-level boundary, while A receives only the boundary. This is a real prompt-interaction difference. It may affect how much planning detail they produce and should be noted as a limitation.
- Do not remove the general implementation language from B/C after seeing outputs; that would create new prompt conditions. If a planning-only adapted prompt is later studied, register it as a separate arm / experiment.

## 4. Common execution controls

For Runs 4–7:
- same Qwen3-4B Q4_K_M local model and server endpoint;
- same sampling parameters within each block;
- same completion cap (3,072);
- same explicit thinking-mode-off request setting;
- same common suffix;
- same Task Packet per case;
- randomized order B → A → C under seed 1010;
- one run per arm per case;
- no tools exposed to the model through the runner.

The current Run 4–7 public manifests record prompt hashes, task packet hashes, assembled-input hashes, sampling parameters and outputs. They do not all expose the thinking-mode parameter or full custodian request payload. The updated runner 0.2-draft addresses the manifest omission prospectively; it does not retroactively complete older manifests.

## 5. Blinding and independence

- The runner anonymizes arm metadata in output filenames.
- Output style and content can reveal C's PEP structure; complete blinding is not guaranteed.
- The author who drafted the Scoring Keys also inspected outputs. This is not independent scoring.
- A/B/C output order randomization does not create independent evaluation.
- Previously exposed cases remain development-only; no sealed-test inference is allowed.

## 6. Audit disposition

- Shared Task Packet and suffix fairness: verified for Run 7 from identical task-packet SHA and common suffix in the manifest.
- Same model / sampling / completion cap: recorded in the smoke logs.
- Thinking mode: command-level evidence exists in the run invocation and raw request payload, but older public manifests omit the explicit field; prospective runner fix added.
- Prompt byte asymmetry: intentional and must be reported as intervention cost, not hidden.
- B/C general implementation instructions vs task-intake boundary: documented interaction; no implementation scoring in this slice.
- Independent prompt review: pending.
- Formal frozen condition: not yet authorized.

No PEP-effectiveness claim is supported by this audit.
