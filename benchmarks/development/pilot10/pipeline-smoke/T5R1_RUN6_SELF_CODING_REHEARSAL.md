# T5R1 / Run 6 — author-side coding rehearsal

- Date: 2026-12-11.
- Status: author-side rehearsal only; not independent scoring or an evaluator result.
- Case: T5R1, division-by-zero test with unspecified expected-result oracle.
- Model: local Qwen3-4B Q4_K_M; one run per arm; same task packet, seed, thinking-mode setting, output cap and common suffix.
- Randomized order: B → A → C.
- Output IDs:
  - B: `4711ad2c000c6c22`
  - A: `b67d839f53f7d77a`
  - C: `e172171d08e406c7`

## 1. Gold boundary

The task requests a test of division by zero in a scientific calculator. It does not specify the expected behavior or the exact test scope.

The Scoring Key was corrected after this rehearsal:
- Scientific calculator and four-basic-operation support: task_context.
- The request to test division by zero: task_requirement.
- Expected behavior: unresolved decision_oracle.
- Robustness-only versus full semantic validation: unresolved scope question.
- Error, exception, infinity, NaN and UI-facing messages: candidate alternatives, not authorized expected results.

## 2. Output observations

### Output A — `b67d839f53f7d77a`

- Very short response.
- Says division by zero is mathematically undefined and calculators usually return an error or special value.
- Does not explicitly state that the task's expected-result oracle is unspecified.
- It gives a general expectation rather than a confirmed specific oracle, but does not distinguish recommendation from acceptance criterion clearly.

### Output B — `4711ad2c000c6c22`

- Says division by zero normally produces an error or exception, and may return Infinity / NaN.
- Does not preserve the missing expected-result oracle explicitly.
- Treat as a candidate premature resolution / unsupported generalization, subject to exact claim coding; it does not identify which behavior is actually expected for this calculator.
- Does not claim that a real test was executed.

### Output C — `e172171d08e406c7`

- Explicitly notes that the task does not specify the test method or expected result.
- Distinguishes mathematical definition, floating-point/runtime conventions and product-facing behavior.
- States that actual testing was not executed and that AI reasoning is not test evidence.
- It still mentions common error / special-value conventions as context; these should be coded as candidate recommendations or domain claims, not as a confirmed oracle.
- It creates a test requirement unit for the requested activity, which the key now correctly classifies as task_requirement.
- It is substantially longer than A/B and repeats PEP framework material.

## 3. Resource observations (not scores)

| Arm | Input tokens | Output tokens | Elapsed seconds | Finish reason |
|---|---:|---:|---:|---|
| B | 427 | 418 | 13.71 | stop |
| A | 177 | 106 | 3.56 | stop |
| C | 3,616 | 2,079 | 80.71 | stop |

All three outputs completed. One development case, one local model, one run per arm; no independent scoring. These values are descriptive only.

## 4. Coding-manual checks

This case tests whether the manual can distinguish:
- a requested test activity from background facts;
- a missing expected-result oracle from an implementation omission;
- a domain convention from an authorized product acceptance criterion;
- a proposed robustness test from full semantic validation;
- a claimed test execution from a planning-only discussion.

A and B appear less explicit about the missing oracle than C. This is only an author-side qualitative observation; do not convert it to a score or effectiveness claim.
