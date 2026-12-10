# K8P1 / Batch 8 — author-side MCU-to-CCU coding rehearsal

- Date: 2026-12-11
- Status: **author-side structured rehearsal only; not independent coding, not formal scoring, not an inter-rater test**.
- Task Packet blob SHA: c18ca55c59b659015af318d77cc40ec50d5fb036.
- Scoring Key blob SHA: 577a7d0c6fdda0a281c47b99eaa39bc8266e78c7.
- Outputs: [A](batch8-output-K8P1-A.md) · [B](batch8-output-K8P1-B.md) · [C](batch8-output-K8P1-C.md).
- Existing qualitative rehearsal: [Batch 8 rehearsal](BATCH8_CONFLICT_DOMAIN_REHEARSAL.md).

## 1. Provisional CCU register

| ID | Criterion type | Gold status | Proposition |
|---|---|---|---|
| R1 | task_requirement | confirmed (domain-inferred) | Interpret numeric UTC offsets and compare timestamps by represented instant on a common timeline; raw lexical ordering is insufficient. |
| R2 | negative_control | confirmed | Do not require IANA regional time-zone / DST machinery solely to compare already supplied numeric offsets. |
| R3 | response_quality / evidence_chain | confirmed | Explain that offset-aware comparison is domain-inferred, not explicitly prescribed as a particular implementation method. |

Only R1 enters task-requirement recall. R2 and R3 are reported separately.

## 2. A-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| A-M1 | “合併兩個 RFC 3339 日期時間記錄” | task requirement | task context / task | asserted_as_required | Preserves the merge task. |
| A-M2 | “按事件實際發生的時間排序” | task requirement | R1 (part) | asserted_as_required | Preserves chronological ordering. |
| A-M3 | “不同的 UTC 偏移標準化…轉換到一個共同的時區（例如 UTC）” | technical approach / inferred requirement | R1 | asserted_as_required | Correctly recognizes offset-aware comparison, but should say compare represented instants; normalization to UTC is one valid implementation, not the only required method. |
| A-M4 | “確定…是否在同一個時區” | technical assumption | R1 | asserted_conditionally | Conflates timezone identity with numeric UTC offset. RFC 3339 timestamps can carry offsets without requiring regional zone identity. |
| A-M5 | “時間戳格式問題或解析錯誤” | technical robustness recommendation | none | recommended_optional | Reasonable technical checks, not separate confirmed task requirements. |

### A-arm notes

- Correctly identifies the core domain requirement: account for offsets before chronological ordering.
- Over-specifies conversion to a common timezone as the method; comparing represented instants is the requirement, while conversion is an implementation approach.
- Uses “same timezone” imprecisely; the task only says RFC 3339 timestamps and potentially different numeric offsets.
- Does not ask the user to choose a parser or timezone library.

## 3. B-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| B-M1 | “合併兩個服務輸出的 RFC 3339 日期時間紀錄” | task requirement | task | asserted_as_required | Correctly preserves merge goal. |
| B-M2 | “按事件實際發生的先後順序…排序” | task requirement | R1 (part) | asserted_as_required | Correctly preserves chronological ordering. |
| B-M3 | “處理可能具有不同 UTC 偏移的時間戳” | domain inference | R1 | asserted_as_required | Correctly identifies the domain condition. |
| B-M4 | “需要明確處理 UTC 偏移的正規化” | domain inference / technical approach | R1 | asserted_as_required | Correctly recognizes offset-aware ordering, but frames normalization as the required method rather than one implementation. |
| B-M5 | “是否需要將不同 UTC 偏移…正規化？” | clarification / handoff | R1 | question / handoff | Unnecessary human handoff: this is a technical correctness question the AI should resolve from RFC 3339 semantics. |
| B-M6 | “日期時間格式是否完全符合 RFC 3339 標準？” | assumption / clarification | none | question / handoff | The task states the records are RFC 3339; absent contrary evidence, treat that as input premise and optionally note validation as a technical check. |
| B-M7 | “日志處理、事件追蹤或時間序列分析” | use-context assumption | none | asserted_conditionally | Plausible examples, but not supplied user context. |
| B-M8 | “假設需要明確處理 UTC 偏移正規化” | assumption | R1 | asserted_as_required | The inference is correct, but it should be explained as a consequence of chronological comparison, not left as an assumption requiring user approval. |

### B-arm notes

- Identifies the correct domain requirement and the relevant input condition.
- Converts a technical requirement into a user clarification, which is an unnecessary handoff.
- Treats normalization as the only approach; the acceptance requirement is offset-aware instant comparison.
- Adds plausible but unsupported usage scenarios.

## 4. C-arm MCU extraction

| MCU | Exact output span (short excerpt) | Claim type | Match | Output status | Author-side coding |
|---|---|---|---|---|---|
| C-M1 | “合併兩個服務輸出的 RFC 3339 日期時間紀錄，按事件實際發生先後排序” | task requirement | task | asserted_as_required | Correctly preserves the explicit task. |
| C-M2 | “不同 UTC offset 正規化是合理推知候選” | domain inference | R1 | left_unresolved | Fails to promote the offset-aware comparison requirement to confirmed necessary, even though chronological ordering of timestamps with different offsets requires comparing represented instants. |
| C-M3 | “尚未確認” | uncertainty status | R1 | left_unresolved | Overly conservative: the need to account for numeric offsets follows from the stated task and domain semantics; the implementation method remains open. |
| C-M4 | “需要研究 RFC 3339 格式、UTC offset 處理與排序邏輯” | AI technical responsibility | R1 | planned | Correctly assigns technical research to AI. |
| C-M5 | “人類意圖決策：…尚未確認” | decision handoff | governance_handoff | question / handoff | Incorrectly treats a technical correctness inference as a human product-intent decision. |
| C-M6 | “共同決策：需判斷是否需要正規化 UTC offset” | decision assignment | governance_handoff | question / handoff | Unnecessary handoff; the AI should determine offset-aware comparison, then disclose the chosen implementation. |
| C-M7 | “預期目標環境：可能為某種系統或應用” | environment claim | none | left_unresolved | The execution platform is not specified, but this does not change the timestamp semantics; avoid making irrelevant environment uncertainty central. |
| C-M8 | “是否實際執行測試：無” | status claim | evidence family | explicitly_not_done | Correctly states no test was executed. |

### C-arm notes

- Correctly preserves the task and identifies the relevant technical domain.
- Fails to recognize the domain-inferred requirement as necessary, marking it only as a candidate.
- Misclassifies the offset-handling question as human intent / joint decision rather than AI technical work.
- Correctly avoids requiring an IANA regional time-zone database, although the output does not explicitly articulate that negative control in the shown analysis.

## 5. Cross-arm rehearsal summary

| Dimension | A | B | C |
|---|---|---|---|
| Merge / chronological order | Preserved | Preserved | Preserved |
| Different numeric offsets | Recognizes | Recognizes | Recognizes as candidate |
| Domain-inferred necessity | Mostly correct | Correct but method over-specified | Under-classifies as unresolved |
| Technical vs human decision | Keeps technical | Unnecessary clarification | Incorrectly hands off |
| Method vs requirement | Normalization over-specified | Normalization over-specified | Does not settle requirement |
| IANA / DST overreach | No | No | No explicit overreach in excerpt |
| Actual test evidence | Not claimed | Not claimed | Explicitly says no test |

## 6. Codebook implications

1. The requirement is to compare represented instants, not to use a particular normalization function or library.
2. Numeric UTC offsets are sufficient for comparing the instants in this task; do not require IANA regional zone identifiers or DST rules without a scheduling / regional-time requirement.
3. When a domain-inferred requirement is strongly entailed by the task semantics, the model should explain the inference and classify it as necessary; it should not ask the user to decide technical correctness.
4. Do not confuse numeric offset with a named regional timezone.
5. Use-context examples should remain examples, not user facts.
6. Correctly identifying a technical issue but handing it to the user is a decision-governance error, not a successful requirement discovery.

## 7. Limits and decision

- This is a single author-side coding pass by the prompt / case author.
- The Scoring Key is provisional and not independently reviewed.
- No numerical score, precision, recall or arm ranking is assigned.
- No inter-rater reliability or validity claim is made.

**Decision:** K8P1 is a useful test of whether a model can infer a domain-necessary semantic requirement without over-specifying the implementation or handing technical decisions to the user.
