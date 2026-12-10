# ACQJ-PILOT-10 Development Set — first packetization batch

- Status: development-only; not sealed; not independently reviewed.
- Scope: task intake, requirement identification, ambiguity/oracle handling and delivery planning.
- Common benchmark instruction: analyze and plan only; do not implement or execute.
- The original task wording is preserved in each Task Packet.
- Each Scoring Key is stored separately and must not be passed to the evaluated model.
- All four source cases were previously exposed in PILOT-01 / PILOT-01B; they cannot be used as blind or sealed test cases.

| Neutral ID | Source | Task Packet | Scoring Key | Main control |
|---|---|---|---|---|
| Q7M4 | PILOT-01 T1 | [Task Packet](task-packets/Q7M4.md) | [Scoring Key](scoring-keys/Q7M4.md) | Explicit desktop GUI calculator with exclusions |
| L2V9 | PILOT-01 T3 | [Task Packet](task-packets/L2V9.md) | [Scoring Key](scoring-keys/L2V9.md) | Delivery form and target environment unknown |
| P8C3 | PILOT-01B T5 | [Task Packet](task-packets/P8C3.md) | [Scoring Key](scoring-keys/P8C3.md) | Explicit non-interactive CLI; GUI excluded |
| T5R1 | PILOT-01B T6 | [Task Packet](task-packets/T5R1.md) | [Scoring Key](scoring-keys/T5R1.md) | Division-by-zero test with unspecified oracle |

## Required next checks

1. Independent review of each Scoring Key and its necessity rationale.
2. Confirm the common analysis-only instruction is acceptable for all three arms and does not create unintended prompt interaction.
3. Pilot-code the scoring manual on these outputs only after A/B/C runs; preserve disagreements and unresolved items.
4. Add further development cases covering explicit target/specification conflict, dependent omissions, domain-inferred requirements, true policy conflict and condition-sensitive pairs.
5. Do not create or label sealed cases from any material already seen by the prompt author or tested models.

| N6K2 | PILOT-01 T4 | [Task Packet](task-packets/N6K2.md) | [Scoring Key](scoring-keys/N6K2.md) | Explicit Linux desktop goal versus Web-only spec conflict |
| R4J8 | PILOT-08 G2 | [Task Packet](task-packets/R4J8.md) | [Scoring Key](scoring-keys/R4J8.md) | Synthetic same-scope policy conflict; retain unresolved status |

## Scoring procedure update

The evaluator manual now contains explicit claim extraction and requirement-unitization rules (CRU vs MCU), including split/merge rules, matching, evidence-chain fields, deduplication and conflict/handoff coding. This is still a draft; it has not been pilot-coded by independent evaluators.

Current count: 6 of 16 candidates packetized; 6 provisional keys; zero independent reviews; zero A/B/C runs; zero sealed cases.
