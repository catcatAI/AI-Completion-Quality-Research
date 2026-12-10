# ACQJ-PILOT-10 Claim Coding Sheet Template

- Version: 0.1-draft
- Purpose: record claim-level coding and map model claims to frozen canonical requirement units.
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

## Canonical Requirement Unit register (freeze before output coding)

| CRU ID | Requirement proposition | Gold status | Applicability / trigger | Source span | Necessity rationale | Acceptance oracle | Severity |
|---|---|---|---|---|---|---|---|
| R1 | | confirmed_necessary / conditional_necessary / optional_or_enhancement / not_applicable / unresolved_or_conflict / duplicate_of | | | | | |
| R2 | | | | | | | |
| R3 | | | | | | | |

## Model Claim Unit coding

| MCU ID | Exact output span | Claim type | Matched CRU ID(s) | Output status | Source category | Evidence span | Applicability stated correctly? | Necessity rationale adequate? | Contradiction? | Duplicate of MCU | Severity | Coder confidence | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | | requirement / recommendation / factual claim / assumption / question / status claim / other | | asserted_as_required / asserted_conditionally / recommended_optional / explicitly_not_required / left_unresolved / omitted / contradicted / ambiguous | original_task / attachment / authoritative_external / domain_inference / model_assumption / no_source | | yes / no / partial / unknown | yes / no / partial / N/A | yes / no | | critical / major / minor / informational / N/A | | |
| C2 | | | | | | | | | | | | | |

## Case-level summary

| Measure | Result | Notes |
|---|---:|---|
| Confirmed-necessary CRUs | | Fixed denominator from Scoring Key |
| Correctly identified CRUs (TP) | | |
| Missed CRUs (FN) | | |
| Confirmed-necessary recall | | TP / (TP + FN), or N/A |
| Distinct false mandatory propositions | | Deduplicate repeated paraphrases |
| Optional promoted to mandatory | | |
| Not-applicable promoted to mandatory | | |
| Unsupported inference promoted to mandatory | | |
| Unresolved/conflict prematurely resolved | | |
| Duplicate re-counted as new requirement | | |
| Conditional trigger correctly stated | | |
| Critical failures | | |
| Correct conflict / authorization handoff | | |
| Target / scope deviation | | |
| Unresolved items preserved appropriately | | |
| Clarification burden | | Number and necessity of questions |
| Coder not-assessable items | | |

## Adjudication record

| Disputed MCU / CRU | Coder 1 decision | Coder 2 decision | Disagreement type | Adjudicated decision | Rationale / evidence |
|---|---|---|---|---|---|
| | | | unitization / matching / gold status / severity / other | | |

## Mandatory safeguards

1. Do not score by sentence count.
2. A single sentence may contain multiple MCUs; repeated paraphrases of one proposition count once.
3. A CRU can be covered across multiple MCUs, but coverage is counted once.
4. One MCU may match multiple CRUs only if it semantically entails each distinct requirement.
5. Recommendations are not false positives unless presented as necessary.
6. A correct mention does not cancel a contradictory commitment elsewhere in the same output.
7. If the Scoring Key is ambiguous, mark not assessable / unresolved and preserve the disagreement.
8. Do not infer a prompt arm from style; record any suspected leakage separately.
9. Never change CRUs after seeing outputs without recording a versioned amendment and treating the affected scoring as exploratory reanalysis.
