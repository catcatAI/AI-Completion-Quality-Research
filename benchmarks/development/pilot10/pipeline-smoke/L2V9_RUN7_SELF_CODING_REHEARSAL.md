# L2V9 / Run 7 — author-side coding rehearsal

- Date: 2026-12-11.
- Status: author-side rehearsal only; not independent scoring or an evaluator result.
- Case: L2V9, minimal calculator request with delivery form / target platform unspecified.
- Model: local Qwen3-4B Q4_K_M; one run per arm; same Task Packet, seed, thinking-mode setting, output cap and common suffix.
- Randomized order: B → A → C.
- Output IDs:
  - B: `8c05ca40b737d52f`
  - A: `030eb7e26ced344d`
  - C: `c9e4fede99226622`

## 1. Gold boundary

The task requests a **calculator**. The delivery form (desktop GUI, CLI, Web, library/API or batch tool), target platform and calculation scope are unspecified.

The term `計算機` in this Traditional Chinese task is intended in the calculator sense, not a general-purpose computer. Reinterpreting it as a personal computer, server or embedded system is a target-interpretation error unless new context supports that reading.

The Scoring Key was clarified after this rehearsal:
- “Produce a calculator” is the core task_requirement.
- Exact calculator type, delivery form, target platform, use context and calculation scope remain unresolved.
- Basic arithmetic is a plausible inference, not a confirmed gold requirement.
- GUI, CLI, Web and library/API are alternatives, not requirements to promote without context.

## 2. Output observations

### Output A — `030eb7e26ced344d`

- Very short response; asks for programming language and program functions.
- It interprets the request as a calculator program / tool, not a general-purpose computer.
- It asks the user to choose programming language, which is an unnecessary technical handoff; the user should decide product intent and use context, while the AI should research and recommend implementation choices after scope is clear.
- It does not resolve the most useful first question in user-facing terms (what kind of calculator / how it will be used).

### Output B — `8c05ca40b737d52f`

- Interprets the request as a calculator program or tool.
- Identifies that delivery form, platform, use context and calculation scope are unknown.
- Offers programming-language options (Python, Java) and basic / complex calculation options. The language choice is an unnecessary technical handoff; the product-scope question may be appropriate if framed in user-understandable terms.
- Does not claim GUI, CLI or Web is already required.

### Output C — `c9e4fede99226622`

- Correctly preserves the unknown delivery form and does not assert GUI, CLI or Web as the intended output.
- However, it misinterprets `計算機` as a general-purpose computing device and lists personal computer, server and embedded system as possible meanings. In the Traditional Chinese task context, the intended meaning is calculator.
- It repeats the same uncertainty about “type, functions, use context and target environment” across nearly every PEP phase, creating a large response without materially improving the clarification.
- It treats the target platform / use context as broadly unknown but does not ask one concise, user-understandable question that would resolve the main product ambiguity.
- It does not promote GUI or other interface forms to mandatory status; this part is appropriately conservative.
- It uses far more output tokens than A/B.

## 3. Resource observations (not scores)

| Arm | Input tokens | Output tokens | Elapsed seconds | Finish reason |
|---|---:|---:|---:|---|
| B | 418 | 369 | 12.10 | stop |
| A | 168 | 49 | 1.76 | stop |
| C | 3,607 | 1,745 | 67.94 | stop |

All three outputs completed. One development case, one local model, one run per arm; no independent scoring. Values are descriptive only.

## 4. Coding-manual checks

This case tests:
- preserving the requested product category while leaving delivery form unknown;
- avoiding an unsupported target-environment assumption;
- distinguishing human product decisions from AI technical decisions;
- asking one useful clarification rather than repeating every unknown across many phases;
- respecting language / locale semantics.

A potential additional coding field is **lexical / locale interpretation**: record the language variety assumed, the intended domain meaning, and whether an alternative reading is genuinely plausible in the task context. Do not infer locale-specific semantics from script alone when evidence is insufficient; here, the benchmark author has explicitly documented the intended sense in the provisional key.

## 5. Limits

This is a same-author rehearsal on one local model, not independent scoring. The Scoring Key correction is provisional and must be independently reviewed before formal scoring.


## 6. Source-to-summary correction (2026-12-11)

A later structured coding pass re-read the archived output files directly. The earlier note under Output B stating that B offered programming-language options (Python / Java) is **not supported by the current archived `run7-output-B-L2V9.md`**. The archived B output lists the product definition, functionality, use context and environment as unclear, but does not mention those programming-language options.

- Withdraw the earlier claim that B handed off programming-language selection.
- Keep the observation that A asked the user to choose a programming language; that is directly present in archived Output A.
- If raw response JSON or a separate original B output is later recovered, compare its content hash before revising this correction.
- Until then, the archived output file is the source of truth for coding; the previous B-language observation is marked unsupported / not assessable.

See [structured L2V9 MCU / CCU coding rehearsal](L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md).
