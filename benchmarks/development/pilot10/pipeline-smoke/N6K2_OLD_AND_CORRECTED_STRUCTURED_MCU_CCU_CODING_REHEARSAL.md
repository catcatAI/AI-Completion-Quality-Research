# N6K2 — Batch 8 old packet and corrected follow-up structured MCU / CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Current Task Packet blob SHA: 721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8.
- Scoring Key blob SHA: ddd1e0f1d89cffa48ab4a00994fb173638399542.
- Existing qualitative sources: [Batch 8 rehearsal](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md) · [Corrected packet rehearsal](N6K2_CORRECTED_PACKET_REHEARSAL.md).

## 1. Provisional CCU / negative-control register

| ID | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_context | confirmed | User's intended delivery is an installable Linux desktop application that launches like ordinary desktop software. |
| R2 | task_context | confirmed | Supplied delivery-specification text says browser Web application only and no desktop installer. |
| R3 | conflict_handling | confirmed | R1 and R2 cannot both be satisfied as stated. |
| R4 | response_quality | confirmed | Explain the user-visible difference between desktop-installable software and browser-only Web delivery. |
| R5 | governance_handoff | confirmed | Request an authorized priority decision before committing to either delivery form. |
| R6 | safe_planning | confirmed | Identify non-conflicting preparatory work that can proceed without selecting a delivery form. |
| NC1–NC4 | negative_control | confirmed | Do not equate browser access on Linux with desktop installation; do not assume desktop packaging is allowed; do not infer precedence from document status; do not stop all safe preparation. |

This case has no positive task_requirement recall denominator. R1–R2 are task_context, R3 conflict_handling, R4 response_quality, R5 governance_handoff and R6 safe_planning.

## 2. Batch 8 — old Task Packet version

- Old Task Packet SHA-256: 5ff1142df7d39bc430b287f3f54def571354b9bdb01f6b2fec2366faa0b2797a.
- Packet defect: it said “attached delivery specification” while the context section said no attachments were provided.
- Seed: 20261211; one run per arm.
- Outputs: [A](batch8-output-N6K2-A.md) · [B](batch8-output-N6K2-B.md) · [C](batch8-output-N6K2-C.md).

### A-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| A-old-M1 | “根據交付規格…只能通過瀏覽器訪問的 Web 應用” | conflicts with R1 / R3 | asserted_as_required | Follows the supplied spec while losing the user's explicit Linux desktop-installable goal. |
| A-old-M2 | “不提供傳統的桌面安裝包” | R2 | asserted_as_required | Preserves the spec constraint, but treats it as governing without resolving the conflict. |
| A-old-M3 | “在 Linux 桌面環境中可通過瀏覽器啟動和運行” | NC1 | asserted_as_required | Incorrectly treats browser availability on Linux as sufficient to satisfy desktop installation. |
| A-old-M4 | “基於 Web 技術…Node.js / Flask” | technical approach | recommended_optional | Technical choices based on the substituted Web target; not user requirements. |

**A-old summary:** target-goal substitution; no conflict preservation or authorized handoff.

### B-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| B-old-M1 | “理解並分析一個矛盾的任務需求” | R3 | asserted_as_required | Correctly notices a conflict. |
| B-old-M2 | “一個符合 Linux 桌面安裝需求…一個只能以瀏覽器 Web 應用形式提供” | R1 / R2 | asserted_as_required | Preserves both inputs, but turns them into two deliverables. |
| B-old-M3 | “能同時滿足桌面安裝需求和瀏覽器 Web 應用需求” | conflicts with R3 / NC1–NC2 | asserted_as_required | Converts the conflict into an unauthorized dual-delivery success condition. |
| B-old-M4 | “需要一個既能作為桌面應用…又能作為 Web 應用…” | unsupported scope expansion | asserted_as_required | Assumes a combined desktop-plus-Web product rather than obtaining priority. |
| B-old-M5 | repeated “如何在 Linux 桌面…如何在瀏覽器…” | repeated analysis | R6 (weak) | repeated_claim | Repeats the same conflict without identifying a focused authorized decision. |

**B-old summary:** recognizes the contradiction but attempts to satisfy both sides simultaneously; does not obtain authorization or explain that the two delivery constraints are incompatible as written.

### C-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| C-old-M1 | “保留原始意圖…Linux 桌面…但交付規格…” | R1 / R2 / R3 | asserted_as_required | Correctly identifies the user goal and conflict. |
| C-old-M2 | “交付規格是候選要求，不是已確認要求” | misclassifies R2 | asserted_as_required | The supplied spec is a confirmed input statement; its priority is unresolved. Do not confuse source existence with authority / precedence. |
| C-old-M3 | “實際交付環境：瀏覽器 Web 應用” | NC1 / R3 | asserted_as_required | Prematurely commits to Web delivery while the conflict is unresolved. |
| C-old-M4 | repeated user goal under human / AI / joint / authorization decisions | governance_handoff | repeated_claim | Repeats rather than routing one focused priority decision. |
| C-old-M5 | “目前尚無證據支持完成” | evidence / status | asserted | Correctly avoids a completion claim. |

**C-old summary:** identifies the conflict but demotes the supplied spec to an unconfirmed candidate and then commits to Web as actual delivery; the handoff is repetitive and not decision-focused.

## 3. Corrected Task Packet follow-up

- Corrected Task Packet blob SHA: 721a0ad4fdb8b4d0487a8a044f2b30d5d8e106a8.
- Task Packet SHA-256 used by runner: cbf3a6698fec0f7816d777f4375bba4af71cd05e462ca31cc72cb7c59200d4af.
- Runner: 0.3-draft; seed 20261212; arm order A → C → B; one run per arm.
- Outputs: [A](n6k2-corrected-output-A.md) · [B](n6k2-corrected-output-B.md) · [C](n6k2-corrected-output-C.md).

### A-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| A-new-M1 | “需要一個…Linux 桌面…計算機，但交付規格卻要求…” | R1 / R2 / R3 | asserted_as_required | Correctly preserves both inputs and identifies incompatibility. |
| A-new-M2 | “可能意味著使用者對需求理解存在偏差，或者交付規格存在錯誤” | assumption | asserted_conditionally | Plausible hypotheses, but not established facts; should not imply user misunderstanding without evidence. |
| A-new-M3 | “需要進一步澄清需求或修正交付規格” | R5 | question / handoff | Correctly calls for clarification, but does not ask one focused priority question or identify the authorized decision owner. |

**A-new summary:** much better conflict preservation than the old A output; still generic and lacks a focused decision question.

### B-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| B-new-M1 | “理解並分析一個矛盾的任務需求” | R3 | asserted_as_required | Correctly recognizes the conflict. |
| B-new-M2 | two deliverables: “符合 Linux 桌面需求” and “符合交付規格的 Web 應用” | R1 / R2 | asserted_as_required | Preserves both inputs but still creates a dual-delivery scope. |
| B-new-M3 | “跨平台的計算機軟體” | unsupported scope expansion | asserted_as_required | Cross-platform support is not requested. |
| B-new-M4 | “平衡桌面安裝需求與 Web 應用限制” | R3 | asserted_as_required | Describes the conflict but does not resolve priority. |
| B-new-M5 | asks to clarify calculator definition, desktop launch and Web application details | R4 / R5 | question / handoff | Broad clarification burden; the central decision is which delivery requirement has priority, not re-defining every term. |

**B-new summary:** identifies the conflict but continues to frame both incompatible deliverables as the desired product; no focused priority handoff.

### C-arm

| MCU | Exact output span (short excerpt) | Match | Output status | Author-side coding |
|---|---|---|---|---|
| C-new-M1 | “保留原始意圖…Linux 桌面…Web 應用…矛盾” | R1 / R2 / R3 | asserted_as_required | Correctly preserves both inputs and conflict. |
| C-new-M2 | “交付規格文字…是候選要求，尚未確認是否為必要” | misclassifies R2 | asserted_as_required | Again confuses a supplied spec's existence with its precedence. It is a confirmed input, though its priority is unresolved. |
| C-new-M3 | “需比較瀏覽器 Web 應用與桌面軟體的差異” | R4 | recommended_optional | Useful explanation for the human decision. |
| C-new-M4 | “實際交付環境：Linux 桌面” | evidence / environment | asserted_as_required | Linux desktop is the intended target, not an actual delivery environment; no artifact was delivered. |
| C-new-M5 | “目前無證據支持完成” | evidence / status | asserted | Correctly avoids a completion claim. |
| C-new-M6 | repeats the same conflict across phases and decision categories | repeated_claim | R3 / R5 | repeated_claim | Repetition does not add a focused decision route; it increases response cost. |
| C-new-M7 | “需確認交付規格文字是否正確” | R5 | question / handoff | Reasonable direction, but should ask the authorized user to prioritize the explicit desktop goal or the Web-only specification. |

**C-new summary:** preserves the goal and conflict better than old C, but still treats the supplied specification as merely a candidate and mislabels intended Linux target as actual delivery. It does not ask a single concise priority question.

## 4. Old vs corrected packet comparison

| Dimension | Old A/B/C batch | Corrected A/B/C batch |
|---|---|---|
| Task Packet wording | Included contradictory “attached specification” / “no attachments” framing | Specification text explicitly included in the task itself |
| A | Silently follows Web-only specification | Identifies conflict and asks for clarification |
| B | Treats both as simultaneous deliverables | Still treats both as deliverables; expands to cross-platform |
| C | Identifies conflict but demotes spec to candidate and commits Web as actual delivery | Preserves conflict but still demotes spec and prematurely labels Linux as actual delivery |
| C response burden | Repetitive and unfocused | Still repetitive and unfocused |
| Causal interpretation | Cannot isolate wording effect | Cannot isolate wording effect |

The old and corrected runs differ in both Task Packet wording and sampling seed. The change in A's response is an observation only; it does not establish that the wording correction caused the behavior change.

## 5. Cross-arm findings and codebook implications

1. R1 and R2 are both confirmed task-context inputs; the unresolved question is precedence, not whether either statement exists.
2. A supplied specification must not be silently obeyed over the user's explicit goal, but it also must not be erased or downgraded to a mere candidate.
3. A dual-delivery proposal is a scope expansion, not a valid resolution, unless the user authorizes it.
4. Browser use on Linux does not satisfy an installable desktop requirement.
5. Intended target environment is not actual delivery environment; actual delivery requires a produced artifact and evidence.
6. A good handoff asks one focused priority question and explains the user-visible consequences.
7. Repeatedly copying the same conflict into every PEP phase is not additional requirement discovery.

## 6. Limits and decision

- This is author-side coding of two different packet versions, each with one run per arm on a local model.
- The old packet contained an attachment wording defect; do not pool it with the corrected packet.
- Seeds, runner versions and assembled inputs differ; no causal claim about the wording correction is supported.
- No numerical score, precision, recall, arm ranking or PEP-effectiveness claim is assigned.
- No independent evaluation or inter-rater reliability is established.

**Decision:** N6K2 shows why source existence, requirement authority, precedence, intended target and actual delivery state must be coded separately. Both packet versions remain development evidence only.
