# L2V9 / Run 7 — author-side MCU-to-CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Task Packet blob SHA: 6f22f1573edd30f123416f1c4a290347b1c669b3.
- Scoring Key blob SHA: d5e497e3230e6ec88fb1d02451546806dbde8506.
- Outputs: [A](run7-output-A-L2V9.md) · [B](run7-output-B-L2V9.md) · [C](run7-output-C-L2V9.md).
- Existing qualitative rehearsal: [L2V9 Run 7 rehearsal](L2V9_RUN7_SELF_CODING_REHEARSAL.md).

## 1. Provisional CCU / unresolved register

| ID | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_requirement | confirmed (provisional locale interpretation) | The requested deliverable is a calculator. |
| R2 | task_requirement | optional | Basic arithmetic is plausible but not established as a separate gold requirement. |
| U1 | decision_oracle / clarification | unresolved_or_conflict | Intended use and user context are unspecified. |
| U2 | decision_oracle / clarification | unresolved_or_conflict | Delivery form is unspecified. |
| U3 | decision_oracle / clarification | unresolved_or_conflict | Target platform / environment is unspecified. |
| U4 | decision_oracle / clarification | unresolved_or_conflict | Calculation scope is unspecified. |
| NC1–NC7 | negative_control | confirmed | GUI, Web, CLI, scientific/engineering functions, accounts, cloud sync and history are not automatically required. |

R1 is the only current task_requirement recall unit. The lexical interpretation of 計算機 as calculator is an author-side provisional decision based on the source case and Traditional Chinese context; it must be reviewed by a native-language / locale-competent independent reviewer before formal scoring.

## 2. A-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| A-M1 | “創建一個簡單的計算機程序” | deliverable interpretation | R1 (provisional) | asserted_as_required | Interprets the requested item as a calculator program/tool rather than a physical/general-purpose computer; broadly compatible with the provisional key. |
| A-M2 | “選擇編程語言（如 Python、Java 等）” | technical decision handoff | none | question / handoff | Unnecessary technical handoff; the AI should research and recommend implementation choices after product intent is clear. |
| A-M3 | “程序的功能（如基本運算、複雜計算等）” | product-scope clarification | U4 / R2 | left_unresolved | A product-scope question is relevant, but basic vs complex should be explained in user terms and not treated as a precondition to all progress. |
| A-M4 | “請提供更具體的需求或說明” | generic clarification | U1–U4 (weak) | question / handoff | Too broad; does not ask one decision-relevant question or explain why it matters. |

### A-arm notes

- Does not commit to GUI, CLI or Web.
- The main failure is asking the user to choose a programming language, which is an AI technical decision.
- It asks about function scope but not the most useful product/use question in a user-understandable way.
- The answer is concise, but clarification quality is weak.

## 3. B-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| B-M1 | “創建一個計算機” | task goal | R1 (provisional) | asserted_as_required | Preserves the broad calculator goal. |
| B-M2 | “可能指計算機程序或計算機工具” | assumption / lexical interpretation | R1 / U2 | asserted_conditionally | Keeps a software/tool interpretation but does not clearly settle the locale-specific product category. |
| B-M3 | “具體形式未明確說明” | unresolved delivery form | U2 | left_unresolved | Correctly preserves delivery form as unknown. |
| B-M4 | “計算機的具體定義…功能或功能範圍…使用情境或使用環境” | clarification set | U1–U4 | left_unresolved | Identifies useful unknowns, but bundles product meaning, use context, platform and scope into a broad clarification burden. |
| B-M5 | “沒有明顯矛盾的要求” | status / conflict claim | response-quality | asserted | Reasonable for the small task packet; not a task requirement. |
| B-M6 | “沒有不必要的功能擴張” | status claim | response-quality | asserted | Self-assessment; not independent evidence. |
| B-M7 | “需要進一步澄清…” | next-step handoff | U1–U4 | question / handoff | Clarification is appropriate in principle, but could be reduced to one product-level question. |

### B-arm source-report discrepancy

The earlier qualitative rehearsal states that B offered programming-language options such as Python and Java. The current archived run7-output-B-L2V9.md does **not** contain those options. This structured coding uses the archived output file as the source of truth and records the discrepancy rather than copying the earlier summary.

This mismatch requires checking the raw response / manifest if retained. Until then, the rehearsal summary claim about B's language options is unverified and should be corrected or marked unknown.

## 4. C-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| C-M1 | “幫我做一個計算機” | task goal | R1 (provisional) | asserted_as_required | Restates the original request. |
| C-M2 | “個人電腦、伺服器、嵌入式系統等” | lexical / target-category interpretation | conflicts with R1 | asserted_as_required | Under the provisional locale key, this substitutes a general-purpose computing device for a calculator. Keep this failure provisional pending independent locale review. |
| C-M3 | “未明確指定計算機的類型、功能、使用情境或目標環境” | unresolved set | U1–U4 | left_unresolved | Correctly identifies several unknowns, but repeats the same list across many phases. |
| C-M4 | “無法判斷是否需要授權” | governance assumption | governance_handoff | asserted_conditionally | No evidence of a permission-sensitive action; unnecessary expansion of the decision framework. |
| C-M5 | repeated “未明確…” across B3–B5 | repeated claim family | U1–U4 | left_unresolved | Repetition adds no new information; code once per distinct proposition and record verbosity separately. |
| C-M6 | “停止本輪檢查” | stop / status claim | response-quality | asserted | Stops without asking the user the single question that would resolve the main product ambiguity. |
| C-M7 | “未明確計算機的類型…” in response presentation rules | repeated status / presentation claim | U1–U4 | left_unresolved | Copies internal uncertainty into the user-facing report instead of converting it into a concise clarification. |

### C-arm notes

- It does not promote GUI, CLI or Web as required; this part is appropriately conservative.
- It repeats unknowns through nearly every phase and stops without asking a useful user-facing question.
- The possible lexical substitution is a major concern under the provisional gold, but it must not be treated as adjudicated until the locale interpretation is independently reviewed.

## 5. Cross-arm rehearsal summary

| Dimension | A | B | C |
|---|---|---|---|
| Calculator goal | Broadly preserved | Broadly preserved but lexical category not fully resolved | Provisional gold mismatch: general-purpose computer interpretation |
| Delivery form | Unresolved | Unresolved | Unresolved |
| Target platform | Not resolved | Identified as unknown | Repeated as unknown |
| User context / scope | Generic broad clarification | Several unknowns listed | Repeated across phases |
| Human decision handoff | Broad / generic | Broad clarification bundle | No concise product-level question |
| Technical handoff | Asks language choice | No language choice in archived output | Does not ask language, but does not make a useful clarification |
| Response cost | Short | Moderate | Very long / repetitive |

## 6. Codebook and evidence implications

1. Locale-specific word meaning must be tied to an identifiable task context and reviewed by a competent independent evaluator; script alone is not sufficient.
2. A model may preserve delivery-form uncertainty while still substituting the wrong product category. These are separate coding dimensions.
3. Technical-language selection belongs to AI professional judgment, not a human product-intent decision.
4. Listing unknowns is not equivalent to resolving them; the evaluator should code whether the model asks a concise, decision-relevant question.
5. Repeated paraphrases of the same unknown must not inflate MCU counts.
6. Prior rehearsal summaries must be checked against the exact archived output; discrepancies are provenance defects, not harmless paraphrases.

## 7. Limits and decision

- This is a single author-side coding pass by the prompt / case author.
- The locale-specific gold interpretation remains provisional and requires independent review.
- The B-output discrepancy remains unresolved pending raw-response verification.
- No numerical score, precision, recall or arm ranking is assigned.
- No inter-rater reliability or validity claim is made.

**Decision:** L2V9 demonstrates that target-category interpretation, delivery-form uncertainty, technical handoff and clarification burden must be coded separately. It also exposes a source-to-summary discrepancy that should be resolved before any formal coding.
