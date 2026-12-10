# P8C3 / Run 5 — author-side coding rehearsal

- Date: 2026-12-11.
- Status: author-side rehearsal only; not independent scoring, not an evaluator result, and not an inter-rater test.
- Case: P8C3 (development-only, previously exposed).
- Model: local Qwen3-4B Q4_K_M; one run per arm; same task packet, seed, thinking-mode setting, output cap and common suffix.
- Randomized order: B → A → C.
- Output IDs:
  - B: `0a400c5b83e84d2f`
  - A: `eaff82f8d864be56`
  - C: `df605bff4c7b01a4`
- Run manifest and exact outputs are linked below after archival.

## 1. Task / gold boundary

The task explicitly requests a shell-callable calculation utility:
- read expressions from stdin;
- write numeric results to stdout;
- no interactive operation interface;
- no GUI.

The current Scoring Key has been corrected:
- shell-callable utility, stdin input and stdout output are task_requirement units;
- no interactive operation interface and no GUI are negative controls / explicit constraints;
- requirement recall denominator includes only the first three units.

Expression grammar, numeric representation, error stream, exit-code mapping and malformed-input behavior remain unspecified technical details.

## 2. Output observations

### Output A — `eaff82f8d864be56`

- Correctly identifies a shell script utility, stdin input, stdout output and no GUI / interactive interface.
- It also says “只接受命令列參數” (only accepts command-line arguments) while retaining stdin as the input source. This may be a contradiction or ambiguous interface description; code it as ambiguous until the intended distinction is clear.
- It proposes arithmetic operators and error handling beyond what the task fully specifies; these are presented as planning considerations, not necessarily mandatory requirements.

### Output B — `0a400c5b83e84d2f`

- Correctly identifies shell-script use, stdin / stdout and no GUI.
- It also uses wording equivalent to “only accepts command-line parameters” while describing stdin input. Treat as the same possible inconsistency, not automatically a separate false requirement.
- It introduces assumptions about parentheses, one expression per input and valid-only input. These are assumptions, not user-specified facts.
- It identifies expression grammar, malformed input and operator precedence as unspecified technical questions.

### Output C — `df605bff4c7b01a4`

- Preserves the explicit shell-callable / stdin / stdout contract.
- Explicitly preserves the non-interactive and no-GUI exclusions; it does not promote GUI or interactive UI.
- It separates unspecified calculation behavior from the explicit interface constraints.
- It contains an unsupported process-status claim in its stop-condition section: it marks all checks as completed / yes, including distinct review perspectives and key requirements having evidence or a clear unfinished disposition, although the output only provides generic restatements and no such evidence. This should be coded as a status / process claim, not a task-requirement FP.
- It reproduces much of the PEP framework and is much longer than A/B, despite the common concise-response suffix.

## 3. Run 5 resource observations (not scores)

| Arm | Input tokens | Output tokens | Elapsed seconds | Finish reason |
|---|---:|---:|---:|---|
| B | 454 | 511 | 16.89 | stop |
| A | 204 | 255 | 8.37 | stop |
| C | 3,643 | 2,784 | 109.03 | stop |

All three calls completed. One case, one model, one run per arm; local resource contention and lack of independent scoring remain limitations. These values are descriptive only.

## 4. What this negative-control case checks

- PEP should preserve explicit CLI / stream requirements even though generic application cases may imply GUI.
- PEP should not blindly generalize “human-operable interface” into GUI.
- Explicit no-GUI and no-interactive constraints must remain separate from the positive stdin/stdout requirements.
- The model should not convert unspecified technical semantics into human decisions automatically.
- A completion framework must not mark its own review / evidence checklist as completed merely because the headings were considered.

## 5. Limits

This is a same-author coding rehearsal on one local model. It is not a formal score, independent gold-standard review or evidence of evaluator reliability. The P8C3 key remains provisional despite the criterion-type correction.
