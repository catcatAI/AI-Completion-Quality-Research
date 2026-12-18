# TSR Grid Parser Pilot

This is a deliberately small executable prototype for the E2-01d research step.

## Scope

The prototype tests whether a strict, restricted fixed-cell text grid can be validated, parsed into axis-aligned rectangles, and rendered back into a grid.

It is **not** a general TSR parser, a UI framework, or evidence that an AI model can independently interpret arbitrary UI drawings.

## TSR-F0 input contract

- First line: `TSR-F0 width=W height=H`.
- Exactly H following rows.
- Every row contains exactly W ASCII characters.
- `.` is an explicit empty cell; ordinary spaces are not accepted.
- Frame borders use `+`, `-`, and `|`.
- Labels are limited to uppercase A–Z, digits, underscore, and colon.
- Rectangles must be closed, axis-aligned, at least 3×3 cells, and inside the canvas.
- Nested, intersecting, or overlapping frames are rejected.
- The parser does not infer UI component type, interaction, parent-child semantics, or responsive behavior.

The explicit dot cell is used to avoid relying on whitespace preservation. This format is intentionally less convenient to read than free-layout TSR.

## Run tests

Requires Python 3.10 or newer.

```bash
python -m unittest -v
```

## Current test coverage

The test suite has 12 tests:

- one rectangle parse;
- two separate rectangles;
- geometry → grid → geometry round-trip;
- wrong row width rejection;
- wrong row count rejection;
- Unicode rejection;
- open-frame rejection;
- nested-frame rejection;
- out-of-bounds render rejection;
- label overflow rejection.

## Known limitations

- ASCII-only; no Unicode display-width handling.
- No whitespace text cells; underscore is used as a label-space marker on rendering.
- Only simple, closed, axis-aligned, non-overlapping rectangles.
- Label extraction is intentionally rudimentary and should not be used for arbitrary text blocks.
- Does not detect every possible malformed layout or preserve style, z-order, occlusion, semantics, or behavior.
- The renderer normalizes label placement; it does not promise byte-for-byte preservation of arbitrary source drawings.

## Evidence status

The tests were executed locally in the current working environment and passed (10/10). This is a prototype implementation test, not an independent model evaluation, external review, or cross-renderer compatibility test.
