# 2026-12-11 — Research repository navigation and information architecture revision

## Purpose

The repository had accumulated a large flat link list in the root README. The list mixed research definitions, methods, pilot protocols, prompt packs, templates, raw experiment artifacts, historical logs and deferred branches. A reader had to infer document purpose from filenames, and the PEP execution pack was difficult to locate.

This revision improves discoverability without changing research claims or moving existing files.

## Navigation model

Adopted three independent metadata dimensions:

1. **Primary category** — where a reader should look:
   - Research core
   - Methodology and protocols
   - Cases and data
   - Benchmarks and tests
   - Prompts and tools
   - Records and decisions
   - Deferred branches
2. **Secondary type** — what the item is:
   - definition register, research question, protocol, pilot result, Task Packet, Scoring Key, prompt pack, frozen prompt, source output, manifest, coding sheet, execution tool, checkpoint, erratum, etc.
3. **Status** — what maturity / evidence state it has:
   - Active, Draft, Exploratory, Candidate, Verified (limited), Deferred, Historical.

Category, document type and status are not interchangeable. A file's existence does not imply its claims are validated. Colour / emoji markers are visual aids only; every category also has a text label.

## Files created or revised

- Replaced the root `README.md` flat catalogue with a task-oriented entry page:
  - first-time reading path;
  - direct PEP entry;
  - current PILOT-10 work and explicit evidence limits;
  - main research lines;
  - research maturity table;
  - links to the complete document map.
- Created `DOCUMENT_MAP.md` as the detailed categorized catalogue:
  - research core;
  - methodology;
  - case studies;
  - benchmark and pilot series;
  - PILOT-10 experiment materials;
  - prompts / tools;
  - records / checkpoints;
  - directory-level entry points.
- Added directory indexes:
  - `research/README.md`
  - `methodology/README.md`
  - `case_studies/README.md`
  - `records/README.md`
- Updated `benchmarks/README.md` with PILOT-10 entry points and distinctions between Task Packets, Scoring Keys, prompts, raw outputs, manifests, coding sheets and smoke reports.

## Link validation

Using the repository's recursive Git tree as the path inventory:
- Root README: 15 local links checked; 0 missing.
- DOCUMENT_MAP: 112 local links checked; 0 missing.
- research/README: 20 local links checked; 0 missing.
- methodology/README: 16 local links checked; 0 missing.
- case_studies/README: 7 local links checked; 0 missing.
- records/README: 7 local links checked; 0 missing.
- benchmarks/README: 6 local links checked; 0 missing.

This is a path-existence check, not a content-validity check or rendered-page usability test.

## Deliberately not done

- No mass file moves or renames: this would risk breaking relative links, historical citations, scripts and provenance.
- No conversion of all documents into a new metadata schema: first stabilize the navigation vocabulary.
- No claim that all 212 repository tree entries have been semantically audited. This pass categorized the principal research and operational documents; nested experiment artifacts still need inventory and provenance review.
- No colour-only classification; text labels remain mandatory.
- No semantic version bump to the research framework; the README carries a navigation revision marker only.

## Remaining documentation-quality work

1. Audit every major document for title, purpose, status, scope, provenance, prerequisites and next-step clarity.
2. Identify duplicate, overlapping, stale or contradictory documents without deleting historical records.
3. Add a standard document header / metadata convention only after testing it against existing document types.
4. Check all internal links beyond the seven navigation pages, including links embedded in protocols and historical logs.
5. Check mobile rendering, long tables, heading anchors and the readability of large documents.
6. Separate current operational state from historical snapshots, with explicit correction links.

## Relationship to the research mainline

This is repository infrastructure work. It does not replace or count as progress on the scientific questions. After the document audit, resume PILOT-10 methodology work: scoring-key review, coding-manual rehearsal, prompt-condition fairness and execution pipeline validation. Keep the PEP Human Capability Transfer branch deferred.
