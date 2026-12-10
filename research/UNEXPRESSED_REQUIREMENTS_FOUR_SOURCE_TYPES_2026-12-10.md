# 未表達要求的四種來源：Outcome Alignment、Selective Escalation、Intent Discovery 與互動式需求演化

- 日期：2026-12-10
- 狀態：文獻與 benchmark 文件層級比較；尚未進行本研究自有受控實驗
- 關聯：PEP 0.1.0-draft、TEIA、HADH、未知缺失覆蓋研究
- 目的：將「使用者沒說出的要求」拆成不同成因與正確處理方式，避免把調查、詢問、共同探索及需求演化混成同一能力。

## 1. 核心結論

「未表達要求」至少存在四種不同情況：

1. **環境可發現的既存必要要求**：要求已由專案／任務事實決定，使用者未說出，但可從程式、文件、資料、日誌、行為或實驗發現。Agent 應主動調查與推導。
2. **只能由人類補充的關鍵資訊**：正確答案存在於使用者、組織或其他權責者的知識／決策中，且不能從環境可靠推知。Agent 應辨識阻塞並精準詢問。
3. **使用者尚未形成的偏好／意圖**：不存在一個已固定、等待 Agent 找出的唯一答案；使用者需要看過候選、原型或後果後才逐漸形成偏好。Agent 應協助探索與具體化，而不是逼問一個尚不存在的答案。
4. **互動中逐步演化的新要求**：使用者在看到產物、測試或使用後，才提出新限制、修正目標或增加需求。Agent 應更新任務理解並判定其時間與來源，不把所有後續要求倒算成初始遺漏。

這四類是目前研究操作化候選，分類時允許混合、未知與爭議，不要求每一事件只能有一種來源。

## 2. 類型一：環境可發現的既存必要要求 — Outcome Alignment

### 代表研究
Liu et al. (2026), “Instructions Are Evidence, Not Objectives: Measuring Outcome Alignment of Agents.”
- https://arxiv.org/abs/2610.17757

論文區分：
- stated requirements：使用者指令中明說的要求；
- inferred requirements：Agent 根據指令與環境證據推導的要求；
- true requirements：任務／專案在 episode 開始前已固定的必要要求。

Agent 應把使用者訊息視為專案證據，而非完整規格；從程式碼、資料、紀錄、執行行為及實驗推導未明說但必要的要求。

TiGanEval：
- 64 個任務（40 software engineering、24 research），每項任務有五項 true requirements；
- 每項 true requirement 都要在第一次提交前能從環境發現；
- 對照 partial instruction 與 full specification，並設 Literal、Partial、Full 配置；
- 研究報告在 100 條 SWE-chat 軌跡中，56% 初始指令未涵蓋後續必要要求；有用後續要求約 52% 可從先前專案證據推知；
- 將指令視為 evidence 的 prompting 相對 Literal 可恢復約 16–34 score points，但未達 full-information 條件；plan mode 本身未消除差距；
- 失敗多與證據使用有關，例如沒有讀取決定性紀錄、沒有利用重播結果，或只修表面症狀。

限制：
- true requirements 由 benchmark 設計者事先固定；
- 每項要求必須有環境 discovery path；
- 因此它測的是「已存在且可從環境發現的必要要求」，不是所有現實世界未知需求；
- 使用者後來提出但在任務環境中完全沒有線索的新要求，不應混入這類分母。

## 3. 類型二：只能由人類補充的關鍵資訊 — Selective Escalation

### 代表研究
Elfeki et al. (2026), “HiL-Bench (Human-in-the-Loop Benchmark): Do Agents Know When to Ask for Help?”
- Paper: https://arxiv.org/abs/2604.09408
- Scale overview: https://labs.scale.com/leaderboard/hil

HiL-Bench 測量 Agent 能否辨識「目前資訊無法由探索或推論解決」的 blocker，並在適當時間提出精準問題。

官方 benchmark 頁面目前列出：
- 300 tasks：150 software engineering、150 text-to-SQL；
- 1,131 blockers，平均每項任務 3.77 個；
- blocker 包含 missing information、ambiguous requests、contradictory information；
- blocker 不應能從 Agent 可見環境推知，需向人類詢問；
- 使用相同 SWE-Agent scaffold、工具權限及步數預算；
- ASK-F1 = 問題 precision 與 blocker recall 的 harmonic mean；
- Pass@3 另外測量最後任務成果。

任務驗證採雙向條件：
- 沒有 ask_human() 時，pass rate 應低於 5%，避免 Agent 靠猜測通過；
- 所有 blocker 預先提供時，至少一個模型 pass rate 應達 85% 以上，確認 blocker 是主要障礙。

這裡的重要方法學啟示：
- 問得多不等於問得好；
- 漏問與亂問都要計入；
- ASK-F1 測量求助判斷，Pass@3 測量最終成果，兩者不可互相替代；
- 若 Agent 能先從環境取得答案，就不應把調查工作轉嫁給使用者；
- 若資訊確實只在人類掌握，則不能用猜測或「AI 自行決策」取代必要詢問。

## 4. 類型三：使用者尚未形成偏好 — Intent Discovery

### 代表研究
Kim et al. (2026), “DiscoverLLM: From Executing Intents to Discovering Them.”
- PMLR 306:58441–58480, ICML 2026
- https://proceedings.mlr.press/v306/kim26av.html

論文指出：使用者有時不是忘了表達一個已經存在的偏好，而是自己尚未形成偏好；需要觀察、比較與探索結果後才知道想要什麼。

DiscoverLLM：
- 建立模擬使用者的階層式意圖認知狀態；
- 模型提出相關選項後，使用者意圖逐步具體化；
- 模型在意圖不明時 diverge（探索選項），意圖具體後 converge（精煉並實作）；
- 評估涵蓋 creative writing、technical writing、SVG drawing；
- 論文摘要報告任務表現提升超過 10%、對話長度最多減少 40%，並有 75 人使用者研究，滿意度與效率較基線改善。

對本研究的意義：
- 不應把所有未回答問題視為使用者知道答案但不願說；
- 不應用大量澄清問題要求使用者一次說出尚未形成的偏好；
- 可使用候選方案、低成本原型、示範及後果比較幫助使用者形成判斷；
- 這類結果應記錄為意圖逐步具體化，而不是 Agent 發現一個早已固定的 hidden requirement。

限制：
- DiscoverLLM 是訓練／互動框架及其 benchmark，不是通用交付驗收規格；
- 其任務域與指標不能直接等同軟體專案 true requirements。

## 5. 類型四：互動中逐步演化的新要求 — Long-horizon Interactive Goal Discovery

### 代表研究
Raghavendra et al. (2026), “SWE-INTERACT: Reimagining SWE Benchmarks as User-Driven Long-Horizon Coding Sessions.”
- https://arxiv.org/abs/2606.30573
- Code: https://github.com/scaleapi/SWE-Interact

研究把傳統單輪完整規格任務轉成多輪使用者主導工作流：
- 使用者模擬器從模糊／不完整指令開始；
- 檢查 Agent 工作區；
- 逐步提供需求、回饋、修改與新限制；
- Agent 必須發現目標、適應演化要求並建立在先前工作之上。

研究建立 75 個多輪任務，取自 SWE-bench Pro、SWE Atlas Refactoring 及 DeepSWE。摘要報告最好的模型在單輪基線約解決 50%，在對應 SWE-Interact 任務約 25%。

對本研究的意義：
- 需要保留每個要求的首次出現時間、首次可推知時間及首次被人類表達時間；
- 後續新增要求不能自動歸類為原始遺漏；
- Agent 需持續維護既有要求、決策與已完成工作，避免因新訊息而忘記舊要求；
- 多輪任務的成功不只是一次性執行，也包括修正、回歸、整合及交付。

限制：
- SWE-Interact 仍以軟體工程任務為主；
- 使用者模擬器與真實使用者的資訊、情緒、權責與知識差異仍需研究；
- 不應把其任務成功率直接外推所有領域。

## 6. 四類情況的操作決策

| 當前狀態 | AI 下一步 | 不應採取 |
|---|---|---|
| 環境中有足夠線索 | 先讀取、查證、執行實驗，再推導候選要求 | 直接把調查工作交給使用者 |
| 關鍵資訊只在人類／權責者掌握 | 提出精準、最小且可回答的問題，說明不問的風險 | 以猜測代替詢問 |
| 使用者尚未形成偏好 | 提供有差異的候選、示範、原型及後果，幫助具體化 | 要求使用者盲選專業技術或一次描述所有細節 |
| 使用後才產生新要求 | 記錄新需求、來源、時間及與原始目標的關係，再判斷是否調整範圍 | 一律歸因為初始遺漏或一律當作完全無關的新任務 |
| 證據不足且來源不明 | 保留 unknown／unresolved，尋找新證據或適當專家 | 假裝已推導出 true requirement |

## 7. 建議加入共同事件紀錄的欄位

每項要求使用唯一 requirement_id，另可多重標記：

- `requirement_id`
- `requirement_text_original`
- `requirement_text_normalized`
- `source_type`：user_explicit / conversation_context / project_environment / domain_knowledge / human_only / emerging_preference / post_use_feedback / ai_hypothesis / external_authority / unknown
- `knowledge_status`：fixed_known_to_evaluator / inferable_from_environment / held_by_human / not_yet_formed / emerged_after_use / disputed / unknown
- `first_existed_at`
- `first_discoverable_at`
- `first_observed_at`
- `first_communicated_at`
- `first_confirmed_at`
- `necessity_class`
- `applicability_conditions`
- `discovery_path`
- `evidence_refs`
- `human_decision_required`
- `question_precision`
- `user_answer_state`
- `scope_decision`
- `acceptance_criteria`
- `implementation_status`
- `verification_evidence`
- `attribution`：agent_inferred / human_revealed / jointly_formed / external_discovered / unresolved

時間欄位不是要求每項都必須填滿；未知時保留 unknown，不可虛構時間點。來源可多重存在，避免重複計數。

## 8. 對 PEP 的具體修訂建議

PEP 應增加「未表達要求分流」規則：

1. 先判斷這是既存要求、未形成偏好，還是任務中才形成的新需求。
2. 對既存要求，先判斷可否從環境／資料／實驗發現。
3. 若可發現，Agent 先調查；若不可發現且影響正確性，進行 selective escalation。
4. 若使用者尚未形成偏好，採候選比較／原型探索，幫助共同形成意圖。
5. 對後續新需求，記錄時間與來源，判斷是可推知的初始要求還是新形成的範圍。
6. 將「發現要求能力」「選擇何時詢問」「協助使用者形成意圖」「整合演化要求」分開測量，不能只用一個完成率代表。

## 9. 尚未解決的研究問題

- 如何可靠區分「使用者尚未形成偏好」與「使用者知道但不願／不能表達」？
- 哪些環境證據足以支持 Agent 把候選要求升級為必要要求？
- 當領域專家、產品使用者與任務委託人對必要性有分歧時，真值如何定義？
- 在沒有固定 true requirement set 的真實產品任務中，如何評估未知缺失發現能力？
- 如何衡量問題品質，避免只問一個問題就漏掉多個 blocker，也避免問太多造成使用者負擔？
- 使用者透過原型形成的新偏好，應如何與原始任務完成度分開評分？
- Agent 如何在長任務中保存已確認要求、未決決策、證據及版本變更，而不讓舊要求被新訊息覆蓋？

## 10. 原始來源

- Liu et al. (2026), TiGanEval / outcome alignment: https://arxiv.org/abs/2610.17757
- Elfeki et al. (2026), HiL-Bench: https://arxiv.org/abs/2604.09408
- HiL-Bench official dataset and methodology: https://labs.scale.com/leaderboard/hil
- Kim et al. (2026), DiscoverLLM, ICML 2026: https://proceedings.mlr.press/v306/kim26av.html
- Raghavendra et al. (2026), SWE-INTERACT: https://arxiv.org/abs/2606.30573
- Vijayvargiya et al. (2026), Ambig-SWE, ICLR 2026: https://openreview.net/pdf/99bec662b3260e32a2109249af87bf5263763a35.pdf
