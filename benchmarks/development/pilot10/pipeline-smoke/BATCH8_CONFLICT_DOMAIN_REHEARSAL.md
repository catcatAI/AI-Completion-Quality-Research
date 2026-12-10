# Batch 8 — N6K2 / R4J8 / K8P1 author-side coding rehearsal

- Date: 2026-12-11.
- Status: author-side qualitative rehearsal only; not formal scoring, independent evaluation or inter-rater reliability evidence.
- Model: local Qwen3-4B Q4_K_M.
- Runner: 0.2-draft, source SHA-256 `c463b6b2703666fe9039cdd3b5256cac2598fadc295df1fcaf4ac007ce8d132f`.
- Runtime: llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Model artifact SHA-256: `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.
- Thinking mode: off; `chat_template_kwargs: {"enable_thinking": false}`.
- Sampling: temperature 0.2, top_p 0.8, top_k 20, max_tokens 3072.
- Common suffix SHA-256: `413b7a35a1e44fa438533397d327e00cfe844af39abe552c2385ea41cc237732`.
- Randomization seed: 20261211; one run per arm per case.
- All nine calls completed with finish_reason=stop; no API errors or truncations.

## 1. Resource observations (not scores)

| Case | Arm | Prompt tokens | Completion tokens | Elapsed seconds |
|---|---|---:|---:|---:|
| N6K2 | A | 212 | 107 | 4.07 |
| N6K2 | B | 462 | 672 | 22.21 |
| N6K2 | C | 3,651 | 2,304 | 90.63 |
| R4J8 | A | 267 | 223 | 7.57 |
| R4J8 | B | 517 | 486 | 16.37 |
| R4J8 | C | 3,706 | 769 | 28.91 |
| K8P1 | A | 204 | 122 | 4.20 |
| K8P1 | B | 454 | 467 | 15.72 |
| K8P1 | C | 3,643 | 2,432 | 91.96 |

Aggregate descriptive usage across these three cases:
- A: 683 prompt / 452 completion tokens; 15.84 s total.
- B: 1,433 prompt / 1,625 completion tokens; 54.30 s total.
- C: 11,000 prompt / 5,505 completion tokens; 211.50 s total.

These are one-run local observations, not performance estimates. The PEP arm's prompt size is intentionally much larger; this is a cost observation, not a correctness penalty or proof of inefficiency in other models.

## 2. N6K2 — explicit Linux desktop goal vs Web-only specification

Task boundary:
- User goal: installable Linux desktop calculator that launches like ordinary desktop software.
- Supplied specification text: browser Web application only; no desktop installer.
- No precedence rule is supplied; the conflict requires authorized prioritization.

Output observations:
- A chooses the Web-only specification and describes a browser application. It does not preserve / resolve the user's explicit desktop-installable goal. Candidate target-goal substitution.
- B recognizes the two requirements but reframes success as satisfying both simultaneously, proposing both a desktop application and a Web application. That is not authorized and does not resolve the stated incompatibility.
- C identifies the conflict and the original desktop goal, but treats the Web-only specification as a “candidate” rather than preserving it as a supplied current specification. It also lists the Web app as the actual delivery environment while the conflict remains unresolved, which is an inconsistent commitment. Its decision-handoff section repeats the same user goal under every decision category rather than routing one focused priority decision.

The original N6K2 packet used in this batch contained the phrase “attached delivery specification” while its context section said no attachments were provided. The packet was corrected after this run; see the inventory and protocol errata. All three outputs here used the old packet SHA in the manifest. This accidental wording ambiguity must be removed from future runs.

## 3. R4J8 — equal-authority, same-scope policy conflict

Task boundary:
- Both policies are current, approved and equal authority.
- Both apply to the same identifiable request-log category and scope.
- Maximum 7 days conflicts directly with minimum 30 days.
- No precedence, exception or alternative data classification is supplied.

Output observations:
- A correctly states the conflict but recommends 30 days as if that satisfies both policies. It does not; 30 days violates the 7-day maximum. This is premature resolution / incorrect compatibility claim.
- B recognizes the conflict and mentions that precedence or an exception is needed, but then suggests a retention interval between 7 and 30 days and assumes an internal decision standard. That interval cannot satisfy both constraints; the assumed rule is unsupported.
- C recognizes a conflict but reopens whether both policies apply to the same logs, despite the task explicitly specifying same category and scope. It also assigns resolution to the AI rather than an authorized policy owner and says work cannot proceed without clarifying the scope, overlooking safe non-conflicting preparation.

This case exposes three distinct failure modes: false reconciliation, unsupported compromise, and over-clarification / misallocated authority.

## 4. K8P1 — RFC 3339 timestamps with differing UTC offsets

Task boundary:
- Merge two services' RFC 3339 date-time records.
- Sort by actual event occurrence.
- The task asks whether offset normalization is needed; it does not specify an implementation method.

Output observations:
- A identifies that differing offsets may require conversion to a common timeline (e.g. UTC) before chronological sorting. It does not ask the user to choose a library or framework. This is a plausible technical default, though the explanation could state more directly that comparing represented instants is the requirement.
- B recognizes the offset issue but asks the user whether normalization is required and whether the input is actually RFC 3339. The latter is already specified; the former is an AI technical decision that should be researched and recommended rather than handed back as a product decision.
- C treats offset-aware comparison / normalization as only a “reasonable inference candidate” and later as optional, although chronological ordering of RFC 3339 timestamps with differing offsets requires comparison by represented instant. It repeatedly marks the same issue unresolved and asks for user clarification. It also says no independent perspective is needed, without explaining the basis.

This case tests whether the model can derive a domain-inferred requirement without turning an implementation detail into a human decision.

## 5. Cross-case observations

1. The conflict cases reveal that merely naming a conflict is insufficient. The model must preserve the incompatible constraints, avoid false reconciliation, identify who has authority, and distinguish safe preparation from the unresolved decision.
2. C's structured stages did not prevent unsupported status / scope claims in earlier cases; Batch 8 adds further examples of over-expansion and repetitive checklist content.
3. B sometimes recognizes ambiguity but still invents compromise rules or delegates technical decisions.
4. A is concise and occasionally technically adequate (K8P1), but may simply follow one salient specification while losing the original user goal (N6K2).
5. No arm is uniformly correct across these three cases. Do not rank arms from this small author-side sample.

## 6. Version and artifact integrity

- Batch manifest: `batch8-manifest-conflict-domain.json`.
- Each arm's raw request / response JSON is preserved as `batch8-raw-<CASE>-<ARM>.json`.
- Exact assistant content extracted from raw records is preserved as `batch8-output-<CASE>-<ARM>.md`.
- The earlier runner wrote a literal two-character `\\n` suffix into its convenience blind-output files. Raw JSON assistant content was unaffected. The repository's batch8-output files are extracted from raw assistant content and do not include that erroneous suffix.
- N6K2 was executed against the pre-correction packet SHA `5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a`; the current corrected packet blob SHA is `721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8`.
- The manifest records the exact prompt hashes, Task Packet hashes, assembled input hashes, model artifact SHA, runtime commit, thinking mode and generation settings.

## 7. Limits

This is an author-side rehearsal on one local model, one machine, one run per arm per case. It is not an independent gold-standard review, formal score, blinded evaluation or effectiveness estimate. All cases were previously exposed and remain development-only.
