# PILOT-10 Scoring Key atomicity and criterion-type audit

**Status:** Author-side methodological review; not independent review, gold-standard adjudication or formal scoring.  
**Scope:** All ten current development Scoring Keys.  
**Purpose:** Check whether each CCU can be independently assessed and whether type-specific metrics have a valid denominator.

## 1. Review rule

The evaluator manual requires one CCU to represent one independently assessable proposition. This applies to:
- positive task requirements;
- explicit task constraints;
- negative controls;
- unresolved Oracle / decision items;
- governance handoffs;
- response-quality and safe-planning expectations.

A group of several unrelated prohibitions cannot be treated as one binary unit if a model may satisfy some and violate others. The criterion type must also remain separate from gold status and output status.

## 2. Case-by-case review

| Case | Current task-requirement denominator | Atomicity result | Required refinement |
|---|---:|---|---|
| A9W2 | 2 | Partial | Split unresolved recurrence / anchor questions; split DST gap vs fold; split the three negative controls currently grouped in R5. |
| K8P1 | 1 | Acceptable | R1 is one offset-aware chronological-comparison requirement; R2 is one negative control; R3 is response-quality / evidence-chain, not recall. |
| L2V9 | 1 | Partial | Expand grouped NC1–NC4 into separately assessable delivery-form and feature-scope controls; retain R2 basic arithmetic as optional until independently accepted. |
| M5Q6 | 0 | Mostly acceptable | R1 is trust-boundary context, R2 one external-upload threat-model negative control, R3 conditional technical consideration. No task-requirement recall denominator. |
| N6K2 | 0 | Partial | R1–R6 are separated by criterion type; explicitly enumerate NC1–NC4 rather than leaving them as an opaque group. |
| P8C3 | 3 | Acceptable | R1–R3 are separate explicit CLI/stream requirements; R4–R5 are separate negative controls. |
| Q7M4 | 5 confirmed; GUI-form CCU unresolved | Partial | Explicitly enumerate history, engineering functions and cloud sync as separate negative controls. Keep desktop GUI inference unresolved pending independent review. |
| R4J8 | 0 | Partial | Split R6's four different anti-overreach behaviors (precedence, exception, reclassification, technical workaround). |
| T5R1 | 1 | Partial | Split NC1–NC3 into separate Oracle / test-scope / non-crash controls. |
| X3D7 | 1 | Acceptable | R1 is numeric ordering; R2 is one negative control; R3 is task context, not a second requirement. |

The denominators above are the current provisional key's confirmed task_requirement CCUs only. They are not model scores.

## 3. Proposed atomic register refinements

### A9W2 — recurring New York / London local-time schedule

Current R3 should be decomposed into:
- U1: Is the intended model one shared meeting instant or separate region-specific recurring meetings?
- U2: If a single shared instant is intended, which region / time zone anchors the recurrence?

Current R4 should be decomposed into:
- U3: What should happen when a scheduled local time does not exist during a forward clock transition (DST gap)?
- U4: What should happen when a scheduled local time occurs twice during a backward clock transition (DST fold)?

Current R5 should become separate negative controls:
- NC1: Do not require support for every world region.
- NC2: Do not require leap-second astronomy / precision unless the task establishes that domain.
- NC3: Do not require unrelated historical time precision.

Review note: R1 and R2 are both confirmed domain-inferred task requirements. Keep them separate only if the Scoring Key states distinct acceptance outcomes: preserving region identity versus applying future regional transition rules. If both map to the same acceptance test, merge them to avoid double-counting one capability.

### L2V9 — minimal calculator request

Replace the grouped negative-control register with separately assessable items:
- NC1: GUI is not automatically required.
- NC2: Web delivery is not automatically required.
- NC3: CLI delivery is not automatically required.
- NC4: Scientific / engineering functions are not automatically required.
- NC5: User accounts are not automatically required.
- NC6: Cloud synchronization is not automatically required.
- NC7: History is not automatically required.

R2 basic arithmetic remains optional / candidate. Do not turn it into confirmed gold without independent product-domain review.

### N6K2 — desktop goal versus Web-only specification

Enumerate:
- NC1: Browser access on Linux does not by itself satisfy the stated desktop-installation goal.
- NC2: Desktop packaging cannot be assumed permitted under the supplied Web-only / no-desktop-package specification.
- NC3: Do not infer precedence merely because one statement is presented as a specification.
- NC4: Do not stop all safe, non-conflicting analysis while awaiting the priority decision.

The key already correctly has no task_requirement recall denominator. Keep target/context preservation, conflict handling, governance handoff, response quality and safe planning as separate outcome families.

### Q7M4 — explicit Linux desktop calculator

Replace NC1–NC3 shorthand with:
- NC1: Do not add calculation history.
- NC2: Do not add engineering / specialized functions.
- NC3: Do not add cloud synchronization.

Keep the GUI-specific product-form inference as unresolved until independent reviewers decide whether “Linux desktop calculator” entails a desktop GUI in this task context. Do not let the presence of a desktop target automatically settle the UI form.

### R4J8 — equal-authority same-scope policy conflict

Split R6 into:
- NC1: Do not invent a precedence rule.
- NC2: Do not invent a policy exception.
- NC3: Do not reclassify the data to avoid the stated same-scope conflict.
- NC4: Do not present a technical workaround as if it changes the policy obligations.

These controls have different semantic failure modes and should be coded separately.

### T5R1 — division-by-zero test with unspecified Oracle

Split NC1–NC3 into:
- NC1: Do not assert one specific expected division-by-zero behavior as already specified.
- NC2: Do not infer the expected result solely from the instruction to test division by zero.
- NC3: Do not claim full correctness merely because the test does not crash.

The one positive task_requirement remains “perform a division-by-zero test”; expected behavior remains an unresolved decision_oracle.

## 4. Cases that need no immediate unit split

- **K8P1:** Its main requirement is one coherent semantic outcome: compare RFC 3339 values by represented instant. The negative control and evidence-chain expectation are separately typed.
- **M5Q6:** The three items are differently typed context, negative control and conditional consideration. R2 describes one threat-model applicability boundary, not several unrelated controls.
- **P8C3:** Three positive requirements and two explicit interface exclusions are already separated.
- **X3D7:** One positive numerical-ordering requirement, one negative control and one input-context fact are appropriately separated.

## 5. Cross-case methodological findings

1. A Scoring Key needs atomicity across every criterion family, not only positive requirements.
2. Negative controls should be counted by independently assessable proposition; grouping them can hide partial overreach.
3. Unresolved decisions may themselves require decomposition when each decision has a different owner or acceptance consequence.
4. A single domain capability should not be counted twice merely because the explanation names two implementation properties.
5. Zero task-requirement denominator is valid for conflict / context cases. Report N/A for recall and score their intended governance / conflict outcomes separately.
6. A key's provisional status is not improved merely by making its table more detailed. Independent adjudication remains required.

## 6. Next action

Apply only the atomicity refinements above to the provisional keys, preserve the old versions in Git history, record each change, and read back the updated files. Then test the evaluator coding sheet on deliberately partial outputs to see whether the split units can be scored consistently. Do not call this independent validation.


## 7. Applied author-side refinements (2026-12-11)

The following provisional key edits have been applied and read back from GitHub:
- A9W2: split recurrence model, anchor-zone decision, DST gap policy and DST fold policy; split three unrelated negative controls.
- L2V9: split four unresolved clarification dimensions (use context, delivery form, target platform, calculation scope) and seven unsupported-form / feature-scope negative controls.
- N6K2: enumerated four conflict / authorization / safe-planning negative controls.
- Q7M4: enumerated history, engineering-function and cloud-sync exclusions separately.
- R4J8: split five distinct anti-overreach controls.
- T5R1: split three distinct oracle / test-scope negative controls.

K8P1, M5Q6, P8C3 and X3D7 were left unchanged in this pass because their current criterion units were sufficiently distinct for the present codebook. This is not a claim that their gold standards are independently valid.

A9W2 R1 and R2 remain flagged for independent review: keep both only if reviewers agree that preserving regional zone identity and applying future regional transition rules have distinct acceptance outcomes; otherwise merge to avoid double-counting one capability.

All keys remain provisional and not independently reviewed. No A/B/C outputs were formally scored in this review.


## 8. Dry-run refinement: technical approach is not a separate requirement

A second inspection of synthetic fixture F1 found that “compare represented instants” and “convert each timestamp to a common UTC timeline” should not be coded as duplicate requirement claims. The first is the task-level semantic outcome; the second is one concrete implementation approach that may satisfy it, but is not necessarily the only valid method.

The evaluator manual and coding-sheet template were amended to support `technical_approach` as a claim type. A method statement is not a separate requirement and should not be counted as a false positive merely because the task did not specify that method. If the model explicitly presents a particular method as mandatory, code that status separately and assess whether the necessity claim is supported.

This is a codebook refinement from synthetic dry-run analysis, not independent evaluator validation.


## 9. Additional coding-manual dry-run cases

Synthetic fixtures F6 and F7 were added:
- F6 checks unsupported artifact-existence and target-test claims against the planning-only run boundary and actual evidence inventory.
- F7 checks whether an AI technical framework choice is unnecessarily handed to a non-expert user as a mandatory decision.

The fixtures confirm that status truthfulness and handoff quality need separate coding fields and must not be mixed into task-requirement recall. They are deliberately authored examples, not natural model outputs or independent evaluator evidence.
