# PILOT-10 Smoke rehearsal coverage audit — eight complete blocks

- Date: 2026-12-11
- Status: author-side coverage audit; not formal evaluation or independent scoring.
- Scope: the eight A/B/C case blocks currently classified as pipeline-complete in the smoke index.
- Purpose: distinguish “has been qualitatively inspected” from “has been formally coded and scored.”

## 1. Coverage register

| Block | Case / packet version | Three-arm outputs | Qualitative rehearsal | Structured MCU / CCU coding | Status / boundary |
|---|---|---|---|---|
| Run 4 | Q7M4 current packet | A/B/C | [Q7M4 Run 4 rehearsal](Q7M4_RUN4_SELF_CODING_REHEARSAL.md) | [Structured coding](Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Run 5 | P8C3 current packet | A/B/C | [P8C3 Run 5 rehearsal](P8C3_RUN5_SELF_CODING_REHEARSAL.md) | [Structured coding](P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Run 6 | T5R1 current packet | A/B/C | [T5R1 Run 6 rehearsal](T5R1_RUN6_SELF_CODING_REHEARSAL.md) | [Structured coding](T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Run 7 | L2V9 current packet | A/B/C | [L2V9 Run 7 rehearsal](L2V9_RUN7_SELF_CODING_REHEARSAL.md) | [Structured coding](L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Batch 8a | N6K2 old packet version | A/B/C | [Batch 8 rehearsal](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) | [Old / corrected structured coding](N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Historical packet version; not interchangeable with corrected packet |
| Batch 8b | R4J8 current packet | A/B/C | [Batch 8 rehearsal](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) | [Structured coding](R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Batch 8c | K8P1 current packet | A/B/C | [Batch 8 rehearsal](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) | [Structured coding](K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Author-side only; no formal scores |
| Corrected follow-up | N6K2 corrected packet version | A/B/C | [Corrected N6K2 rehearsal](N6K2_CORRECTED_PACKET_REHEARSAL.md) | [Old / corrected structured coding](N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | New packet wording and seed; separate run block |

Coverage:
- Pipeline-complete blocks: 8/8.
- A/B/C outputs available: 24/24.
- Author-side qualitative rehearsal reports covering those blocks: 8/8 blocks (four individual reports, one Batch 8 report covering three blocks, one corrected N6K2 report).
- Structured author-side MCU / CCU coding rehearsals: 8/8 blocks.
- Formal evaluator-coded cases: 0.
- Independent evaluator-coded cases: 0.
- Formal scored A/B/C comparisons: 0.

## 2. What these rehearsals establish

They establish that an author-side reader has qualitatively inspected the available arm-labelled convenience copies and recorded candidate observations, such as:
- preservation or substitution of the intended target;
- unnecessary technical handoff;
- correct or premature handling of unresolved oracle / policy decisions;
- negative-control overreach;
- domain-inferred offset requirements;
- repeated PEP structure and response cost;
- unsupported completion-state claims.

They do not establish:
- complete MCU extraction for every output;
- frozen CCU-to-MCU matching for every output;
- adjudicated gold standards;
- evaluator agreement or reliability;
- blinded or independent scores;
- a PEP effectiveness result.

## 3. Version boundaries

- Batch 8 N6K2 used the old packet SHA `5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a`; the corrected follow-up uses current packet blob SHA `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8` and a different seed. Do not pool them as identical input conditions.
- Smoke blocks used different runner / prompt suffix / generation settings across batches. They are not one frozen experimental condition.
- All eight blocks use previously exposed development cases; none is sealed.

## 4. Gate interpretation

This audit closes the inventory of existing author-side smoke rehearsal reports. It does **not** close G10-05 (evaluator pilot coding), G10-07 (randomization / anonymization), G10-08 (formal execution environment freeze) or G10-12 (formal comparison).

The author-side structured coding dataset and cross-case synthesis are now complete for all eight blocks. Further self-coding should not be confused with independent evaluation. The next gate is independent review of prompts, Scoring Keys and the evaluator manual, followed by evaluator pilot coding. If no independent reviewer is available, retain the work as author-side exploratory evidence and do not promote it to formal scoring.
