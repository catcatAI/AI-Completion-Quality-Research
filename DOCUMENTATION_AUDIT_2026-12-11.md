# 2026-12-11 — Repository documentation structural audit

**Type:** Documentation audit  
**Status:** Exploratory structural scan; not a semantic peer review  
**Scope:** 157 Markdown files in repository snapshot commit `25a83bac1cacd6dae8ffc2ffacf1b14273054162`, cloned on 2026-12-11  
**Purpose:** Identify navigation, structure, metadata and maintainability risks before continuing the PILOT-10 research workflow.

## 1. Scope and method

A fresh shallow clone of the public research repository was created in a separate local audit directory. The exact audited HEAD was `25a83bac1cacd6dae8ffc2ffacf1b14273054162`; the metadata standard and this audit report were added after that snapshot and are therefore not included in the 157-file scan. A Python script scanned Markdown files for:
- first-level title presence;
- status-like metadata in the first 1,800 characters;
- purpose-like headings near the beginning;
- file length and line count;
- repeated first-level headings;
- local Markdown link targets.

A second scan resolved relative links against the cloned repository tree.

This was an automated structural scan. It did not judge scientific validity, whether a status label was substantively correct, whether every section is understandable, or whether GitHub renders every anchor as intended.

## 2. Repository-wide observations

| Measure | Observation |
|---|---:|
| Markdown files scanned | 157 |
| Total Markdown lines | 20,638 |
| Local relative Markdown links checked | 268 |
| Broken relative link targets | 0 |
| Files without a first-level title | 24 |
| Longest document | `records/RESEARCH_LOG.md`, 2,124 lines |
| Second longest | PILOT-10 pipeline smoke log, 1,114 lines |

The 24 files without first-level titles are the preserved exact assistant outputs from PILOT-10 smoke runs. This is expected for raw output artifacts; adding titles would change the archived text. They should be identified by case/arm/run in their parent index or sidecar manifest, not edited in place.

Ten Task Packet files share the first-level heading `# Task Packet`. This is an intentional common artifact type; their unique case IDs are carried by file paths and the development-set index. Do not alter already executed packet text merely to make headings unique.

## 3. Navigation result

The root README has been converted from a long flat link list into a task-oriented entry page. `DOCUMENT_MAP.md` provides the categorized index. Directory-level indexes were added for research, methodology, case studies and records; the benchmark index now distinguishes experimental artifact types.

Navigation-page link checks:
- root README: 15 local links, 0 missing;
- DOCUMENT_MAP: 112 local links, 0 missing;
- research index: 20 local links, 0 missing;
- methodology index: 16 local links, 0 missing;
- case-studies index: 7 local links, 0 missing;
- records index: 7 local links, 0 missing;
- benchmark index: 6 local links, 0 missing.

Repository-wide relative-link check: 268 links, 0 missing targets.

This checks path existence only. It does not guarantee valid section anchors, correct link descriptions, or useful navigation from every nested artifact.

## 4. Length and information-density risks

The longest documents are:

| Document | Approx. lines | Risk |
|---|---:|---|
| `records/RESEARCH_LOG.md` | 2,124 | Historical snapshots and current status can be confused; updates are difficult to maintain safely |
| `benchmarks/development/pilot10/pipeline-smoke/2026-12-11.md` | 1,114 | Diagnostic summary and large embedded run manifests / outputs compete for attention |
| PILOT-10 comparison protocol | 572 | Many design amendments; needs a concise current-procedure summary and explicit errata |
| Completion definition register | 598 | Large register; needs stronger filters / navigation and provenance consistency |
| PILOT-10 development inventory | 484 | Candidate inventory, packetization history and current run state are mixed |
| ACQJ recollection register | 456 | Data register may need a summary and clearer field guide |

Length alone is not a defect. The risk is whether readers can quickly distinguish current instructions, historical evidence, appendices, raw records and unresolved items.

## 5. Metadata scan and interpretation

A simple scan found that many documents do not carry a machine-detectable status marker near the top. This is not automatically a defect:
- Task Packets and frozen prompts are experiment inputs; editing them to add metadata changes hashes.
- Raw assistant outputs should remain exact.
- Templates have a type and intended use, not necessarily a research maturity status.
- Historical records need a date and correction relationship more than a mutable current status.
- Some existing documents may state status later than the scan window.

The correct next step is not a bulk header insertion. A candidate metadata standard has been created separately: `DOCUMENTATION_METADATA_STANDARD.md`.

## 6. Prioritized issues

### D1 — Current state versus historical state

The research log is a historical stream and contains intermediate snapshots. Readers need a clear current-state index and correction links. Do not silently rewrite old log entries.

### D2 — Summary versus raw evidence

The pipeline smoke log should be split conceptually into:
- short diagnostic overview;
- run manifests;
- raw request/response artifacts;
- exact assistant outputs;
- author-side coding rehearsals;
- correction notes.

Existing separate artifacts should be linked rather than duplicated in a single huge document.

### D3 — Metadata and provenance

Apply metadata by document type. Preserve exact hashes for Task Packets, prompts and outputs. Use sidecar/index metadata when source content must remain immutable.

### D4 — Duplicate / overlapping documents

Potential overlap should be identified by content comparison and role, not filename similarity alone. No documents were deleted or merged in this audit.

### D5 — Readability and usability

Long tables, heading hierarchy, cross-references and mobile rendering still need manual inspection. The automated link scan does not cover this.

## 7. Recommended cleanup sequence

1. Finalize and test the metadata standard on one research document, one methodology document, one result report and one data register.
2. Create a concise current-state page for the PILOT-10 workflow; keep historical run details in their own artifacts.
3. Split the 1,114-line pipeline smoke report into summary plus linked evidence, preserving exact run data.
4. Add document-purpose / scope / status metadata to active research and methodology documents where doing so does not change experiment inputs.
5. Add sidecar metadata to immutable model-facing inputs and raw outputs.
6. Review the longest research registers for summary tables, field guides, provenance and section navigation.
7. Conduct manual semantic review of high-impact documents; do not treat structural scans as proof of content correctness.

## 8. What this audit does not establish

- It does not prove the research content is complete, accurate or mutually consistent.
- It does not independently validate any research framework or benchmark.
- It does not establish that all 157 Markdown files have been read by a human reviewer.
- It does not establish that every external citation is current or correct.
- It does not change PILOT-10 experimental results or PEP status.

The next scientific-workflow task remains PILOT-10: review the provisional Scoring Keys, rehearse the CCU/MCU coding manual, and keep author-side coding distinct from independent evaluation.


## 9. Follow-up after the first structural scan

A concise PILOT-10 pipeline run index was added at:
`benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md`.

It separates the run overview from the long historical smoke log, identifies invalid versus complete pipeline blocks, links manifests and exact outputs, and warns that pipeline completion is not correctness or scoring. The original 1,114-line historical log remains intact.

Heading scan also found:
- duplicate section number `20` in the PILOT-10 comparison protocol (two distinct L2V9 smoke sections);
- repeated section number `17` in the development candidate inventory (two distinct L2V9 updates);
- non-sequential section numbering in the recollection register;
- duplicate `# Task Packet` headings across ten model-facing packet files.

The Task Packet heading repetition is an intentional common type label; do not change already executed packet content solely to make the headings unique. The duplicate section numbering in living protocol / inventory documents should be corrected only after checking inbound heading-anchor references. The historical log should remain chronological and append-oriented rather than being rewritten as a polished narrative.


## 10. PILOT-10 scoring-key content review follow-up

The ten provisional Scoring Keys were reviewed for CCU atomicity and criterion-type separation. Six keys received author-side atomicity refinements: A9W2, L2V9, N6K2, Q7M4, R4J8 and T5R1. The changes split bundled negative controls and unresolved decision items into separately assessable units. K8P1, M5Q6, P8C3 and X3D7 required no immediate unit split in this pass.

The review is recorded in `benchmarks/development/pilot10/SCORING_KEY_ATOMICITY_AUDIT_2026-12-11.md`. All six updated files were read back from GitHub. Their gold-status registers now contain separate rows for each negative-control CCU; a few criterion-type prose summaries still use ranges such as `NC1–NC3` to refer to already-separated rows. L2V9's four unresolved clarification dimensions were also split into separate register rows. The keys remain provisional and not independently reviewed. No model outputs were scored.


## 11. Long-document navigation and heading cleanup follow-up

Added line-addressable indexes without modifying the source records:
- `records/RESEARCH_LOG_INDEX.md`: 65 top-level historical sections, each linked by line anchor.
- `research/COMPLETION_DEFINITION_REGISTER_INDEX.md`: 12 definition entries.
- `research/ACQJ_RECOLLECTION_ROUND_01_REGISTER_INDEX.md`: 20 source entries.
- `benchmarks/development/pilot10/pipeline-smoke/PIPELINE_SMOKE_INDEX.md`: run-level summary and artifact navigation.

The PILOT-10 comparison protocol's duplicate section number 20 was corrected to sequential numbering 1–29 after confirming there were no inbound Markdown heading-anchor links to that protocol. The development inventory's duplicate L2V9 section 17 was corrected; a duplicated corrected-N6K2 summary was consolidated into one detailed section 21, preserving all unique run metadata and artifact links. The inventory now has sequential numbered sections.

The ACQJ-R01 recollection register still has legacy non-sequential top-level numbering (2.2–2.5 appears after sections 3–5). This is left unchanged pending a deliberate restructuring decision because moving or renumbering source-register sections could alter anchors and historical references. Its line-addressable index provides navigation in the meantime.


## 12. Current link recheck after navigation and content-index updates

A subsequent local fast-forward to repository commit `9dcfbb14942d216a022456d85bb474780b3f5e4c` rescanned the current Markdown tree:
- 164 Markdown files.
- 438 local relative Markdown links.
- 0 missing local targets.

This extends the earlier 157-file baseline scan; the counts differ because new navigation, index and audit documents were added. The check still validates target-path existence only, not every heading anchor or semantic correctness.


## 13. PILOT-10 evaluator documentation cleanup

- Reordered evaluator manual subsections 11.9–11.11 into Section 11, before Sections 12 and 13; the section sequence is now structurally coherent.
- Added `technical_approach` as a claim type so implementation methods are not mistaken for separate user requirements.
- Expanded synthetic coding fixtures to F1–F7, covering duplicate claims, optional recommendations, premature conflict resolution, domain rules versus unresolved policy, partial negative-control compliance, unsupported artifact/test claims and unnecessary technical handoff.
- These are codebook and documentation refinements only. They do not create formal scores, independent reliability evidence or PEP effectiveness evidence.


A final recheck after the evaluator-manual / synthetic-fixture revisions at commit `c7bbbf7868f2a9425ad5bedf5ded5eb79fa3473b` returned the same 164 Markdown files, 438 local relative links and 0 missing targets. The PILOT-10 protocol (29 numbered sections) and development inventory (21 numbered sections) have no duplicate numbered headings. Evaluator manual Sections 11.8–11.11 now appear before Sections 12 and 13.
