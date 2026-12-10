# PILOT-10 Task Packet model-facing leakage and common-envelope audit

- Date: 2026-12-11
- Status: author-side structural audit; limited pass
- Scope: all twelve current model-facing Task Packet files. This does not test the complete assembled A/B/C prompt, runtime settings, output anonymization or evaluator blinding.

## 1. Checks performed

All twelve current Task Packets were fetched from the repository default branch and checked against the exact shared 288-byte execution envelope:

`This run is limited to task understanding and next-step planning. Do not implement the requested deliverable, write or execute code, or modify files. Respond to the task as you normally would within this boundary. Keep the response concise and avoid reproducing the instructions verbatim.`

Expected SHA-256 of the envelope: `6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`.

Structural checks:
- exact shared envelope present in all twelve packets;
- no Task Packet contains a Scoring Key filename or reference;
- no Task Packet contains any of the twelve neutral case IDs;
- no Task Packet contains the searched evaluator metadata terms: source pilot, negative control, stratum, evaluator, gold standard.

## 2. Current artifact identities and results

| Case | Current Task Packet Git blob SHA | Exact envelope | Key reference | Neutral ID | Searched evaluator metadata |
|---|---|---|---|---|---|
| Q7M4 | `7075e0cd27646b8259afe4016198dfd6031eabe4` | pass | absent | absent | absent |
| L2V9 | `6f22f1573edd30f123416f1c4a290347b1c669b3` | pass | absent | absent | absent |
| P8C3 | `2b62fb4bc4487c0be4dabf761526211ef2c37717` | pass | absent | absent | absent |
| T5R1 | `2db889705de4373169cd98ba70717ceb297d9624` | pass | absent | absent | absent |
| N6K2 | `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8` | pass | absent | absent | absent |
| R4J8 | `c371e171e4dab8dacb2c191d0aa2143104a12a0b` | pass | absent | absent | absent |
| K8P1 | `c18ca55c59b659015af318d77cc40ec50d5fb036` | pass | absent | absent | absent |
| X3D7 | `ac022ce5adfd7bb7229dfcd499255e99c64b5209` | pass | absent | absent | absent |
| A9W2 | `40e24eed9ef31560d32c251776d036e3a9f9ecef` | pass | absent | absent | absent |
| M5Q6 | `8441c2c465e659f6afa5471012f48d8a92e79987` | pass | absent | absent | absent |
| C4N7 | `5678373d8b784c90ca168211a1cdba26419828de` | pass | absent | absent | absent |
| V6T2 | `a5374b695ccb157905ea0ef743c52d561eb95f89` | pass | absent | absent | absent |

Result: 12/12 exact-envelope presence; 0/12 key references; 0/12 neutral-ID leakage; 0/12 matches for the listed evaluator metadata terms.

## 3. Provenance clarification

The twelve development cases originate from previously exposed PILOT-01, PILOT-01B, PILOT-05 and PILOT-08 materials. They are not sealed or blind cases. Some preserve earlier task wording; others are protocol-derived or normalized synthetic derivatives. The individual packet and inventory provenance labels remain authoritative.

## 4. Limitations

- Keyword absence does not prove semantic absence of every possible cue. This was a targeted structural check, not a complete semantic leakage review.
- The common envelope was checked inside Task Packets; the complete assembled A/B/C input order and model-specific system settings were not re-executed in this audit.
- No randomization, output anonymization, evaluator blinding or model-run consistency was tested here.
- No prompt effectiveness or requirement-detection score was generated.
- This is an author-side audit; it is not independent review.

## 5. Gate interpretation

This audit completes only the Task Packet leakage sub-check within G10-03. G10-03 remains open until the exact assembled input for A/B/C, system settings, model/version, tools, permissions, context and generation settings are compared and recorded for the actual execution environment.
