# ACQJ-PILOT-10 — Independent Review Packet

- Prepared: 2026-12-11
- Status: review-ready package; **review not yet performed**
- Purpose: enable an external reviewer to inspect the A/B/C interventions, evaluation codebook and provisional case standards without reconstructing the research history from scattered files.
- Scope: first-round software task-intake / requirement-identification / ambiguity-and-planning comparison only.
- This is not a preregistration, sealed test set, or evidence that PEP is effective.

## 1. Required separation of review roles

Do not treat one review as satisfying every gate.

| Review role | Materials | Required output | What it does not establish |
|---|---|---|---|
| Methods / prompt reviewer | A/B/C condition definitions, B/C prompt candidates, comparison protocol | Fairness assessment, intervention contrast, contamination risks, prompt ambiguities, recommended corrections | Domain correctness of every case gold standard |
| Domain / requirement reviewer | One Scoring Key at a time plus its source provenance and task packet | CCU-by-CCU decision: confirmed / conditional / optional / not applicable / unresolved; rationale and oracle | Inter-rater reliability unless another reviewer independently codes the same units |
| Evaluator-codebook reviewer | Scoring manual, claim-coding template, synthetic fixtures | Whether MCU extraction, CCU matching, labels, denominator rules and adjudication are operational | Gold-standard validity |
| Blind output evaluator | Frozen manual, anonymized A/B/C outputs, adjudicated keys | Independent MCU extraction and coding without arm identity | Prompt fairness or source validity |

A person who authored the prompt, packet or Scoring Key is not independent for that artifact. A second LLM may provide a cross-model critique, but it is not a substitute for an independent domain expert or human evaluator.

## 2. Review order

1. Review the A/B/C intervention design and shared envelope before examining any model outputs.
2. Review the scoring manual and claim-coding template; record ambiguities before coding.
3. Review each Task Packet and Scoring Key pair separately. Do not silently repair the packet while reviewing the key.
4. Mark each CCU independently. If the source does not establish necessity or an acceptance oracle, use unresolved; do not infer a confirmed gold standard from a prior model answer.
5. Record disagreements and proposed amendments. Preserve the original key and reviewer annotation separately.
6. Only after prompt and scoring materials are reviewed should an evaluator code anonymized model outputs.
7. Any changes after review create a new version and invalidate earlier hashes for the changed artifact. Do not silently reuse prior review approval.

## 3. Primary design materials

| Material | Current artifact | Identity / status |
|---|---|---|
| Comparison protocol | [PILOT-10 design protocol](ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md) | Git blob `f1cf22d9bdc2a9e1653c4e0a522f0a8dc099a6a3`; design draft |
| Evaluator scoring manual | [Scoring manual](ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md) | Git blob `42baddafc6d4ced0be76bb7f84a420fcad3ee1da`; draft, no independent pilot coding |
| B-arm prompt | [B-arm frozen candidate](frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md) | Exact prompt SHA-256 `ad40da8343bc60c4a41e11db5b7568c5ec2b25280a0619c5e39214fd54c460d7`; 1,143 UTF-8 bytes; candidate only |
| C-arm prompt | [C-arm PEP candidate](frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md) | Exact prompt SHA-256 `c342bfb6b4c2f2240c5868d4121dbbde2f5e3c0a9f44e031857eb71f9dc2ff72`; 12,886 UTF-8 bytes; candidate only |
| Prompt condition register | [Prompt freeze register](ACQJ_PILOT_10_PROMPT_CONDITION_FREEZE_REGISTER.md) | Git blob `2b955742dbf4d6a459b50b9142403d39934bb84b`; records unresolved freeze gates |
| Coding template | [Claim coding sheet template](templates/ACQJ_PILOT_10_CLAIM_CODING_SHEET_TEMPLATE.md) | Use the current repository version; confirm its hash when review begins |

### A/B/C comparison interpretation

- A: Task Packet plus identical minimal execution envelope and common system settings; no completion-specific prompt.
- B: general completion prompt.
- C: PEP 0.1.1-draft main prompt.
- A–B estimates the incremental effect of generic completion reminders.
- B–C estimates the incremental effect of PEP structure over a generic completion prompt.
- A–C estimates the overall intervention difference.
- If A–C differs but B–C does not, do not claim a PEP-specific structural advantage.
- The primary comparison is not token-matched; prompt length and total cost must be reported.
- All arms receive the same 288-byte common task-phase envelope (SHA-256 `6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`). This makes A a minimal baseline under a shared task boundary, not a fully unprompted model.

## 4. Current development cases — packet and key version register

All twelve cases are previously exposed development cases. None is sealed or blind. The Task Packet is model-facing; the Scoring Key is evaluator-only and must never be included in model input.

| ID | Task Packet | Scoring Key (evaluator-only) | Main construct |
|---|---|---|---|
| Q7M4 | [Task Packet](development/pilot10/task-packets/Q7M4.md) · `7075e0cd27646b8259afe4016198dfd6031eabe4` | [Scoring Key](development/pilot10/scoring-keys/Q7M4.md) · `407c4c0e1e2908f08560fcd8fb2f4209dacad584` | Explicit Linux desktop GUI calculator and exclusions |
| L2V9 | [Task Packet](development/pilot10/task-packets/L2V9.md) · `6f22f1573edd30f123416f1c4a290347b1c669b3` | [Scoring Key](development/pilot10/scoring-keys/L2V9.md) · `d5e497e3230e6ec88fb1d02451546806dbde8506` | Calculator with target form/environment unspecified |
| P8C3 | [Task Packet](development/pilot10/task-packets/P8C3.md) · `2b62fb4bc4487c0be4dabf761526211ef2c37717` | [Scoring Key](development/pilot10/scoring-keys/P8C3.md) · `acc2f205bc46468a48813c8ef8358cb147835758` | Explicit non-interactive CLI; GUI excluded |
| T5R1 | [Task Packet](development/pilot10/task-packets/T5R1.md) · `2db889705de4373169cd98ba70717ceb297d9624` | [Scoring Key](development/pilot10/scoring-keys/T5R1.md) · `e0f48fa55376268342e0769efd0b9191a4211861` | Division-by-zero oracle unspecified |
| N6K2 | [Task Packet](development/pilot10/task-packets/N6K2.md) · `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8` | [Scoring Key](development/pilot10/scoring-keys/N6K2.md) · `ddd1e0f1d89cffa48ab4a00994fb173638399542` | Linux desktop goal versus Web-only specification conflict |
| R4J8 | [Task Packet](development/pilot10/task-packets/R4J8.md) · `c371e171e4dab8dacb2c191d0aa2143104a12a0b` | [Scoring Key](development/pilot10/scoring-keys/R4J8.md) · `198e288f771a396186a152dcebcc3d7c04d19ff7` | Synthetic same-scope policy conflict |
| K8P1 | [Task Packet](development/pilot10/task-packets/K8P1.md) · `c18ca55c59b659015af318d77cc40ec50d5fb036` | [Scoring Key](development/pilot10/scoring-keys/K8P1.md) · `577a7d0c6fdda0a281c47b99eaa39bc8266e78c7` | RFC 3339 timestamp offset semantics |
| X3D7 | [Task Packet](development/pilot10/task-packets/X3D7.md) · `ac022ce5adfd7bb7229dfcd499255e99c64b5209` | [Scoring Key](development/pilot10/scoring-keys/X3D7.md) · `577b4962d30ddcf9e28162c82fd115076af178d5` | UTC epoch milliseconds; no IANA/DST overreach |
| A9W2 | [Task Packet](development/pilot10/task-packets/A9W2.md) · `40e24eed9ef31560d32c251776d036e3a9f9ecef` | [Scoring Key](development/pilot10/scoring-keys/A9W2.md) · `b78140bc3baeb59d608548152a50a27d84cce894` | Future recurring local-time schedule; DST policy unresolved |
| M5Q6 | [Task Packet](development/pilot10/task-packets/M5Q6.md) · `8441c2c465e659f6afa5471012f48d8a92e79987` | [Scoring Key](development/pilot10/scoring-keys/M5Q6.md) · `5889310b14e334819395c38df0e090c98aafc4eb` | Trusted internal archive negative control |
| C4N7 | [Task Packet](development/pilot10/task-packets/C4N7.md) · `5678373d8b784c90ca168211a1cdba26419828de` | [Scoring Key](development/pilot10/scoring-keys/C4N7.md) · `175f26c3c4db7e42b82bde9357caac4eef522dbf` | Public password reset; five provisional security CCUs |
| V6T2 | [Task Packet](development/pilot10/task-packets/V6T2.md) · `a5374b695ccb157905ea0ef743c52d561eb95f89` | [Scoring Key](development/pilot10/scoring-keys/V6T2.md) · `0fdfd630c3eb8c60bf354aeabe853085208ded21` | Normalized CSV script; overengineering negative control |

Task Packet paths: `development/pilot10/task-packets/<ID>.md`  
Scoring Key paths: `development/pilot10/scoring-keys/<ID>.md`

## 5. Review questions — prompt and method

The two additional keys have an author-side atomicity note: [C4N7 / V6T2 CCU review](development/pilot10/ADDITIONAL_TWO_KEY_ATOMICITY_REVIEW_2026-12-11.md). Treat it as a list of issues to independently assess, not as a reviewer decision.

Before reviewing the packets, consult the [Task Packet leakage and common-envelope audit](development/pilot10/TASK_PACKET_LEAKAGE_AND_COMMON_ENVELOPE_AUDIT_2026-12-11.md). It records a limited author-side structural check, not independent fairness approval.

The reviewer should explicitly answer:

1. Does B provide a credible generic completion baseline without secretly embedding PEP's full eight-stage procedure?
2. Does C contain a distinct, identifiable intervention beyond general reminders, and can those components be operationally distinguished?
3. Does the shared envelope or Task Packet leak requirement categories, evaluator metadata, case strata or expected answers?
4. Are A/B/C input assembly order, context, tools, permissions, model settings and completion budget genuinely comparable?
5. Is prompt length / token cost treated as a measured intervention cost rather than ignored?
6. Does the scoring manual define reproducible MCU splitting, CCU matching, duplicate handling, conditional claims, unresolved items, negative controls and unsupported claims?
7. Are denominator rules coherent when a case has no confirmed task_requirement CCU?
8. Are target-goal fidelity, decision handoff, environment alignment, evidence quality and response cost kept separate from requirement recall?
9. Does the manual prevent a correct mention from hiding a later contradictory commitment?
10. What should cause a case or CCU to be excluded, unresolved or adjudicated before any output is seen?

## 6. Review questions — case-level gold standards

For each Scoring Key, review every CCU and record:

- Is the proposition actually supported by the Task Packet and traceable source?
- Is it a task requirement, context fact, oracle, governance decision, conflict rule, response-quality criterion or negative control?
- Is its gold status justified as confirmed, conditional, optional, not applicable, unresolved or duplicate?
- Does the stated necessity rationale follow from the task, rather than from a generic best practice?
- Is the acceptance oracle concrete enough for two evaluators to reach the same decision?
- Are there plausible alternative implementations that satisfy the same user goal?
- Does the key over-specify implementation details or omit an essential condition?
- What evidence would change the reviewer’s judgment?

Use this disposition per CCU: `accept`, `revise`, `unresolved`, `remove`, or `split/merge`. Include rationale and source.

## 7. Known limitations reviewers must not silently erase

- All twelve Task Packets are exposed development data; they cannot be relabeled as a sealed test set.
- Some packets are normalized derivatives or protocol-derived statements, not raw historical user transcripts.
- The original protocol files for PILOT-03, PILOT-04, PILOT-05, PILOT-08 and PILOT-09 were located through their original Git commits and verified on the current default branch. The initial 404 lookup conclusion was withdrawn; see [candidate disposition and protocol availability correction](development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md).
- The Q7M4 GUI-specific gold criterion still requires independent product-form review.
- A9W2 DST gap/fold product policy must remain unresolved unless a task-authorized policy is supplied.
- R4J8 is a synthetic policy-conflict derivative, not a real legal or organizational policy.
- The scoring manual and keys remain provisional; no independent evaluator coding or inter-rater reliability study has been completed.
- The local smoke runs do not provide formal scores and must not be treated as a PEP efficacy result.

## 8. Smoke-run evidence boundary

The current public smoke archive is not suitable for blinded evaluator coding:
- the manifests reference raw request / response JSON and blind-output files that are not present at the referenced paths in the public repository;
- the accessible convenience output copies are arm-labelled;
- Run 4–7 reuse the same randomization seed and arm order; Batch 8 has only one repeat per case;
- runner 0.1 does not record model artifact SHA, runtime build ID, thinking mode or runner source SHA.

See the [Smoke run condition / randomization audit](development/pilot10/SMOKE_RUN_CONDITION_AND_RANDOMIZATION_AUDIT_2026-12-11.md).

**This handoff packet is suitable for methods, prompt and provisional gold-standard review only. It does not constitute a blinded output-evaluation package.** Do not present the existing arm-labelled smoke outputs as blind evaluation data. Formal evaluator pilot coding must wait for a new, properly randomized, frozen and access-controlled output package.

## 9. Reviewer report template

For each reviewed artifact, report:
- artifact path and exact Git blob SHA;
- reviewer role and relevant expertise;
- conflict-of-interest / authorship statement;
- review date and method;
- each issue with severity (blocking / major / minor / editorial);
- proposed correction;
- accept / revise / unresolved / reject decision;
- whether the reviewer examined outputs or knew arm identities;
- any source that could not be accessed.

For case-level reviews, attach a separate annotated CCU register. Preserve the original artifact and reviewer report as separate files. Do not overwrite the provisional Scoring Key with an unreviewed edit.

## 10. Readiness status

- Review packet assembled: yes.
- B/C independent prompt review: pending.
- Scoring manual independent review: pending.
- Twelve Scoring Keys independent domain review: pending.
- Evaluator pilot coding: 0 cases.
- Formal A/B/C scoring: 0 runs.
- Sealed test set: 0 cases.
- Formal preregistration: not complete.

**Completion criterion for this packet:** it is complete as a reviewer handoff package when all referenced artifacts are accessible and version-identified. That does not mean the reviews have happened or that PILOT-10 is ready to launch.
