# 近似完成性治理與提示詞執行方案：第二輪深入比較

- 日期：2026-12-10
- 狀態：探索性搜尋；已對部分 GitHub 專案 README／核心指令文件作原始檔案核對
- 關聯：PEP `prompts/AI_COMPLETION_EXECUTION_PACK.md` 0.1.0-draft
- 本輪目的：擴大搜尋後重新評估 PEP 的相似方案、新穎性邊界及後續研究定位。

## 1. 重要修正

上一輪的結論「已查閱代表性文件中未找到完全相同的跨領域整合包」需要更新。第二輪搜尋找到多個更接近 PEP 的通用 Agent 治理／提示詞產物，尤其：

- `odai`：通用 Agent 任務治理框架；
- `agent-prompt-builder`：跨多種 Agent 的通用提示詞產生器，包含 lint 與行為評測；
- `agent.task`：可攜式、機器可讀任務契約；
- `agent-spec`：人類意圖編譯成需求 IR 與可驗證任務契約；
- `agent-core`：行為與執行框架，含主動驗證工具；
- TiGanEval：直接測量 Agent 能否從不完整指令與環境證據推導真正必要要求的 benchmark。

因此，不能再把 PEP 描述為「可能少見的通用完成性提示詞整合」。更準確的定位必須透過逐項功能、範圍及實測比較後決定。

## 2. 本輪核對的方案

### 2.1 odai — 通用 Agent 任務治理框架

來源：
- Repository: https://github.com/orziz/odai
- Core skill: https://github.com/orziz/odai/blob/main/skills/odai/SKILL.md
- Verification: https://github.com/orziz/odai/blob/main/skills/odai/references/verification.md
- Planning: https://github.com/orziz/odai/blob/main/skills/odai/references/planning.md

已直接讀取上述 README、SKILL.md、verification.md、planning.md 原始檔案。

其核心原則：
- 使用者定義任務；證據決定路線；方法依情勢調整；驗證決定完成；邊界決定停止。
- 區分使用者目標、事實、假設、授權、風險及驗收。
- 只在缺失資訊會改變目標、範圍、授權、驗收、風險或停止條件時提問。
- 能從檔案、命令、日誌、測試或專案上下文核實的，先核實再問。
- 簡單任務保持輕量；複雜、高風險任務才加深處理。
- 不把發現、推薦、建立或呼叫能力當成完成。
- 驗證要求證據綁定實際對象、版本及屬性，區分測試、建置、靜態檢查、diff、截圖、日誌與人工觀察。
- 計畫模組要求檢查真實入口、依賴、呼叫關係、既有決策、整體連接與跨輪狀態；計畫完成不等於實作完成。

與 PEP 的關係：
- **高度概念重疊**：目標理解、事實／推斷／未知、目標與授權、範圍、整體解決、證據驗證、完成判定及停止邊界。
- odai 的治理原則與 PEP 多處高度接近，尤其「完成由驗證決定」及「不能因清單勾完、局部通過或模型自報而宣告完成」。
- odai 比 PEP 0.1 更強調依缺口載入模組、最簡充分路徑、低負擔、證據重用及跨輪狀態。
- PEP 目前較明確列出需求來源類型、必要性分類、首次可知時間／發現時間及未知缺失檢查視角；在已讀取的 odai 核心文件中，未見同樣完整的結構化三軸登錄格式。但這只是已查閱文件的差異，不能推斷整個專案沒有其他實作。

重要限制：
- 目前核對的是專案自述與核心 Markdown 文件，不代表獨立驗證其實際執行效果。
- odai 是一套通用治理 skill／模組化框架，不只是單一貼上即用的長提示詞。
- 不可把 README 的設計主張當成實證結果。

### 2.2 agent-prompt-builder — 通用提示詞產生器

來源：
- Repository: https://github.com/marmixes/agent-prompt-builder

已直接讀取 README。專案自述支援 Claude Code、OpenCode、Hermes、OpenClaw、Codex、本地模型及一般 LLM；涵蓋 build、debug、research、ML、infra、real devices、security、docs、writing 等任務類型。

其內容包括：
- 目標轉換成結構化提示詞；
- 固定模板包含 ROLE、GOAL、STRICT RULES、CONTEXT、SOURCES、SPECIFICS、STANDARDS、APPROACH、REQUIREMENTS、RISKS、CONSTRAINTS、VERIFICATION、WORKING BEHAVIOUR、ROLLBACK、PHASES、BEFORE YOU FINISH、PROGRESS、OUTPUT、STOP WHEN、UNVERIFIED；
- CLI、prompt lint、14 個行為測試及 grader；
- 規則包括 baseline first、research first、proof、no guessing、no done without proof、stop；
- 大型專案有分階段研究、設計與執行模式。

與 PEP 的關係：
- **形式與用途高度重疊**：兩者都希望產生可直接給 Agent 執行的結構化提示詞。
- **工作行為及驗收重疊**：要求、風險、環境、驗證、停止條件、未驗證事項。
- **跨領域範圍較廣**：README 宣稱涵蓋多種任務與一般提示詞，而非只有軟體開發。
- PEP 目前較集中於「完成性判定」及未知必要要求；agent-prompt-builder 更像提示詞編譯／產生／lint／行為評測工具。

重要限制：
- README 的「14 個行為測試」及功能宣稱需進一步檢查實際測試案例、評分規準、執行紀錄與結果，不能只依 README 推定有效。
- 目前只完成 README 核對，尚未審查其完整 SKILL、模板、lint 規則及 evals。

### 2.3 agent.task — 可攜式任務契約

來源：
- Repository: https://github.com/shailvshah/agent-task
- Schema: https://github.com/shailvshah/agent-task/blob/main/spec/v0.1.json

已直接讀取 README。其 v0.1 契約核心欄位：
- goal：summary、outcome、not；
- accept：state、assertion、rubric 等驗收；
- constraints：scope、never、require_approval_if；
- budget：tokens、cost、wall time、超限處理；
- rollback：違反限制時回復；
- meta：任務 ID、建立者、時間、能力需求。

README 說明 accept 與 rollback 由外部工具消費，不是只把它們交給 LLM 閱讀；並列出 CLI validate、inject、evaluate 等命令。專案自述狀態為 pre-release v0.1.0，部分 TypeScript／CrewAI／Agno adapters 及 RFC 尚未完成。

與 PEP 的關係：
- **任務結果與驗收高度重疊**：把目標、驗收、限制、預算與回復寫成結構化契約。
- 比 Markdown 提示詞更偏向機器可讀資料格式及工具整合。
- 目前 v0.1 沒有明確涵蓋從不完整人類指令中主動發現隱含必要要求，也未見 PEP 的需求來源／必要性／時間分類。
- v0.2 才規劃 inputs、phases、subtasks、environment；不能把未完成欄位當作已具備。

重要限制：
- 專案標示 pre-release；應區分 schema 已定義、CLI 已實作、adapter 已接通與端到端實際驗證。
- README 展示的 task contract 是結構範例，不等於所有 accept 類型已由實際 runtime 正確執行。

### 2.4 agent-spec — Intent Compiler／AI-native BDD 規格驗證

來源：
- Repository: https://github.com/ZhangHanDong/agent-spec
- Architecture: https://github.com/ZhangHanDong/agent-spec/blob/main/docs/intent-compiler/architecture.md

已直接讀取 README 與 architecture 文件。

目前流程包括：
- 人類意圖（PRD、issue、對話）；
- AI 草擬 Candidate Requirement Blocks；
- 人類審查並接受／拒絕；
- Requirement IR、MUST／SHOULD／MAY、EARS／ISO-29148 lint、依賴 DAG；
- work units、Task Contracts、plan DAG；
- implementation、deterministic lifecycle gates、traceability；
- pass／fail／skip／uncertain／pending_review 等判定。

README 明確列出三個核心限制：
1. **Cold-start product judgment**：工具驗證程式是否符合契約，不會自行判斷契約是否描述了正確產品；需要產品判斷來寫出正確 Rules 與 Scenarios。
2. 架構品味／適當耦合等不能完全靠 DSL lint 決定。
3. NFR 的效能、可靠性、擴展性需要專用 runner；即使有 runner，結論也可能是 uncertain 或 pending_review。
4. False sense of security：lifecycle 通過只代表符合契約，不代表契約本身完整；需搭配週期性人類與 AI 架構審查。

其架構文件亦說明 Requirement Governance、Code Graph、Intent-Code Linker、Quality Planning、Execution Bundle 中有些是 planned extensions，不能全部當成已交付功能。

與 PEP 的關係：
- **軟體領域高度重疊**：需求拆解、需求確認、可驗證契約、實作與證據追溯。
- agent-spec 在需求狀態機、確定性驗證、traceability 及工具鏈方面比 PEP 0.1 更具體。
- 其明示的 cold-start product judgment 限制正好對應 PEP 的未知必要要求發現問題：把已知需求變成可驗證契約，並不自動解決最初如何發現完整需求。
- PEP 若要有增量，應研究如何提高需求候選的發現與必要性判斷，而不是重做規格／契約／測試追溯系統。

### 2.5 Agent Core — 編碼 Agent 的行為與主動驗證

來源：
- Repository: https://github.com/nguyenxp3n/agent-core

已直接讀取 README。專案自述提供 Skill 與 MCP Server 兩種形式，包含：
- principles、execution、verification 三模組；
- 八階段執行流程；
- 非破壞性 checkpoint；
- 主動 defect hunting；
- evidence hierarchy；
- verify_outcome 工具可執行命令或檢查磁碟產物；
- 將 PASS、FAIL、PARTIAL、UNVERIFIED 分開；
- 自動化整合測試與 GitHub Actions。

與 PEP 的關係：
- 完成證據、反向找缺陷、停止條件、未驗證狀態高度重疊。
- 主要面向 coding／software engineering agents；PEP 的主張則是跨領域完成性執行流程。
- 它提供可執行的驗證工具，而 PEP 目前主要是自然語言提示詞，兩者在工具能力上不能等同。

重要限制：
- README 的測試套件存在不等於驗證引擎已對所有 Agent、環境及任務有效；需要檢查實際測試及失敗案例。
- 目前尚未讀取所有核心 skill 與 MCP 實作，故只做 README 層級比較。

## 3. TiGanEval — 與本研究核心問題最直接的實證連結

論文：
- Kaiming Liu et al. (2026), “Instructions Are Evidence, Not Objectives: Measuring Outcome Alignment of Agents”
- https://arxiv.org/abs/2610.17757
- benchmark：TiGanEval；task synthesis pipeline：TiGanTrans。

### 3.1 核心構念

論文把三種要求區分：
- stated requirements：使用者在指令中表達的要求；
- inferred requirements：Agent 根據指令與環境證據推導的要求；
- true requirements：由任務／專案在 episode 開始前固定的真實必要要求。

Agent 應把使用者訊息視為專案證據，而非完整規格；透過檢查程式碼、紀錄、執行行為與實驗，在使用者發現問題並追加指令之前，推導未明說但必要的要求。論文稱此能力 outcome alignment。

### 3.2 benchmark 設計

- 64 個任務：40 個 software engineering、24 個 research tasks。
- 每個任務有五項 true requirements。
- 每項要求必須能由 Agent 在首次提交前從工作區程式碼、紀錄或實驗中發現。
- 每個任務有 partial instruction 與 full specification 兩種條件。
- 使用者模擬器觀察交付後果並追加指令。
- 有 Literal、Partial、Full 三種設定；另測試 plan mode。
- 最多四次 partial submissions，最多 120 turns、360 tool calls。
- 評估十二個模型；部分模型有三次 seed replication。

### 3.3 主要結果

論文報告：
- 100 條 SWE-chat 使用者／Agent 軌跡的初步分析中，56% 初始指令沒有涵蓋後續成為必要的要求；有用的後續要求中約 52% 可從先前專案證據推知。
- TiGanEval 中，Partial 相對 Full 的成功率落差很大；摘要報告前沿模型下降約 53–67 個百分點。
- 把指令當作 evidence 的 prompting，相對 Literal 可恢復約 16–34 個 score points，但仍無法達到 full-information 水準。
- Plan mode 本身未能補足 outcome alignment 能力。
- 多數失敗是 evidence-use failure，而不只是 execution failure：例如未讀決定性紀錄、未利用重播輸出的證據、修復表面症狀卻沒抓到規則。
- 研究任務在部分條件下比軟體任務更難，因為未明說要求可能涉及範圍、控制組、預算等，不一定有直接執行錯誤可提示。

以上數字只適用於該論文的任務集、模型、工具、預算及定義，不能外推一般 AI 完成率，也不是 PEP 的有效性數據。

### 3.4 對 PEP 的直接影響

這篇研究與 PEP 的「使用者沒有列出所有必要要求，AI 應從可取得證據推導」高度重疊。它已經：
- 定義 stated／inferred／true requirements；
- 把 requirement gap 變成可測量能力；
- 提供 partial vs full 對照；
- 測試 instruction prompt 與 plan-mode harness；
- 分析 Agent 如何處理／忽略環境證據。

因此，PEP 不能把「把使用者指令視為不完整證據，而非完整規格」當成獨有概念。

### 3.5 TiGanEval 的重要邊界

- benchmark 的 true requirements 由任務設計者事先固定，並要求每項都可在工作區中發現；它不是證明現實世界所有未知需求都可被發現。
- 若需求根本不在現有文件、程式、紀錄、行為或可執行實驗中留下可發現線索，這個 benchmark 的前提不涵蓋該情況。
- 它把使用者未明說但可從專案發現的要求，與使用者看見交付後才提出的新要求分開；這對本研究的時間軸與歸因方法非常重要。
- 研究者需把「領域／產品本身必要，但環境沒有線索」與「專案已有證據、AI 沒有使用」分開，不能用同一個 outcome-alignment 分數混為一談。
- 論文 limitations 指出成本限制任務規模，且模擬使用者根據預寫觀察和互動歷史產生後續指令，無法完整捕捉使用者信念只部分表達或逐步揭露需求等複雜行為。

## 4. 重新定位 PEP 0.1.0

目前 PEP 不應被定位為「新型通用 AI 完成框架」或「獨創的完成性提示詞」。

較謹慎的定位：

> PEP 是一個以完成性判定為中心的研究型提示詞原型，嘗試將 outcome alignment、需求必要性與來源追溯、目標環境意圖、人機決策授權及證據限定完成宣告整合成跨任務可測試的工作規則。

其可能的增量需分成三種：
1. **整合增量**：把不同領域的成熟方法組合成一個可執行流程。
2. **操作化增量**：對要求來源、必要性、適用條件、首次可知／發現時間、使用後新需求及未知狀態建立可比較記錄。
3. **實證增量**：證明這些規則相對於 odai、agent-prompt-builder、agent-spec、agent-core 或 TiGanEval-style prompting，確實改善某些指標且成本可接受。

前兩者目前是設計候選；第三者尚未完成。

## 5. 更新後的比較矩陣

符號說明：
- 高：文件明確將其作為核心功能；
- 中：有相關功能，但不是核心或範圍較窄；
- 低／未見：已查閱文件中未見明確機制；不代表整個專案不存在；
- 不適用：方案類型本身不同。

| 方案 | 通用／跨領域 | 目標／授權治理 | 未知必要要求推導 | 必要性／需求治理 | 機器可驗收 | 證據與完成判定 | 實證評測 |
|---|---|---|---|---|---|---|---|
| PEP 0.1 | 設計目標高 | 高（提示詞規則） | 高（提示詞規則） | 高（候選分類） | 低（主要自然語言） | 高（設計規則） | 尚無 |
| odai | 高 | 高 | 中至高（依環境證據與缺口治理；未見同型需求分類表） | 中 | 中（依工具／外部證據） | 高 | 本輪未獨立測試 |
| agent-prompt-builder | 高 | 中至高（按工作類型） | 中（research first／risks／unverified） | 中 | 中（prompt lint／行為 eval） | 高（提示詞層） | 專案自述有 14 evals；尚未審核 |
| agent.task | 高（格式目標） | 高（constraints／approval） | 低／未見 | 中（任務契約） | 高（accept schema／validator 目標） | 高（契約驗收） | 尚需檢查實際 adapter |
| agent-spec | 主要 software | 高（人類接受需求） | 低至中（明示 cold-start product judgment 不解決） | 高 | 高 | 高 | 有測試／CI；非跨領域完成性 benchmark |
| Agent Core | 主要 software | 中 | 中（active defect hunt） | 中 | 高（MCP 驗證工具） | 高 | README 自述整合測試；尚未獨立審查 |
| TiGanEval | benchmark，非執行包 | 實驗設計中有使用者互動 | 高（只限環境中可發現的真實要求） | 高（固定 true requirements） | 高（machine-checkable predicates） | 高（private evaluator／軌跡） | 高（研究本身） |

此矩陣是文件層級初判，不是功能測試結果。尤其 odai、agent-prompt-builder、agent-core 的「未見」欄位不得視為已證明不存在。

## 6. 對研究設計的改變

原本的 baseline／PEP full／PEP compact 比較不足以證明 PEP 的增量。建議分兩個層次：

### 層次 A：任務執行方案比較
- Baseline（無額外治理提示）；
- PEP full／compact；
- odai；
- agent-prompt-builder；
- 軟體任務加 agent-spec／Agent Core；
- 如可行，採 TiGanEval 或自行建立同類型 partial-vs-full task。

### 層次 B：能力／構念測量
對每個任務獨立標記：
- 使用者明示要求；
- 依上下文可推知要求；
- 依專案環境證據可推知要求；
- 依領域／產品知識判斷必要、但未必有環境線索的要求；
- 使用者後續才形成的新需求；
- AI 自行提出的可選擴展；
- 不適用／爭議／未知。

並測量：
- 有效必要要求發現率；
- 可從環境推知但 AI 漏掉的要求；
- AI 錯誤新增／錯誤必要化的要求；
- 要求發現所用證據及其可發現時間；
- 人類澄清的有效性與負擔；
- 目標／環境偏差；
- 授權錯誤；
- 實作、整合、驗收結果；
- 成本、時間、token、工具使用及過度流程化。

關鍵設計：
- 不能只由 Agent 自己判斷自己的新增要求是否正確。
- true requirement set 應由獨立領域專家及任務設計者預先定義，並保留可反駁及不適用條件。
- 對環境可發現要求，需提供 discovery path；對沒有環境線索的領域必要要求，應另外標記，不能硬塞進 TiGanEval 式分母。
- partial 與 full instruction 必須共用同一個真實任務、環境及評估器，僅改變使用者初始知道／表達的資訊。
- 需區分提示詞介入效果與模型本身能力，因論文結果顯示 prompting 可改善但未消除差距。

## 7. 下一步

1. 完成 odai 核心 skill 的更完整版本核對及其測試／驗證入口審查。
2. 審查 agent-prompt-builder 的模板、lint、14 個 evals 及結果，不只看 README。
3. 審查 agent-core 的 SKILL、MCP 驗證實作與測試。
4. 審查 agent-spec 實際測試、fixture、lifecycle／trace 命令與已完成／規劃中功能。
5. 取得 TiGanEval 論文附錄完整 prompts、任務建置規則與 benchmark 可用性，設計一個可重現小型測試。
6. 修訂 PEP 0.1，避免重複成熟框架已有的通用治理規則；保留真正要研究的要求來源／必要性／時間分類及跨領域缺失歸因。
7. 在未完成上述審查前，不宣稱 PEP 新穎或優於既有方案。
