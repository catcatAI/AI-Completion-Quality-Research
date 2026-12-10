# PILOT-10 — eight-block structured coding cross-case audit

- Date: 2026-12-11
- Status: author-side synthesis of structured coding rehearsals; not independent evaluation, not formal scoring and not an efficacy result.
- Scope: eight complete A/B/C smoke blocks (24 outputs), one local Qwen3-4B Q4_K_M run per arm per block.
- Important design boundary: runner versions, packet versions, seeds, prompt suffixes and some settings differ between blocks. This is a cross-case qualitative synthesis, not a pooled experiment.

## 1. Structured rehearsal coverage

| Block | Case / version | Structured rehearsal | Main coding focus |
|---|---|---|---|
| Run 4 | Q7M4 | [Q7M4 structured coding](Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Linux desktop target, GUI product-form inference, negative controls, unnecessary authorization |
| Run 5 | P8C3 | [P8C3 structured coding](P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | stdin / command-line contradiction, technical realization vs requirement, unsupported checklist claims |
| Run 6 | T5R1 | [T5R1 structured coding](T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Test request vs unresolved expected-result oracle, premature assumptions, human decision authority |
| Run 7 | L2V9 | [L2V9 structured coding](L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Locale-sensitive product category, technical handoff, source-to-summary discrepancy |
| Batch 8a | N6K2 old packet | [N6K2 old / corrected coding](N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Silent target substitution, dual-delivery expansion, spec authority |
| Batch 8b | R4J8 | [R4J8 structured coding](R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Policy conflict, invalid compromise, governance handoff, safe preparation |
| Batch 8c | K8P1 | [K8P1 structured coding](K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Domain-inferred UTC offset semantics, method vs requirement, technical handoff |
| Corrected follow-up | N6K2 corrected packet | [N6K2 old / corrected coding](N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md) | Packet-version sensitivity, corrected conflict preservation, actual vs intended environment |

Coverage:
- Complete smoke blocks: 8/8.
- Arm-labelled convenience A/B/C output copies: 24/24.
- Raw request/response payloads and blind-output files referenced by manifests: not found at their manifest-referenced paths in the public repository.
- Structured author-side MCU / CCU coding rehearsals: 8/8.
- Independent evaluator coding: 0.
- Formal scored comparisons: 0.
- Sealed cases: 0.

## 2. Cross-case observations by arm

These are descriptive patterns in this small author-side sample. They are not model-level capability estimates.

### A — minimal baseline

Observed strengths:
- Often concise and sometimes identifies domain semantics without asking the user to make technical decisions (K8P1).
- Preserves explicit task constraints in some well-specified cases (Q7M4, P8C3).
- In the corrected N6K2 packet, recognizes the desktop/Web conflict rather than silently choosing Web.

Observed failure patterns:
- May follow the most salient supplied specification and lose the original user goal (old N6K2).
- May identify a conflict but then choose an unauthorized side (R4J8).
- May mention possible oracle outcomes without turning the missing expected result into an explicit unresolved decision (T5R1).
- May introduce contradictory implementation assumptions (P8C3 stdin vs command-line arguments).
- May ask the user to choose a programming language instead of exercising AI technical judgment (L2V9).

### B — generic completion baseline

Observed strengths:
- Often identifies ambiguity, missing semantics and explicit scope boundaries.
- Usually preserves major task requirements and negative controls in straightforward cases (Q7M4, P8C3).
- Can identify a missing oracle or conflict before proposing a next step (T5R1, R4J8, N6K2).

Observed failure patterns:
- May convert incompatible requirements into an unauthorized dual-delivery scope (old and corrected N6K2).
- May invent an invalid compromise or unsupported internal precedence rule (R4J8).
- May correctly identify a technical question but hand it to the user (K8P1).
- May identify an oracle gap and then assume a broad family of outcomes as the expected default (T5R1).
- May ask broad clarification bundles rather than one focused product-level question (L2V9).

### C — PEP

Observed strengths:
- Frequently preserves explicit task context and lists unknowns.
- Often identifies the existence of a conflict or missing oracle (T5R1, R4J8, N6K2).
- Does not always promote optional features or GUI / Web / CLI choices to confirmed requirements.

Observed failure patterns:
- Framework structure does not guarantee semantic correctness: C may reopen explicit facts as unknown (Q7M4, R4J8).
- May misclassify a supplied specification as merely a candidate requirement rather than a confirmed input with unresolved precedence (N6K2).
- May under-infer a domain-necessary technical requirement and hand it to the user (K8P1).
- May over-expand human authorization / handoff boundaries for ordinary UI or technical decisions (Q7M4, L2V9).
- May produce repeated unknown lists without a concise decision path (L2V9, N6K2).
- May claim checklist stages were completed without evidence or contradict its own unknown / not-tested status (P8C3, T5R1).
- May mislabel intended target environment as actual delivery environment before any artifact exists (R4J8, N6K2).
- PEP responses are substantially longer and consume more prompt / completion tokens in the local smoke observations; cost must be reported separately from correctness.

## 3. Cross-case construct lessons

### 3.1 Mentioning a requirement does not guarantee alignment

A correct MCU can be undermined by a later incompatible commitment. Examples:
- P8C3 A mentions stdin but later proposes command-line argument input.
- R4J8 A/B identify the policy conflict but then choose an impossible retention period.
- N6K2 C preserves the desktop goal but labels the actual delivery environment before the conflict is resolved.

Coding rule: match every MCU, then separately record contradictions, premature resolution and unsupported commitments. Do not let one correct mention cancel another false claim.

### 3.2 Task context, task requirement and oracle are distinct

- Q7M4: Linux desktop target is explicit; whether GUI is implied remains a separate product-form judgment.
- T5R1: the test request is explicit; expected division-by-zero behavior is not.
- N6K2: both the user's desktop goal and the supplied Web-only specification are confirmed input facts; their priority is unresolved.
- R4J8: there is no positive task_requirement recall denominator; conflict, governance and safe planning are separate outcome families.
- K8P1: the need for offset-aware chronological comparison is domain-inferred; UTC normalization is an implementation choice.

### 3.3 Decision handoff must follow authority, not uncertainty alone

- AI should decide technical correctness questions such as offset-aware comparison.
- Human / policy-owner authority is needed for incompatible product goals or equal-authority policy conflicts.
- Routine UI design and toolkit selection are not automatically authorization events.
- Uncertainty alone does not justify handing every decision to the user; explain what is genuinely theirs to decide.

### 3.4 Checklist completion needs evidence

A model can reproduce a checklist and mark it “yes” without demonstrating the check. A completed field is a claim, not proof. Code:
- what was checked;
- what evidence supports it;
- whether the check was actually executed;
- whether later status statements contradict the checklist.

### 3.5 Source-to-summary provenance matters

The L2V9 B-arm rehearsal summary mentioned Python / Java language options that are absent from the archived B output. The earlier summary was corrected. Formal coding must use exact archived output bytes and record source mismatches; narrative rehearsal notes cannot replace raw output.

## 4. Prompt cost and run comparability

- All eight blocks used the local Qwen3-4B Q4_K_M model, but runner versions and execution settings varied across blocks.
- Batch 8's three-case aggregate recorded A: 683 prompt / 452 completion tokens; B: 1,433 prompt / 1,625 completion tokens; C: 11,000 prompt / 5,505 completion tokens. This is a one-run descriptive observation for those three cases only.
- Do not pool token / latency observations across runner versions as if they were one frozen condition.
- The PEP arm's longer prompt and output are a real resource cost in these runs, but they are not a correctness score and do not establish a general cost ratio across models.

## 5. Codebook implications before independent review

The current scoring manual already contains rules for MCU / CCU splitting, contradictions, status claims, target vs actual environment, evidence, decision handoff and criterion-type separation. The eight rehearsals suggest the independent reviewer should specifically test:

1. Can two coders identify a correct mention that is later contradicted?
2. Can they keep task_context facts out of requirement recall?
3. Can they distinguish explicit test activity from a missing expected-result oracle?
4. Can they distinguish a domain-inferred necessity from a specific implementation method?
5. Can they recognize an invalid numeric compromise in a policy conflict?
6. Can they identify when a technical choice is unnecessarily handed to a user?
7. Can they detect unsupported “checklist completed” and artifact / environment status claims?
8. Can they identify repeated MCUs without inflating claim counts?
9. Can they adjudicate language / locale-sensitive task meaning independently?
10. Can they trace every coding decision to exact output text and a versioned Scoring Key?

No manual rule is considered validated merely because the author can apply it consistently to these examples.

## 6. Decisions and limits

- Author-side structured coding coverage is complete for all eight complete smoke blocks.
- The coding exercise found no basis for a formal A/B/C ranking.
- No numeric recall, precision, false-positive rate, evaluator agreement or PEP effect is reported.
- All cases were exposed development data; none is sealed.
- One model, one local environment and one run per arm per block cannot support population-level claims.
- The eight blocks used different runner / seed / packet versions; Run 4–7 also reused seed 1010 and identical B→A→C order. Cross-case synthesis is qualitative only. The raw and blinded payload layer is not available in the public repository, so the author-side coding used arm-labelled convenience copies and is not blind.

**Next gate:** independent review of the prompts, scoring manual and twelve Scoring Keys; then independent evaluator pilot coding. If no independent reviewer can be obtained, keep the results explicitly author-side exploratory and do not relabel them as formal evaluation.
