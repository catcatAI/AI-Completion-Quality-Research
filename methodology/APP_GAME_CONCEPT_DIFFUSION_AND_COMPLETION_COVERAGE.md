# AI「應用／應用程序／遊戲」概念擴散與成果覆蓋研究（ACQJ-APP-01）

**狀態：** 探索性研究設計與首輪外部證據；未完成語料統計、代表性抽樣或因果驗證。  
**日期：** 2026-12-10

## 1. 研究問題

使用者提出：AI 是否把「應用程序」「應用」「遊戲」等概念廣泛擴散到不同任務與產物，卻在實作時偏重程式碼，忽略 UI、交互與完整使用流程？這些詞彙／概念的擴散面，或許能提供部分答案。

本研究不把「token」狹義理解為 tokenizer 切分出的單一 token ID。此處先將它作為**語義詞項／概念標籤**使用；真正的 tokenizer token 統計另列為可選技術分析，不能把字詞出現次數與模型內部 token 頻率混為一談。

核心問題：
- APP-RQ1：應用／應用程序／遊戲等概念出現在哪些任務類型、領域、輸入形式、產物與工作流程階段？
- APP-RQ2：概念擴散的廣度是否伴隨 UI、交互、狀態管理、可用性與端到端驗收的相應覆蓋？
- APP-RQ3：基準與產品宣傳所稱的「生成應用／遊戲」，實際驗收的是程式碼、可執行產物、互動流程、使用者任務，還是整體產品？
- APP-RQ4：AI 產物是否出現「名稱／描述上是完整應用，但交付證據只支持局部程式碼或靜態畫面」的落差？
- APP-RQ5：這種落差是否隨任務複雜度、模型／Agent、工具、提示完整度、視覺輸入與驗收方式改變？

## 2. 概念邊界：五種「擴散」

不得只用單一詞頻代替擴散。至少分開記錄：

1. **詞彙擴散（Lexical diffusion）**：application、app、software、website、game、mini-game、tool、dashboard 等詞項在文件、提示、基準任務與產品描述中的出現分布。
2. **語義擴散（Semantic diffusion）**：同一詞在不同上下文指向的對象，例如應用程式、手機 App、Web App、應用場景、軟體套件或泛稱用途。
3. **任務擴散（Task diffusion）**：概念涵蓋靜態頁面、前端元件、完整網站、資料工具、交易流程、管理後台、遊戲 UI、遊戲邏輯、2D／3D 資產與多模組系統等任務的程度。
4. **產物擴散（Artifact diffusion）**：輸出是程式碼片段、單頁畫面、可執行元件、多頁應用、全端系統、可玩遊戲、可部署服務，還是持續運作的產品。
5. **驗收擴散（Evaluation diffusion）**：評估是否涵蓋語法／單元測試、畫面、互動、導航、跨頁狀態、可用性、需求符合、部署、真實使用及交付後維護。

另記錄**工作流程擴散**：需求辨識→設計→程式碼生成→執行→互動測試→修正→部署→使用→維護。某詞出現在需求或輸出標題，不代表全流程均有覆蓋。

## 3. 首輪外部證據

### APP-E01 — FrontendBench（2025）

Zhu et al., *FrontendBench: A Benchmark for Evaluating LLMs on Front-End Development via Automatic Evaluation*, arXiv:2506.13832，2025-06-16。

- 148 組 prompt-test cases。
- 任務分類包含 demonstrations、tools、mini-games、webpages、data visualizations。
- 難度分布：靜態頁 9、動態效果 18、基本互動 90、複雜互動 22、複雜頁面與複雜互動 9。
- 使用 Puppeteer 模擬點擊／捲動並檢查頁面狀態；每一題需所有測試通過才記為成功。
- 作者指出一般程式基準可能缺少使用者互動建模與端到端驗證。

研究意義：同一個「前端開發」標籤下，任務已跨越靜態畫面、工具、迷你遊戲及互動功能；若只按程式碼類型統計，會漏掉任務實際要求的交互層。

限制：148 題是該基準的設計樣本，不是所有 AI 應用任務的自然分布；部分 HTML 輸出及 DOM 測試設定也不能代表原生桌面／手機應用。

來源：https://arxiv.org/abs/2506.13832

### APP-E02 — GameDevBench（ICML 2026）

Chi et al., *GameDevBench: Evaluating Agentic Capabilities Through Game Development*，333 個 Godot 4.4.1 遊戲開發任務。

- 任務分成 2D Graphics & Animation（33.3%）、3D Graphics & Animation（26.7%）、User Interface（20.1%）、Gameplay Logic（19.8%）。
- 參考解平均修改 4.7 個檔案、114 行程式碼、3.2 種檔案類型。
- 正式 PMLR 論文摘要報告最佳 Agent／方法解決 53.8% 任務（先前草稿中的 63.7% 為錯誤數字，已更正）；遊戲玩法導向任務平均成功率 51.4%，2D 圖形任務 33.0%。
- 加入視覺回饋後，GPT-5.4 的結果由 41.1% 提升至 52.0%。

研究意義：遊戲開發不是「程式碼」單一任務，而是程式邏輯、UI、圖形、動畫、資產與場景理解的多模態整合。UI 是基準獨立分類的工作，不是可忽略的裝飾。

限制：任務來自教程衍生、限定 Godot 引擎與指定版本；任務分類比例只描述該資料集，不能推論一般遊戲開發工作量比例。UI 類別比例也不等於 UI 品質已完整驗收。

來源：https://github.com/waynchi/gamedevbench

### APP-E03 — Vision2Web（2026）

*Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification*。

- 193 個任務、918 張原型圖、1,255 個測試案例、16 個子類別。
- 分層涵蓋靜態響應式網頁、互動式前端與需求驅動的全端系統。
- 輸入可包含 UI 原型圖、需求描述與開發資產；輸出需為可執行網站。
- 評估結合 workflow-driven GUI testing 與 VLM 視覺判斷，並分列視覺分數與功能分數。

研究意義：從單張畫面生成到多頁互動與全端系統，能被放在同一個階層式任務空間觀察；畫面相似與功能成功是不同維度。

限制：資料集網站與排行榜會更新；目前資料集任務數不能作為整個網站生成市場的任務比例。需再核對論文、資料集版本與完整類別表後才可做細分類。

來源：https://vision2web-bench.github.io/

### APP-E04 — UI2App（2026）

Chen et al., *UI2App: Benchmarking Visual Interaction Inference in Executable Web Application Generation*，arXiv:2607.06306。

- 327 張截圖，分成 45 組具狀態關聯的多路由應用；每個任務只提供截圖，不提供互動說明或動作軌跡。
- 評估可執行性、導航可達性、視覺保真度與交互推斷。
- 論文報告視覺保真度領先模型的交互分數僅 7.5，排名第四，落後交互領先者 5.2 倍；半數受測模型在高複雜度跨頁狀態維度得分為零。
- 研究者指出靜態畫面無法充分提供跨頁狀態同步等行為規格，必須從多張畫面推斷。

研究意義：直接支持「UI 看起來完成」與「交互行為完成」可能分離；也說明使用者只給畫面時，需求推斷本身就是任務難點。

限制：這是截圖推斷的特定任務，不代表一般有完整文字規格的應用開發；模型數與應用類別有限。不得把 7.5 分或零分外推成全體 AI UI 失敗率。

來源：https://arxiv.org/abs/2607.06306

### APP-E05 — WebCraftBench（2026）

Liu et al., *WebCraftBench: Evaluating Web Application Generation from a Software Testing Perspective*，arXiv:2609.15387。

- 369 項真實使用者需求、5,088 個 acceptance criteria。
- 透過程式碼覆蓋引導 Agent 以模擬使用者互動探索應用，將互動軌跡轉為狀態轉移圖。
- 分別評估 visual aesthetics、usability、requirement alignment。
- 作者指出靜態基準可能把「程式碼中存在但執行時不可到達」的功能誤計為成功；互動探索也可能因探索不完整而漏掉功能。
- 17 個前沿 LLM 在三個維度呈現不同強項，沒有單一模型在所有維度領先；197 個已驗證評估 session 中，與人類偏好一致率為 85.3%。

研究意義：完整應用評估至少要檢查程式碼中的功能是否可由真實操作路徑觸及；視覺、可用性、需求符合應分開呈現。

限制：預印本及其內部 arena 樣本；85.3% 是特定偏好比較一致率，不是應用完成率或人類可用性成功率。

來源：https://arxiv.org/abs/2609.15387

### APP-E06 — FlowEval（2026）

Wu et al., *FlowEval: Reference-Based Evaluation of Generated User Interfaces*，Apple Machine Learning Research，2026-07。

- 將真實網站的導航軌跡與生成 UI 的操作軌跡比較，使用參考軌跡相似度方法評估真實交互流程。
- 小規模專家研究中，參考式指標與專家判斷呈高度相關。
- 研究指出人工專家可直接測試關鍵流程，但成本高；自動評估較可擴展，卻可能較不準確或不透明。

研究意義：UI 評估開始從靜態外觀擴展至實際導航流程。

限制：小規模專家研究；目前不能將其相關性結果視為所有 UI 任務皆成立。

來源：https://machinelearning.apple.com/research/floweval-ui-evaluation

## 4. 首輪觀察：擴散面與缺口

1. **概念範圍已跨越多種產品形態**：網頁、工具、資料視覺化、迷你遊戲、全端應用與完整遊戲引擎任務均有專門基準或分類。
2. **任務組成呈多模態**：程式碼之外，還包括視覺原型、圖片、動畫、場景、狀態與互動軌跡。
3. **驗收層正在擴張**：從程式碼／靜態截圖，逐步加入互動測試、導航可達性、狀態轉移、可用性及需求對齊。
4. **畫面與行為的分離有直接實證案例**：UI2App 的視覺／交互落差是明確例子；WebCraftBench 也指出源碼存在不代表 runtime 可觸及。
5. **遊戲基準使 UI 不再容易被藏在「程式碼」總類中**：GameDevBench 把 UI、Gameplay、圖形動畫拆成不同任務類別，揭示遊戲成果需要多種能力共同完成。
6. **但目前仍不能估計一般 AI 開發任務中 UI 被忽略的總體比例**：現有基準是研究者設計的任務集，且各自選擇不同任務分布。

## 5. 研究假設（未證實）

- APP-H1：以「應用／遊戲生成」描述的任務，實際要求往往跨越程式碼、UI、交互、狀態、資產與驗收，而非單一程式碼產出。
- APP-H2：只按程式碼／API／單元測試評估，可能低估應用與遊戲任務中 UI／交互的缺失。
- APP-H3：靜態視覺品質與交互完成度可能存在可測量的分離；視覺品質高不保證交互正確。
- APP-H4：任務標籤越接近「完整應用／遊戲」，若驗收仍只覆蓋局部程式碼，名稱與實際完成對象之間的落差越大。
- APP-H5：多輪、跨頁、跨模組、具狀態的應用／遊戲任務，較容易暴露整合與交互缺口；需控制任務複雜度後檢驗。
- APP-H6：加入真實操作軌跡、狀態轉移與使用者任務測試，可能比單純靜態畫面或源碼檢查更能發現未完成部分。

## 6. Token／語料分布的實證計畫

### 6.1 不可觀測邊界

一般外部研究者通常無法取得商業模型完整訓練語料及其精確 token 頻率。因此：
- 不聲稱已知模型內部「application」或「game」token 的訓練頻率。
- 不從模型生成詞彙反推其訓練資料頻率。
- 將公開文件、基準任務、產品提示詞、GitHub issue／PR、教學內容視為可觀測的外部使用語料代理。
- 若測 tokenizer，必須記錄 tokenizer 版本、字詞切分、語言與正規化方式；token ID 數量不能直接等同語義重要性。

### 6.2 建議語料分層

- C1：AI benchmark 任務說明與測試規格。
- C2：AI coding agent 的產品文件、使用者提示範例及官方展示。
- C3：公開 GitHub issue、PR、README 與實際應用專案。
- C4：教學／範例／課程／遊戲引擎文件。
- C5：使用者真實任務請求（需取得授權、去識別與隱私審查）。
- C6：模型輸出與修訂軌跡（需固定模型版本、提示、工具、任務與採樣方式）。

每一層要保留來源、日期、語言、抽樣方法、去重方法、文件長度、任務單位及排除理由。不能將文件數、詞頻、任務數與產品數互換。

### 6.3 詞項與同義／近義群

候選詞項需依語境編碼，不直接合併：
- 英文：application、app、software、program、web app、website、tool、dashboard、game、mini-game、interactive experience、prototype、product。
- 中文：應用程序、應用程式、應用、軟體、程式、網站、工具、儀表板、遊戲、迷你遊戲、互動體驗、原型、產品。
- 必須排除或另標：application of a method（方法應用）、application form（申請表）、game theory（賽局理論）、game plan（策略）、applicable（適用）等非軟體產物語義。

### 6.4 編碼單位

以一項任務／需求／案例為主要單位；文件與詞項頻率僅作輔助。每項任務至少記錄：
- 任務標籤及其原文上下文；
- 目標產物類型；
- 使用者角色與主要目標；
- UI 元素與頁面／場景；
- 交互事件、狀態變化、導航與跨頁／跨模組依賴；
- 資料／後端／外部服務整合；
- 視覺、可用性、無障礙與錯誤回饋；
- 測試類型及實際執行證據；
- 部署、真實使用及交付後追蹤；
- 未覆蓋項目與未知。

### 6.5 核心分布指標

不先做單一總分，分開報告：
- 詞項文件頻率與每千詞／每千 token 正規化頻率；
- 語義類別比例；
- 任務類型覆蓋廣度；
- 產物層級分布；
- UI／交互要求出現率；
- 具有可執行互動測試的任務比例；
- 視覺、交互、狀態、可用性、需求符合各自的驗收覆蓋；
- 完整端到端測試及真實使用追蹤比例；
- 詞項提及與實際驗收範圍之間的差距。

### 6.6 反例與替代解釋

- 有些任務明確是後端 API／函式庫，沒有 UI 是正確範圍，不是忽略。
- 有些產品由另一個團隊提供 UI，Agent 只負責服務層；需記錄系統邊界與責任分工。
- 有些原型刻意只驗證視覺或概念，不要求完整功能。
- 任務描述中的「app」可能只是泛稱，不足以推斷必須具備帳號、資料庫、登入或部署。
- UI 缺失可能來自需求未明示、上下文不可得、任務分工、工具限制或時間預算，不能一概歸因模型偏好。
- 交互測試未通過可能是 Agent 測試操作失敗，也可能是產物缺陷；需分離探索失敗與產品失敗。

## 7. 與 ACQJ／CCSH／CIGH 的關係

- **CIGH**：使用者說「做一個 App／遊戲」時，AI 是否取得並釐清真正的使用者、任務、頁面、流程、狀態與驗收要求？
- **CCSH**：成果實際覆蓋多少程式碼、畫面、交互、狀態、資產、整合與端到端流程？
- **ACQJ**：目前的證據是否足以宣告「應用／遊戲完成」？宣告的對象究竟是程式碼片段、原型、可執行應用、可玩遊戲，還是可部署產品？
- **GHACT**：真實開發紀錄中，AI 參與的需求→PR→測試→部署→使用鏈，是否暴露 UI／交互被忽略或由人類補完？

## 8. 首輪結論

目前證據支持：應用／遊戲概念在公開 AI 開發基準中已擴散到多種任務與產物類型；研究者亦已逐步將視覺、交互、狀態與使用者任務納入驗收。另一方面，UI2App 與 WebCraftBench 顯示靜態畫面或源碼層的成功信號不足以單獨證明交互完成。

目前不支持以下結論：
- AI 訓練語料中 app／game 的實際 token 頻率是多少；
- 一般 AI 開發任務有多少比例忽略 UI；
- 某模型必然偏好程式碼而非 UI；
- 所有「應用」任務都必須包含完整 UI、登入、資料庫或部署；
- 現有基準足以代表所有桌面、手機、Web、遊戲與企業系統。

**下一輪優先工作：** 建立一份跨基準任務分類矩陣，逐項抽取任務數、產物層級、UI／互動要求、測試方式及未覆蓋範圍；再以公開真實專案事件鏈對照基準資料，估計「標籤很廣、驗收很窄」是否普遍存在。


## 9. 第二輪：跨基準任務與驗收矩陣（2026-12-10）

### 9.1 基準對照矩陣

| Benchmark | Input / task framing | Output target | Main evaluation evidence | UI / interaction coverage | Main blind spots |
|---|---|---|---|---|---|
| FrontendBench | Text prompts; frontend tasks across five levels | Frontend code/components | Sandboxed execution and predefined Puppeteer tests | Basic elements through complex interactions | Not full product deployment, long-term operation or real-user outcomes |
| Vision2Web | UI prototypes; Level 2 adds text requirements; Level 3 adds PRD/assets | Responsive page → interactive multi-page frontend → full-stack website | GUI-agent workflow verification + VLM visual judge; visual and functional scores | Explicit multi-page navigation, functional workflows and backend/state requirements | Does not by itself establish production deployment, long-term reliability or user satisfaction |
| UI2App (paper v1) | State-coherent screenshot sets only; no text or behavior traces | Runnable multi-route web application | Executability, navigation reachability, visual fidelity, interaction inference | Inferred triggers, state transitions, resulting behavior; cross-route state | Screenshot evidence underdetermines intended behavior; inference is not the same as following a complete user specification |
| WebCraftBench | Real-world user requirements and acceptance criteria | Generated web application | Coverage-guided simulated user exploration; state-transition graph; visual aesthetics, usability, requirement alignment | Runtime interaction exploration, usability and requirement alignment | Exploration can still be incomplete; arena preference agreement is not universal user satisfaction or production reliability |
| FlowEval | Reference real websites and generated UI analogues | Generated UI supporting realistic flows | Similarity between navigation traces, e.g. dynamic time warping; small expert evaluation | Realistic navigation and interaction flow | Small-scale expert study; trace similarity does not fully represent diverse users, accessibility or all valid alternative workflows |
| GameDevBench | Godot game-development tasks derived from web/video tutorials; multimodal assets | Changes to a game project | Task resolution in game codebase/scene context; visual feedback variants | UI, gameplay, 2D/3D graphics and animation are separate task domains | Task-level success is not full game release, playtesting, balance, accessibility, player retention or post-release support |

### 9.2 What this matrix says — and does not say

1. Benchmarks do not share a common completion object. Some score components or frontends; others score runnable multi-route applications, inferred interactions, full-stack websites, or changes inside a game project.
2. "UI coverage" is not binary. A benchmark may render a screen but not test its controls; test controls but not cross-route state; test workflows but not user satisfaction; or test user-facing flows but not long-term maintenance.
3. Explicit-spec tasks and screenshot-inference tasks test different capabilities. A failure to infer an unstated interaction from screenshots should not automatically be coded as failure to implement a clearly specified interaction.
4. Runtime exploration introduces its own measurement risk. If the exploration agent fails to reach a function, that is not conclusive evidence that the generated app lacks the function. WebCraftBench explicitly separates exploration from scoring and uses coverage guidance to mitigate this issue.
5. Game-development task success is not the same as a finished game. Codebase changes may pass a task while broader player experience, balance, accessibility, content completeness, release readiness and support remain untested.

### 9.3 UI2App version / dataset discrepancy — important provenance correction

The UI2App arXiv paper record (2026-07-07) and its paper text describe **327 screenshots in 45 state-coherent sets**, six frontier VLMs, a visual-fidelity leader IIS score of 7.5, and a 5.2× gap to the IIS leader. The currently accessible project page describes a later/expanded presentation with **600 screenshots in 95 sets**, visual-fidelity leader IIS 8.1 and a 4.5× gap. Its project page also shows updated model demonstrations and corpus selection details.

These figures must not be combined as if they came from one unchanged benchmark snapshot. For this research register:
- Paper-v1 figures remain the paper-version record: 327 / 45 / 7.5 / 5.2×.
- Project-page figures are separately recorded as a later project-page snapshot: 600 / 95 / 8.1 / 4.5×.
- Exact release date, code commit, dataset revision and evaluation configuration for the expanded snapshot remain to be verified before treating it as a formal benchmark version.
- Do not silently overwrite the original paper statistics with live project-page statistics.

Sources:
- Paper: https://arxiv.org/abs/2607.06306
- Project page: https://chenmancm169.github.io/UI2App-ProjectPage/
- Dataset card: https://huggingface.co/datasets/UI2App/UI2App

### 9.4 Updated provisional findings

- The strongest direct evidence for a visual/interaction gap is not merely that some generated screens have defects; it is that benchmarks explicitly separate visual fidelity from interaction realization and show divergent model rankings / examples.
- The strongest evidence for a broadening evaluation scope is the progression from static rendering to interaction workflows, cross-route state, full-stack requirements and runtime exploration.
- The strongest caution is that a benchmark's success label only supports the benchmark's measured completion object. It cannot be silently promoted to "the application is complete" or "the game is ready for users".
- We still cannot estimate how frequently general-purpose AI coding sessions omit UI. Benchmarks are selected test distributions, not random samples of all AI-assisted development.

## 10. Next empirical task

Create task-level coding rows from publicly downloadable benchmark examples rather than relying only on abstracts:
- select a stratified sample from FrontendBench, Vision2Web, UI2App, WebCraftBench and GameDevBench;
- code each task for input specification, intended artifact, explicit/implicit UI, interaction triggers, state scope, integrations, test oracle, deployment/real-use evidence and declared success;
- keep "not required", "not tested", "not accessible", "failed" and "unknown" distinct;
- compare benchmark-defined success with the broader artifact implied by the task label;
- where possible, inspect actual generated artifacts and test workflows, not just paper summaries.

The purpose is to estimate the gap between task label breadth and evaluation coverage, not to claim that every task must implement a complete end-user product.
