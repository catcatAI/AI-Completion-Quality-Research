# AI 提示詞、Agent 工作流與完成性判定方案比較（探索性）

- 日期：2026-12-10
- 狀態：探索性網路蒐集與文件層級比較；非系統性回顧
- 關聯產物：`prompts/AI_COMPLETION_EXECUTION_PACK.md`（PEP 0.1.0-draft）
- 目的：辨識現有方案與 PEP 的重疊、差異、可借鑑設計及研究缺口。

## 1. 先界定比較對象

「AI 提示詞」是過於寬泛的通稱。至少應區分：

1. 單次提示詞／提示詞模板：規定一次輸入與輸出的內容。
2. 持續性 Agent 指令：提供專案背景、行為規則、工具與工作慣例。
3. 工作流／Agent 方法：把需求、規劃、實作、檢查及修正組成多階段流程。
4. 需求工程方法：識別、分析、確認、追溯及管理需求。
5. 評測框架／Benchmark：測量模型或 Agent 的表現，不一定直接指導它如何完成任務。
6. 軟體工程生命週期／品質標準：定義工程活動、要求品質與驗收證據，通常不是提示詞。

不能因為兩者都使用 Markdown、checklist 或 agent 指令，就認定它們是同類產品。

## 2. 代表性方案

### 2.1 GitHub Spec Kit

官方文件：
- https://github.github.com/spec-kit/
- https://github.github.io/spec-kit/reference/agentic-sdd.html
- https://github.github.io/spec-kit/quickstart

官方描述其核心 Spec-Driven Development 流程為 Specify → Plan → Tasks → Implement → Converge；每個階段產生 Markdown 產物供下一階段使用，並提供澄清、檢查清單及跨文件一致性分析等品質閘門。官方網站亦列出 bug fixing、idea assessment、可自訂工作流、社群擴充及多種 Agent 整合。

與 PEP 的重疊：
- 原始意圖／規格先於實作；
- 澄清模糊要求；
- 規劃、拆解、實作及收斂；
- 以產物和檢查清單保持階段間可追溯性。

目前文件層級比較的差異／尚未確認：
- Spec Kit 是可擴充的工作流工具箱，不應被簡化成單一提示詞。
- 已查閱的官方文件未顯示它把未知必要要求的知識來源、需求必要性分類、AI 執行環境與目標環境區分、人類沉默不等於授權，以及跨領域完成判定全部整合成同一通用構念。
- Spec Kit 官方明確允許自訂超出軟體開發的流程；因此不可聲稱它只能用於軟體。應說目前可查閱的核心流程與代表性範例主要以軟體規格及開發為中心。

### 2.2 AGENTS.md

官方網站：
- https://agents.md/

AGENTS.md 是供 coding agents 使用的開放格式專案指令文件，提供專案背景、建置與測試方式、慣例及導航資訊。官方網站稱其被超過 60,000 個開源專案使用（此為網站自述數字，非本研究獨立統計）。

與 PEP 的重疊：
- 以 Markdown 保存持續性指令；
- 可提供專案上下文、測試命令與修改限制；
- 可降低 Agent 對專案慣例的誤解。

差異：
- 它主要回答「AI 在這個專案中應如何工作」，不是完整回答「任務在什麼條件下才算完成」。
- 不應將 AGENTS.md 的採用數量當成完成性判定框架的採用數量。

### 2.3 Anthropic — Building Effective Agents

原始文章：
- https://www.anthropic.com/engineering/building-effective-agents

文章區分 workflows（預先定義的程式路徑）與 agents（模型動態控制流程及工具使用），並介紹 prompt chaining、orchestrator-workers、evaluator-optimizer 等模式。文章強調從簡單、可組合的模式開始，只有在實測有改善時才增加複雜度。

與 PEP 的重疊：
- 任務分解、逐階段處理、評估與迭代；
- 可把檢查步驟組成工作流，而非只靠一次生成；
- 強調透過測量決定是否增加流程複雜度。

差異：
- 文章主要是 Agent 系統設計模式指引，不是跨領域的完成性分類或未知必要需求判定標準。
- PEP 應借鑑其「簡單起步、組合與實測」原則，避免把提示詞無限制加長。

### 2.4 BMad Method

官方文件：
- https://github.com/bmad-code-org/BMAD-METHOD
- https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/skills-and-agents.md

官方技能涵蓋專案上下文、互動式建置、自治迭代、獨立程式碼審查、人工 walkthrough、端到端測試產生及 retrospective。官方介紹將思考／研究與建置工作分開，並讓人類掌握重要決策。

與 PEP 的重疊：
- 多階段規劃、實作、審查、測試與回顧；
- 可將不同工作責任分配給專門 Agent／Skill；
- 具有完成回顧及獨立檢查概念。

差異：
- 主要是一套 AI 輔助軟體開發方法與技能生態。
- 文件層級尚未證明它採用 PEP 的跨領域必要性分類、未知缺失來源追溯及目標環境意圖模型。

### 2.5 Promptfoo

官方文件：
- https://www.promptfoo.dev/
- https://www.promptfoo.dev/docs/configuration/expected-outputs/
- https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/

Promptfoo 可設定 prompts、providers、測試案例及 assertions，並支援輸出、上下文、對話及 Agent 軌跡等評測方式。它能比較提示詞／模型版本、檢查成本與延遲，並檢視失敗案例。

與 PEP 的重疊：
- 可以檢驗提示詞是否讓 AI 達到指定行為；
- 可使用同一批測試案例比較基線、完整包及精簡包；
- 可結合確定性斷言與模型評分。

差異：
- 它是評測與測試工具，不會自動提供正確、完整且有效的任務必要要求集合。
- 如果測試案例或評分規準遺漏了重要需求，評測仍可能錯誤判定通過。
- 因此 Promptfoo 是 PEP 的候選驗證工具，不是 PEP 的替代品。

### 2.6 OpenAI Prompt Engineering 指引

官方文件：
- https://developers.openai.com/api/docs/guides/prompt-engineering
- https://developers.openai.com/api/docs/guides/reasoning-best-practices

指引涵蓋訊息角色、指令、範例、上下文、Markdown／XML 結構、模型差異及提示詞測試。近期指引亦強調 outcome-first、明確成功條件、適當停止條件及缺失證據處理；對判斷性工作避免不必要的絕對命令與過度規定步驟。

與 PEP 的重疊：
- 目標、限制、上下文、成功條件及缺失證據；
- 提示詞需透過測試與迭代改良。

差異：
- 通用提示工程指引提供提示詞寫作原則，不等同於一套完整的需求發現、必要性判定、環境意圖及交付驗收流程。
- PEP 應吸收「結果導向、避免過度僵化」原則，並檢查目前版本是否有過度流程化風險。

## 3. 相關研究與評測基準（不是提示詞包）

### 3.1 ClarifyCodeBench（2026）

原始來源：https://arxiv.org/abs/2607.00711

研究針對程式需求模糊性，評估模型能否提出有效澄清問題，並提出 Turn-discounted Key Question Rate 與 Optimal Round Adherence 等互動品質指標。作者報告程式生成能力不必然代表需求澄清能力；多重歧義密度增加時，澄清表現會下降。

關聯：支持將需求澄清視為獨立能力，而不是假設會寫程式的模型自然會問對問題。

限制：範圍集中於程式生成需求澄清，不等於完整交付或跨領域完成性驗收。

### 3.2 SWE-RPG（2026）

原始來源：https://arxiv.org/abs/2608.09072

163 個任務、31 個 Python／Java repository；將需求澄清、實作規劃、程式生成及產物提交放進同一 repository-level benchmark，並以驗證過的中間 ground truth 診斷軌跡。論文報告受測 Agent 平均 resolved rate 31.5%，隱含需求恢復錯誤占 24.5%–46.0% agent runs。

關聯：支持分階段診斷，不只看最終 patch 是否通過測試。

限制：數據只代表該 benchmark、模型、Agent、任務及評分定義，不是一般 AI 完成率，也不能證明 PEP 有效。

### 3.3 Anthropic — Demystifying Evals for AI Agents（2026）

原始來源：https://www.anthropic.com/research/demystifying-evals-for-ai-agents

說明多輪 Agent 評測、task／trial／grader、環境最終狀態、軌跡及多次試驗。文章指出應評估 Agent 在環境中的實際結果，而不是只看最後的文字宣告。

關聯：PEP 的完成判定應綁定真實環境狀態與證據，並以多次試驗觀察隨機性。

限制：這是 Agent 評測方法指引，不是未知需求完整性理論。

### 3.4 NASA Software Requirements

原始來源：
- https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604503/SWE-050+-+Software+Requirements
- https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604505/SWE-051+-+Software+Requirements+Analysis

NASA 要求軟體需求被建立、記錄、核准及維護；需求分析包括正確性、一致性、清晰度、完整性、可追溯性、可行性、可驗證性及可維護性。

關聯：可作為 PEP 的需求品質及驗收證據參照。

限制：NASA 工程指引不是 AI 提示詞，也不應將航太工程流程不加區分地強制套用於所有低風險任務。

## 4. PEP 0.1.0 的初步差異定位

PEP 目前嘗試把以下部分放進同一個通用執行流程：

1. 原始意圖與資訊來源區分；
2. 未知必要要求的主動發現；
3. 要求必要性、適用性及範圍邊界；
4. AI 執行環境、預期目標環境及實際交付環境分離；
5. 人類意圖決策、AI 技術決策及授權邊界；
6. 要求來源、決策、實作、整合、測試與驗收證據追溯；
7. 限定範圍的完成宣告與停止條件；
8. 將提示詞自身放入基線／完整／精簡對照試驗。

在本輪已查閱的代表性文件中，沒有找到一份可直接確認與上述八點全部相同、且跨領域通用的單一提示詞執行包。

但這不能推導出「世界上幾乎沒有人做過」或「PEP 是獨創」。本輪屬定向探索性搜尋，並非系統性文獻回顧；未全面搜尋 GitHub、各種 Prompt Marketplace、私有企業 Agent playbooks、學術資料庫及非英文社群，也未逐一執行候選方案做行為比較。

## 5. 目前最重要的判斷

- 一般提示詞很多，不等於完成性判定框架很多。
- Agent 工作流與規格驅動開發已相當成熟，PEP 不能宣稱發明「先規劃、再實作、最後驗證」。
- 需求澄清、軌跡評測、需求追溯及品質驗收都有成熟的相鄰領域。
- PEP 可能的研究貢獻是跨領域整合，以及把「未知缺失、必要性合法性、目標環境意圖、人機決策交接、證據限定的完成判定」作為同一個可測試介入工具。
- 目前這只是文件差異定位，不是新穎性證明，也不是有效性證明。

## 6. 對 PEP 的修訂建議

1. 不要把 PEP 宣稱為全新 Agent 工作流；應明確說明它是完成性判定導向的通用執行提示詞候選。
2. 研究並借鑑 Spec Kit 的分階段產物、澄清與收斂；借鑑 BMad 的獨立審查與回顧；借鑑 Promptfoo 的固定案例對照測試。
3. 吸收 OpenAI outcome-first 與 Anthropic simple-composable patterns 原則，避免主提示詞要求每個任務都輸出冗長八階段報告。
4. 將未知缺失發現、必要性分類及目標環境意圖列為 PEP 的核心待驗證增量，而不是既有流程已有的效果。
5. 以相同任務、相同模型／工具／預算，對照 baseline、Spec Kit／BMad（適用於軟體任務）、PEP full、PEP compact；不要只比較 baseline 與 PEP。
6. 以獨立評估者與客觀環境證據檢查結果，並同時測量範圍膨脹、錯誤要求、成本、延遲及使用者負擔。

## 7. 下一步研究缺口

- 擴大搜尋到其他 Prompt packs、Agent playbooks、需求工程助理及通用任務完成框架。
- 對 Spec Kit、BMad、AGENTS.md 及 PEP 做文件層級逐項對照，避免僅依行銷摘要分類。
- 取得各專案固定版本與完整工作流，記錄版本日期及可重現操作。
- 在計算機案例中建立跨方案共同測試任務；Spec Kit／BMad 作為軟體領域比較對照，另加入非軟體任務測試 PEP 的跨領域主張。
- 區分「功能在文件中出現」與「在實際執行中有效」，不能將文件覆蓋矩陣當成效能比較。

## 8. 參考來源

- GitHub Spec Kit: https://github.github.com/spec-kit/
- Spec Kit Agentic SDD: https://github.github.io/spec-kit/reference/agentic-sdd.html
- AGENTS.md: https://agents.md/
- Anthropic, Building Effective Agents: https://www.anthropic.com/engineering/building-effective-agents
- BMad Method: https://github.com/bmad-code-org/BMAD-METHOD
- Promptfoo: https://www.promptfoo.dev/
- OpenAI Prompt Engineering: https://developers.openai.com/api/docs/guides/prompt-engineering
- OpenAI Reasoning Best Practices: https://developers.openai.com/api/docs/guides/reasoning-best-practices
- ClarifyCodeBench: https://arxiv.org/abs/2607.00711
- SWE-RPG: https://arxiv.org/abs/2608.09072
- Anthropic, Demystifying Evals for AI Agents: https://www.anthropic.com/research/demystifying-evals-for-ai-agents
- NASA SWE-050: https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604503/SWE-050+-+Software+Requirements
- NASA SWE-051: https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604505/SWE-051+-+Software+Requirements+Analysis
