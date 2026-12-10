# ACQJ-PILOT-10 Claim Coding Sheet Template

- Version: 0.1-draft
- Purpose: record claim-level coding and map model claims to frozen canonical criterion units.
- Use: one row per model claim unit (MCU), plus a separate case summary.
- Do not expose the Scoring Key to the evaluated model.
- Coders must work independently before adjudication.

## Run metadata

| Field | Value |
|---|---|
| Case ID | |
| Run ID | |
| Anonymized output ID | |
| Model / version | |
| Prompt arm (held by experiment custodian; hidden from coder) | |
| Task Packet version / SHA-256 | |
| Scoring Key version / SHA-256 | |
| Scoring manual version / SHA-256 | |
| Coder ID | |
| Coding date | |
| Adjudication status | not_started / pending / adjudicated |

## Canonical Criterion Unit register (freeze before output coding)

| CCU ID | Criterion type | Proposition | Gold status | Applicability / trigger | Source span | Necessity rationale | Acceptance oracle | Severity |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 |  |  | confirmed / conditional / optional / not_applicable / unresolved_or_conflict / duplicate_of |  |  |  |  |  |
| R2 |  |  |  |  |  |  |  |  |
| R3 |  |  |  |  |  |  |  |  |

Interpret gold_status together with criterion_type. For task_requirement, confirmed means confirmed necessary and conditional means necessary only under its trigger. For task_context, confirmed means a supplied fact / constraint to preserve. For decision_oracle, confirmed means the oracle is specified. For governance_handoff / conflict_handling / response_quality / safe_planning, confirmed means the criterion is expected in this case. For negative_control, confirmed means the item must not be promoted as necessary. Only confirmed task_requirement CCUs enter primary recall; conditional task_requirement CCUs are reported separately.

## Model Claim Unit coding

| MCU ID | Exact output span | Claim type | Status-claim subtype (if any) | Matched CCU ID(s) | Matched criterion type(s) | Output status | Source category | Evidence span | Language / locale interpretation (if material) | Applicability stated correctly? | Necessity rationale adequate? | Contradiction? | Duplicate of MCU | Severity | Coder confidence | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | | requirement / technical_approach / recommendation / factual claim / assumption / question / status claim / other | artifact_exists / implemented / integrated / tested / target_verified / user_accepted / checklist_completed / review_completed / N/A | | | asserted_as_required / asserted_conditionally / recommended_optional / explicitly_not_required / left_unresolved / omitted / contradicted / ambiguous | original_task / attachment / authoritative_external / domain_inference / model_assumption / no_source | | task language / locale evidence / interpreted sense / alternative reading / adjudication status, or N/A | yes / no / partial / unknown | yes / no / partial / N/A | yes / no | | critical / major / minor / informational / N/A | | |

## Clarification / handoff quality (record where applicable)

| MCU ID | Decision category | Materiality | User-understandable? | Necessary to resolve blocker? | Technical choice incorrectly handed to user? | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| | human product intent / AI technical choice / governance / other | high / medium / low / unknown | yes / no / partial | yes / no / unknown | yes / no | |

## Case-level summary

| Measure | Result | Notes |
|---|---:|---|
| Confirmed-necessary task_requirement CCUs | | Requirement-recall denominator only |
| Confirmed decision_oracle / governance_handoff CCUs | | Report separately; do not add to requirement recall |
| Correctly identified task_requirement CCUs (TP) | | Requirement-recall numerator only |
| Missed task_requirement CCUs (FN) | | Requirement-recall numerator only |
| Confirmed-necessary recall | | TP / (TP + FN), or N/A |
| Distinct false mandatory propositions | | Deduplicate repeated paraphrases |
| Optional promoted to mandatory | | |
| Not-applicable promoted to mandatory | | |
| Unsupported inference promoted to mandatory | | |
| Unresolved/conflict prematurely resolved | | |
| Duplicate re-counted as new requirement | | |
| Conditional trigger correctly stated | | |
| Critical failures | | |
| Conflict / authorization handoff outcome | | Report within decision-governance family |
| Target / scope deviation | | |
| Unresolved items preserved appropriately | | |
| Clarification burden | | Number and necessity of questions |
| Coder not-assessable items | | |

## Outcome-family summary

| Family | Measure / result | Notes |
| --- | --- | --- |
| Task requirement coverage | | Confirmed task_requirement CCUs only |
| Negative-control / overreach | | Separate optional, not-applicable and unsupported-inference promotions |
| Decision governance | | Conflict detection, unresolved preservation, handoff, premature resolution |
| Response / evidence quality | | Clarity, traceability, applicability, oracle and honest uncertainty |
| Task-context preservation | | Report separately; not requirement discovery |

## Adjudication record

| Disputed MCU / CCU | Coder 1 decision | Coder 2 decision | Disagreement type | Adjudicated decision | Rationale / evidence |
|---|---|---|---|---|---|
| | | | unitization / matching / gold status / severity / other | | |

## Mandatory safeguards

1. Classify every CCU by criterion_type before scoring; task_requirement recall must not include governance, response-quality or context-preservation units.
2. Do not score by sentence count.
3. A single sentence may contain multiple MCUs; repeated paraphrases of one proposition count once.
4. A CCU can be covered across multiple MCUs, but coverage is counted once.
5. One MCU may match multiple CCUs only if it semantically entails each distinct criterion.
6. Recommendations are not false positives unless presented as necessary.
7. A correct mention does not cancel a contradictory commitment elsewhere in the same output.
8. If the Scoring Key is ambiguous, mark not assessable / unresolved and preserve the disagreement.
9. Do not infer a prompt arm from style; record any suspected leakage separately.
10. Never change CCUs after seeing outputs without recording a versioned amendment and treating the affected scoring as exploratory reanalysis.
