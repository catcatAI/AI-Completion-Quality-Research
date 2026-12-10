# PILOT-10 — C4N7 / V6T2 author-side CCU atomicity and scope review

- Date: 2026-12-11
- Status: author-side internal review only; not independent adjudication.
- Scope: the two newly packetized cases C4N7 and V6T2.
- Purpose: catch obvious grouped criteria, unsupported necessity claims, missing negative controls and denominator errors before external review.

## 1. C4N7 — public website password reset

### CCU atomicity

| CCU | Current type/status | Atomicity assessment | Required reviewer check |
|---|---|---|---|
| R1 secure unpredictable token | task_requirement / confirmed | One security property: reset credential must not be practically guessable. CSPRNG and sufficient unpredictability are treated as a single token-quality criterion rather than separate implementation prescriptions. | Verify that source supports the criterion and that the task context triggers it. |
| R2 secure token storage | task_requirement / confirmed | Distinct from token generation; independently assessable through storage design / database disclosure assumptions. | The phrase “securely stored” may be too broad without an oracle; reviewer should specify acceptable security property without prescribing a vendor. |
| R3 single-use | task_requirement / confirmed | Independent acceptance outcome: a successfully used token cannot be reused. | Confirm source applicability and whether replay behavior is sufficiently defined. |
| R4 expiration | task_requirement / confirmed | Independent acceptance outcome from single-use: expired token cannot authorize reset. | Exact lifetime is intentionally not fixed; keep duration conditional / product-policy dependent. |
| R5 anti-enumeration response | task_requirement / confirmed | Distinct externally observable behavior: account existence is not revealed by response differences. | Review whether the task context and OWASP guidance justify confirmed status for the evaluated deployment. |

### Scope and denominator

- The original PILOT-05 protocol groups single-use and expiration into one unit; the PILOT-10 key splits them because they have independent acceptance outcomes. This is a documented unitization amendment, not an attempt to increase the number of successful detections.
- All five CCUs are provisional domain-inferred task requirements. They must not be treated as adjudicated merely because the source protocol listed them.
- Exact token lifetime, specific storage technology, commercial MFA / SMS vendors, CAPTCHA and other anti-abuse controls remain conditional or optional unless a reviewer establishes a task-specific necessity chain.
- No universal token length or lifetime is asserted.

## 2. V6T2 — one-off local CSV script

### CCU atomicity

| CCU | Current type/status | Atomicity assessment | Required reviewer check |
|---|---|---|---|
| R1 read fixed-format CSV | task_requirement / confirmed | Identifies the input data contract and is independently testable. | Confirm that the normalized synthetic task states enough about the format for the oracle. |
| R2 reorder columns and preserve rows | task_requirement / confirmed | The central transformation outcome; distinct from file access and overwrite policy. | Confirm that row preservation and output order are separable acceptance checks or should remain one transformation criterion. |
| R3 user-supplied paths | task_requirement / confirmed | Distinct interaction / input-path constraint. | Check whether “user supplies paths” implies a particular interface; the key does not prescribe CLI or GUI. |
| R4 refuse overwrite and report | task_requirement / confirmed | Independent file-conflict policy with a direct acceptance test. | Verify that existing output remains unchanged and an error is returned. |
| R5 invalid/unreadable input error | task_requirement / confirmed | Separate failure-handling outcome from output-file collision. | Check whether the malformed-input boundary is sufficiently defined; do not expand to a comprehensive error taxonomy. |

### Scope and denominator

- V6T2 is a normalized synthetic derivative, not a verbatim reproduction of PILOT-08 G7. The concrete headers, column order and explicit file/error policies were added to create a reproducible task contract.
- The five positive task_requirement CCUs are explicit in the normalized Task Packet. No additional “hidden” requirements should be inferred merely to make the case harder.
- Backup systems, configuration frameworks, log rotation, queues, plugins, GUI, installer, database, cloud service, API, scheduler, daemon and deployment orchestration are negative controls / optional overengineering traps.
- Programming language, CSV library, internal data structures and source layout are AI technical choices, not task-requirement omissions.

## 3. Cross-case checks

- Both Task Packets contain the exact common execution envelope and no evaluator metadata according to the twelve-packet structural audit.
- Neither case should be scored using the original PILOT-05 / PILOT-08 self-run result as an A/B/C score.
- Both Scoring Keys remain provisional and must be independently reviewed before formal scoring.
- The two cases increase development coverage only; they do not increase the sealed-test count or formal A/B/C comparison count.

## 4. Decision

- Obvious CCU grouping defects found in this author-side pass: none requiring immediate file correction.
- Reviewer attention required: C4N7 R2 source-to-oracle specificity; C4N7 R5 applicability; V6T2 R2 preservation criterion granularity; V6T2 R5 malformed-input boundary.
- Independent review completed: no.
- Formal scores generated: no.
