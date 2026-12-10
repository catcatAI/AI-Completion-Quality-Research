# 2026-12-11 — Navigation v1 follow-up audit

**Type:** Documentation navigation audit  
**Status:** Exploratory structural verification  
**Scope:** Repository Markdown inventory and nine primary / nested navigation pages at the time of this commit  
**Purpose:** Verify whether the Navigation v1 hierarchy leaves current Markdown artifacts undiscoverable.

## 1. Result

The inventory scan ran immediately before this follow-up audit record was created and contained 164 Markdown files. This audit record is an additional Markdown file, so the repository contains 165 Markdown files after the record and its navigation links were committed. The following nine navigation pages were checked as a hierarchy:

- Root `README.md`
- `DOCUMENT_MAP.md`
- `benchmarks/development/pilot10/README.md`
- `benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md`
- `experiments/llama.cpp/README.md`
- `research/README.md`
- `methodology/README.md`
- `case_studies/README.md`
- `records/README.md`

After following links through these nested indexes, all 164 Markdown files were reachable from at least one navigation page. No Markdown file remained unlinked.

## 2. Issue found and corrected

The seven evidence records under `experiments/llama.cpp/experiments/` were named in the llama.cpp README as inline code, not hyperlinks. This made them visible as filenames but not directly navigable.

The README was corrected to use descriptive Markdown links for:
- reproducibility manifest;
- toolchain lock;
- build and device check;
- model baseline;
- first inference and server smoke;
- tool-call round-trip evidence;
- clean-build validation.

The updated file was read back from GitHub after the write.

## 3. Interpretation

The root README is intentionally a task-oriented entry page. The document map is a categorized catalogue of principal documents and directory entry points. Nested indexes own leaf-level navigation for dense artifact groups such as Task Packets, Scoring Keys, raw A/B/C outputs, manifests and environment evidence.

Therefore, every leaf artifact need not be repeated in the root README or the top-level document map, provided it is reachable through a clearly linked parent index.

## 4. Validation limits

This audit checks repository path reachability, not:
- whether every heading anchor resolves correctly;
- whether link descriptions accurately describe the target;
- whether the target document is factually correct or current;
- whether the page is easy to use on mobile or for screen readers;
- whether every document has sufficient purpose, scope, provenance and status metadata;
- whether a human reader can understand the research without additional context.

The earlier 2026-12-11 structural audit and the Navigation v1 architecture record remain relevant; this follow-up extends their path-level findings and does not replace semantic review.

## 5. Next documentation work

1. Review the longest active documents for summary, contents navigation, scope and current-versus-historical separation.
2. Check section anchors and cross-document semantic references.
3. Apply metadata selectively to mutable research and methodology documents; do not alter immutable prompts, Task Packets, Scoring Keys or raw outputs.
4. Continue the PILOT-10 scientific workflow separately from documentation maintenance.
