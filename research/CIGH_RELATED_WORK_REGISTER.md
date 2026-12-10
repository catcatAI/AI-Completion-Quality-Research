# CIGH-01 相關研究與外部證據登錄表

**檢索日期：** 2026-12-10  
**用途：** CIGH-01 的相關研究背景與反例檢查；不是 ACQJ 完成定義來源母體。  
**狀態：** 初步檢索批次，尚非系統性文獻回顧；未做雙人篩選或品質評估。

## 1. 已取得來源

### CIGH-LIT-001 — Empirical research on requirements quality: a systematic mapping study

- 作者：Lloyd Montgomery、Davide Fucci、Abir Bouraffa、Lisa Scholz、Walid Maalej 等。
- 出版：Requirements Engineering，2022，27:183–209。
- DOI：https://doi.org/10.1007/s00766-021-00367-z
- 原文：https://link.springer.com/article/10.1007/s00766-021-00367-z
- 研究方法／範圍：系統性映射研究；從六個學術資料庫檢索 6,905 篇，篩選 105 篇實證研究。
- 主要發現：需求品質研究常見屬性包括歧義、完整性、一致性與正確性；作者指出真正以證據定義或評估需求品質的研究相對少，且需求工件類型多樣性不足。
- 對 CIGH 的用途：支持把「要求是否完整、清楚、一致」視為成熟研究問題，而非只歸因於 AI；也提醒 CIGH 必須建立明確的需求單位與分類錨點。
- 限制：研究對象是需求品質研究，不直接評估 AI 是否恢復使用者未表達意圖，也不證明某種提示策略有效。

### CIGH-LIT-002 — A Unified Issue Resolution Benchmark for Requirement Clarification, Planning, and Code Generation for Coding Agents (SWE-RPG)

- 作者：Xin Zhou、Chun Yong Chong、Kisub Kim、Yun Peng、Rui Shu、Zihan Wu、Xu Han、Guowen Yuan、Zeyang Zhuang、Jounghoon Kim、Jeongjin Ju、Seongmin Ju、Taein Yoon、David Lo。
- 日期：2026-08-10，arXiv:2608.09072。
- 原文：https://arxiv.org/abs/2608.09072
- 基準資料：https://github.com/Xin-Zhou-smu/SWE-RPG-Bench
- 研究設計：163 個任務、31 個 Python／Java 儲存庫；包含 113 個 bug fix 與 50 個 feature addition；同時評估需求澄清、實作規劃與可執行 patch。
- 作者報告：受測 coding agents 平均 resolved rate 為 31.5%；依其階段診斷，隱含要求恢復被辨識為 24.5%–46.0% agent runs 的主要瓶頸之一。Clarification GT 平均每個任務包含 4.53 個隱含澄清點。研究團隊先訪談 10 位大型科技公司資深工程師建立六類需求澄清分類，再以 issue、base repository、merged PR、developer patch 與 tests 合成候選 GT；兩位作者獨立檢查每個澄清點與計畫的證據支持及一致性。
- 對 CIGH 的用途：直接支持把隱含要求恢復獨立於程式生成結果分析；也提供「需求理解—計畫—實作」分階段診斷的可比較設計。
- 限制：這是特定基準與任務集上的結果，不能外推成所有 AI、所有軟體任務的失敗率；任務的 ground truth 由研究者根據 repo、issue、merged PR、patch 與 tests 回溯重建，並非直接讀取真實使用者未公開的全部心理意圖。此作法有利於可驗證與重現，但也使成功實作與其衍生 GT 具有依賴關係；研究者以證據審查、避免 implementation detail leakage 及兩位作者獨立檢查降低風險。作者明列限制：樣本限 Python／Java 31 個 repo，無法評估人類互動回饋效果，GT 與軌跡標註依賴 LLM 輔助，未來仍需強化標註稽核及編碼者一致性。

### CIGH-LIT-003 — Don't Guess, Just Ask: Evaluating Interactive Requirement Clarification for Repository-Level Software Development (ReqClarifyBench)

- 作者：Mingyu Chen、Zhiqing Zhong、Manyi Wang、Linxi Liang、Rouyu Chen、Pinjia He。
- 日期：2026-10-09，arXiv:2610.13022。
- 原文：https://arxiv.org/abs/2610.13022
- 研究設計：341 個遊戲、miniapp 與 web 開發任務；每項包含模糊意圖、人類驗證的需求文件與程式評估素材；使用不同 persona 的 LLM user simulator 評估互動澄清。
- 作者報告：澄清效果較好不必然代表生成的需求文件品質較好；結果隨使用者 persona 有顯著差異；coding-agent harness 未比基礎模型進一步提升需求文件品質。
- 對 CIGH 的用途：提醒「有提問」不等於「問對問題」，「澄清互動有效」也不等於「最終規格完整正確」。因此須分開記錄澄清行為、使用者回答、規格品質與後續成果。
- 限制：使用模擬使用者與任務集；模擬 persona 不等同真實長期專案所有者，也未直接涵蓋多年專案脈絡與意圖演變。需檢查全文與資料集後才可細化評估。

### CIGH-LIT-004 — Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

- 作者：Thibaud Gloaguen、Niels Mündler、Mark Müller、Veselin Raychev、Martin Vechev。
- 日期：2026-02-12，arXiv:2602.11988。
- 原文：https://arxiv.org/abs/2602.11988
- 研究設計：比較沒有 context file、由模型生成 context file、開發者提交 context file 的 coding agent 任務；包含 SWE-bench 與 12 個較小型 repository 的 138 個任務。
- 作者報告：context file 相較完全不提供 context，在 SWE-bench 與 CTXbench 的成功率差異未達統計顯著；開發者撰寫的 context file 相較模型生成版本，在 CTXbench 的差異達統計顯著（p=0.038），但開發者 context 與無 context 的比較未達顯著（p=0.21）。Context file 增加步數與成本，研究報告成本平均增加約 20%–23%。模型生成 context 在多數設定下略降成功率。
- 對 CIGH 的用途：這是重要反例與邊界條件。不能假設「脈絡越多越好」或「把所有隱含期待寫進總提示」就能改善完成；脈絡必須相關、有效、去重且有優先級。CIGH 應研究脈絡的可用性、品質、選擇與檢索，而非只計算資訊量。
- 限制：結果依特定 benchmark、模型、agent 與 context file 構造；不能推論所有長期記憶或專案知識庫都降低成功率。統計上，context vs no-context 的成功率差異未達顯著；CTXbench 的 developer-written vs LLM-generated 差異達顯著（p=0.038），但 developer-written vs no-context 未達顯著（p=0.21）。論文目前聚焦 Python，作者指出模型對 Python 生態的參數化知識可能降低 context 的增益；當 context file 是唯一文件來源時，模型生成 context 的表現又有不同結果。因此應區分有無其他文件來源、context 類型與語言生態。

### CIGH-LIT-005 — How do requirements evolve over time? A case study investigating the role of context and experiences in the evolution of enterprise software requirements

- 作者：Stephan Schneider、Jan Wollersheim、Helmut Krcmar、Ali Sunyaev 等。
- 出版：Journal of Information Technology，33(2)，151–170；線上先行 2016，卷期 2018。
- DOI：https://doi.org/10.1057/s41265-016-0001-y
- 原文：https://link.springer.com/article/10.1057/s41265-016-0001-y
- 研究方法：單一組織的五年縱向探索性個案，追蹤企業軟體需求從採用決策、實作、使用到考慮退役的變化。
- 主要發現：需求會隨脈絡、經驗、組織因素與實際使用而演變；實施後的使用經驗會改變使用者理解及需求。
- 對 CIGH 的用途：支持將 Intent Evolution 獨立於早期 Expression Gap；不能把所有後續新增需求都判成初始溝通失敗。
- 限制：企業軟體組織案例，不是 AI coding agent 研究；只能提供需求演變機制背景。

### CIGH-LIT-006 — What stakeholders will or will not say: A theoretical and empirical study of topic importance in Requirements Engineering elicitation interviews

- 作者：Corentin Burnay、Ivan J. Jureta、Stéphane Faulkner。
- 出版：Information Systems，46，2014，61–81。
- DOI：https://doi.org/10.1016/j.is.2014.05.006
- 原文：https://www.sciencedirect.com/science/article/pii/S0306437914000908
- 研究設計：識別需求訪談中的 30 個主題，研究利害關係人是否會在訪談中自發提及重要主題，並提出 Elicitation Topic Map。
- 對 CIGH 的用途：支持「重要資訊不會必然由利害關係人主動說出」這一需求訪談問題；可用於設計澄清清單與主題覆蓋檢查。
- 限制：訪談情境與傳統需求工程，不直接證明 AI 能或不能自行推知未說出的意圖。



### CIGH-LIT-007 — Instructions Are Evidence, Not Objectives: Measuring Outcome Alignment of Agents (TiGanEval)

- 作者：Kaiming Liu、Yuxuan Liu、Jinrui Ju、Minyuan Ruan、Xuanyu Lei、Peng Li、Yang Liu。
- 日期：2026-10-13；arXiv:2610.17757（預印本，非已確認同儕審查版本）。
- 原文：https://arxiv.org/abs/2610.17757
- 核心概念：區分使用者陳述的 stated requirements、AI 從專案環境推得的 inferred requirements，以及任務實際要求的 true requirements。作者主張指令是關於目標的證據，而不是目標本身；Agent 應從程式碼、資料、紀錄及執行行為推斷必要要求。
- 初步真實軌跡研究：從 SWE-chat 隨機抽樣 100 段 user-agent trajectories，平均每段 17.11 個 user turns。作者報告 56% 初始指令不完整；在不完整軌跡的有用後續要求中，52.49% 可由此前軌跡（專案狀態、實作結果、錯誤或既有任務脈絡）合理推知。
- TiGanEval：64 個任務（40 軟體工程、24 研究），每項固定五個 true requirements，要求未明示的條件仍能從環境證據推知；同時設 partial instruction 與 full-information 對照。評估 12 個模型，部分指令條件下相對完整規格的成功表現有明顯下降。作者並指出部分失敗不是程式執行本身，而是未讀取決定性紀錄、未使用重播輸出的證據，或只修復被回報的個案而未掌握背後規則。
- 對 CIGH 的用途：直接支持將「使用者尚未知道／未表達的要求」與「AI 可從專案證據推知的要求」分開；提供一個重要的對照設計：同一任務的 partial instruction 與 full specification 配對，並以固定、可驗證的 true requirements 作分母。也支持把 context inspection/evidence use 從 interpretation 與 execution 中分開記錄。
- 限制：TiGanEval 的 true requirements 在任務開始前固定，且設計為可由環境證據推知；這不涵蓋所有真實專案中會隨使用經驗形成的 Intent Evolution。使用者由 GPT-5.6-Terra 模擬，作者承認模擬器未充分涵蓋真實使用者部分表達信念及逐步主動揭露需求。研究規模受成本限制；100 段 SWE-chat 初步軌跡是特定資料集樣本，不代表所有使用者或領域。其 benchmark 主要支持軟體工程與有限研究任務，不可直接外推至藝術創作或長期個人專案。
- 與 CIGH 的關係：高度相鄰但不等同。TiGanEval 專注於「可從環境驗證的 true requirements」；CIGH 仍需保留 R1–R5 公平分類、表達／脈絡／解釋／執行／驗收各層落差，以及需求後續形成或變更的時間性。

### CIGH-LIT-008 — Evaluating multi-LLM pipelines for early-stage software requirements elicitation

- 作者：Hayala Curto、Laura Semini、Humberto Torres Marques-Neto。
- 出版：Empirical Software Engineering；2026-11-03 線上公開，Volume 32、Article 63（2027 卷期）；DOI：https://doi.org/10.1007/s10664-026-10981-6
- 原文：https://link.springer.com/article/10.1007/s10664-026-10981-6
- 研究設計：以 Generate–Unify–Improve 多模型迭代流程，從非正式系統描述產生功能需求；實驗一將不同流程配置與四份公開 SRS ground truth 比較；實驗二加入義大利與巴西學術情境中的學生團隊及專業評估者，評估需求清晰度、用途、完整性及由需求生成的 prototype features。
- 正向證據：人類評估中，多模型流程產生的需求集合涵蓋多數學生團隊自行列出的需求；對學生未自行提出的 AI-only requirements，平均 64% 被評為合理且品質良好，約 92% 以上至少被評為合理（包含重複／有缺陷項目）。專業評估者亦認為較細緻的需求描述有助於減少歧義，並可作為後續 stakeholder 討論的起點。
- Prototype：研究將 AI 生成需求分多輪交給 Replit 實作，逐步整合 32 項功能，再由學生團隊評估。此證據顯示需求擴展可支持原型討論，但不能等同正式產品上線、長期使用或所有非功能需求達標。
- 對 CIGH 的用途：作為正向反例方向：AI 不只可能漏掉隱含要求，也可能補充人類初始訪談未提出、但經人類審查認為合理的候選要求。CIGH 因此不能只統計遺漏，還要記錄有效新增、無效擴張、重複及人類刪改。
- 限制：研究聚焦功能需求，非功能需求不在範圍；多模型配置同時包含模型數量與跨模型整合，無法獨立估計「模型多樣性」的因果效果。部分人類評估是探索性學術樣本；AI-only requirements 的合理性評估與 prototype 評估不等於真實客戶長期驗收。論文指出需更多消融、跨產業及專業利害關係人驗證。
- 方法提醒：自動語義相似度可能把 ground truth 未涵蓋但有價值的新要求算成 false positives；因此需求評估必須允許「合理新增要求」類別，不可把與既有清單不相似一律視為錯誤。



### CIGH-LIT-009 — From benchmarks to deployment: a comprehensive review of agentic AI evaluation

- 作者：Tanzila Kehkashan、Muhammad Abdullah、Ahmad Sami Al-Shamayleh、Nikola Ivković、Nor Azman Ismail、Sharifah Sakinah Syed Ahmad、Abdul Rehman 等。
- 出版：Artificial Intelligence Review，2026-04-24，Volume 59, Article 167。
- DOI／原文：https://doi.org/10.1007/s10462-026-11571-0
- 研究方法：系統性回顧；選取 15 個多步驟 Agent benchmark，依 2021–2025 發表、互動深度、社群採用與領域覆蓋等標準納入；由 89 篇符合資格的論文經品質評估後保留 52 篇支持分析。
- 主要發現：作者指出 benchmark 任務成功與實際部署可行性之間有落差。其 15 個 benchmark 分析中，0/15 將安全／資安納入正式評分，0/15 在主要評估協定納入成本效率，13/15 主要依賴二元成功指標；並指出測試通過不能充分代表維護性、資安、成本、規劃一致性及工作流程整合。
- 對 ACQJ/CIGH/CCSH 的用途：支持把「局部任務成功」「過程品質」「部署適用性」「端到端整合」「成本與安全」分層記錄；可用來檢查 benchmark 是否把完成定義縮減為可自動測試的部分。
- 限制：這是對特定 15 個 benchmark 的選擇性回顧，不代表所有 benchmark；作者的 benchmark 納入標準與評分框架本身仍可被檢驗。0/15 的數字只表示該回顧所選 benchmark 的主要評估協定未把相關維度納入正式評分，不代表 benchmark 完全沒有任何安全或成本測試。作者也指出環境非決定性、協定文件不足與高昂評估成本會影響重現性。

### CIGH-LIT-010 — Automated Software Requirements Elicitation: A Systematic Mapping Study

- 作者：Safaa Eltahier、Sumaia Mohammed Al-Ghuribi、Mawal A. Mohammed、Imtithal Saeed。
- 出版：Information，2026-08-13，17(8), 777。
- DOI／原文：https://doi.org/10.3390/info17080777
- 研究方法：依 PRISMA 2020 與系統性映射程序，從五個資料庫及補充追溯搜尋中整理 2021–2025 年 74 篇同儕審查研究；研究 protocol 預先登錄 OSF。
- 主要發現：74 篇均自動化需求相關資訊的識別；38 篇（51%）進一步結構化；17 篇（23%）做需求整合／去重／排序／追蹤；只有 6 篇（8%）把利害關係人驗證設計進流程。77% 使用自建或自行收集資料集，工業驗證僅 14%，非功能需求覆蓋亦偏斜。研究亦指出部分傳統微調 Transformer 在特定逐項任務仍可勝過大型生成模型，不能把「模型較大」直接等同「需求擷取較好」。
- 對 CIGH 的用途：提供需求從識別→結構化→整合→人類確認的階段漏斗；CIGH 應將「找出候選需求」與「形成經確認的規格」分開，並追蹤 AI 把多少分析工作真正完成、多少只是轉交人類。
- 限制：此研究的操作定義將需求 elicitation 限定於從文本來源識別／整理需求；排除主要目的為生成全新需求文字、分類既有清單或互動式對話的研究。因此不能把 8% 解讀為所有 AI 系統的人類確認率，也不能直接用來判斷 Agent 是否已完成實作。77% 自建資料集限制跨研究比較；工業驗證比例也依該研究的納入與編碼標準。

### CIGH-LIT-011 — Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild

- 作者：Yue Liu、Ratnadira Widyasari、Yanjie Zhao、Ivana Clairine Irsan、Junkai Chen、David Lo。
- 日期：2026-03-30 首次提交，2026-10-13 更新至 v3；arXiv:2603.28592（預印本）。
- 原文：https://arxiv.org/abs/2603.28592
- 研究方法：建立 302,600 筆經驗證的 AI-authored commits，來自 6,299 個 GitHub repositories、五種 AI coding assistants；比較 commit 前後靜態分析結果，追蹤所引入問題直到最新 repository revision。
- 作者報告：識別 484,366 個問題，其中 code smells 佔 89.3%；不同 assistant 的 7.5%–14.8% commits 至少引入一項問題；追蹤到的 AI 引入問題中，22.7% 在研究觀察到的最新版本仍存在。
- 對 ACQJ/CCSH 的用途：提供交付後的縱向品質證據；提醒「程式碼已合併／功能已通過」不能代表後續品質成本已消失。應追蹤缺陷是否修復、持續存在、被擴大或引發後續維護。
- 限制：靜態分析能辨識特定類型的 code smells、correctness 與 security signals，不能涵蓋所有功能、架構、可用性或使用者目的問題；AI commit 身分驗證及分析規則會影響資料集。22.7% 是該資料集已追蹤問題的存活比例，不是 AI 程式碼的整體失敗率，也不代表每項存活問題都造成使用者可見故障。預印本結果仍需獨立重現。

### CIGH-LIT-012 — Echoes of AI: Investigating the downstream effects of AI assistants on software maintainability

- 作者：Markus Borg、Dave Hewett、Nadim Hagatulah、Noric Couderc、Emma Söderberg、Donald Graham、Uttam Kini、Dave Farley 等。
- 出版：Empirical Software Engineering，2026-06-09，Volume 31, Article 161。
- DOI／原文：https://doi.org/10.1007/s10664-026-10889-1
- 研究方法：預先註冊的兩階段受控實驗，共 151 位參與者，95% 為專業開發者。第一階段有／無 AI 協助完成 Java web application 新功能；第二階段由不同開發者在沒有 AI 協助下修改前一階段的程式，並隨機分派。
- 主要發現：第一階段觀察到 AI 協助的中位完成時間降低 30.7%；但第二階段在後續修改完成時間與程式品質上，未發現顯著差異。研究未找到 AI 協作程式碼在其測試範圍內有系統性較差或較好的可維護性證據。
- 對 ACQJ/CCSH 的用途：重要反向／限制證據。不能因為 AI 產生程式碼就預設長期維護一定較差；完成性評估應以後續修改與實際品質測量，而不是來源標籤推論。
- 限制：受控實驗優先控制而非完全真實；只有短期觀察、個人開發者、特定 Java web application 任務，未研究團隊動態與資安，也未涵蓋大型系統架構或長期演進。尤其 Phase 2 僅 75 位參與者，作者的 power 分析顯示對中等效果 power 約 0.57、對小效果約 0.17，且未達原定樣本目標；因此「未達統計顯著」不能解讀為證明兩組完全相同。研究者指出資料收集於 2024 年末，結果不直接涵蓋當前自主 coding agents。

### CIGH-LIT-013 — Beyond Final Scores: A Systematic Evaluation of Agents for Long-Horizon AI Research and Development

- 作者：Yiwei Li、Wanli Yang、Hexiang Tan、Xiangzhou Huang、Zhengyu Chen、Ziran Li、Borun Chen、Shanglin Lei、Huaisheng Zhu、Hao Tian、Fei Sun、Xunliang Cai、Jingang Wang。
- 日期：2026-08-13；arXiv:2608.13417（預印本）。
- 原文：https://arxiv.org/abs/2608.13417
- 研究方法：評估七個前沿模型於 36 個長時程 AI 研究與開發任務；以 Solution Framing、Execution、Feedback Control 三類規則指標追蹤單次執行過程，並比較跨任務經驗重用。
- 主要發現：最終分數相近的 run 可能經歷不同的過程瓶頸；Agent 能提出與實作實用改進，但 run 間表現差異大，最佳成果多為既有技術的調整或組合，真正方法創新較少。經驗重用有時有幫助、有時誤導；harness 設計會影響穩定性。
- 對 ACQJ/CCSH 的用途：支持不能只保存最後產物或最終分數；應記錄每輪假設、實驗、結果、回饋使用、回退與經驗重用，並比較多次 run 的穩定性。
- 限制：36 個 AI R&D 任務與七個模型是特定研究範圍；規則指標依任務可觀察訊號設計，不等於一般人類研究品質或真實長期科研影響。預印本結果不可外推為所有長期 Agent 任務的能力結論。

## 2. 初步綜合：已知與未知



### 目前可支持的結論

1. 需求完整性、歧義與一致性是長期需求工程研究問題，並非 AI 出現後才有。
2. 新近 coding-agent benchmark 已把隱含要求恢復與需求澄清當作可獨立診斷的階段。
3. 澄清行為、需求文件品質與最終實作成功不是同一指標。
4. 專案脈絡可能幫助定位需求，也可能因過量、過期、互相衝突或不必要要求而增加負擔。
5. 長期專案需求會因實際使用與情境變化而演進，故必須採時間序列而非事後靜態清單。
6. 新近 outcome-alignment 研究區分 stated、inferred 與 true requirements，指出部分後續要求可由此前專案證據推知；但其 benchmark 將 true requirements 固定且限制為環境可推知。
7. 正向需求 elicitation 研究顯示，AI 可能提出人類初始訪談未提出、但經人類評估認為合理的候選需求；因此研究必須同時記錄有效新增、無效擴張、重複與人工刪改。

### 目前不能支持的結論

- 不能說所有 AI coding agents 都有固定比例的隱含要求失敗。
- 不能說把完整對話、README 或 AGENTS.md 全部塞給模型就會改善。
- 不能說使用者未明說的所有想法都是可推知需求。
- 不能說模擬使用者的澄清 benchmark 等同真實使用者長期合作。
- 不能把固定、可由環境證據推知的 benchmark requirements 等同真實長期專案中所有會形成或變更的意圖。
- 不能把 AI 提出但超出原始清單的要求自動判為有效；仍需檢查任務必要性、脈絡一致性與人類驗證。
- 不能以這些論文直接判定 Mainspace 或 Unified-AI-Project 的具體歷史事件；仍需回到該事件當時的資料。

## 3. 對 CIGH 方法的修訂建議

新增三個必要欄位／區分：

1. **脈絡品質與可用性：** 資訊是否存在、是否可存取、是否最新、是否互相一致、是否與任務相關；不可把「資料量」當成「有效脈絡」。
2. **澄清品質：** 不只記錄問了幾個問題，還要記錄問題是否觸及決策分歧、使用者回答是否被正確轉成規格、需求文件是否保留未決事項。
3. **資訊成本與副作用：** 記錄檢索時間、token／推理成本、干擾性上下文、錯誤依賴、過時規則及過度擴大任務範圍。

4. **要求來源與知識狀態：** 區分使用者已知但未表達、使用者當時未知但可由專案推知、當時不可推知、使用後才形成、AI 主動提出但未驗證、經人類確認的新要求。
5. **交付後觀察：** 預先設定追蹤期間，記錄後續缺陷、修補、擴充、回退、部署與實際使用；將功能正確性、維護性、資安、成本、整合與目的達成分開。

以上先列為方法補強候選，待案例試編碼後再決定是否升版 CIGH-01。

## 4. 下一輪檢索方向

- 追查 SWE-RPG 的 ground-truth 建立程序、完整分類、benchmark 任務資料與 evaluator。
- 追查 ReqClarifyBench 的 persona simulator、需求文件評分方式、任務與真實對話來源的界線。
- 追查 CTXbench 的分組結果、統計顯著性與 context file 中不必要要求的具體失敗案例。
- 蒐集長期軟體專案中「功能已交付但跨模組需求／使用者目的未達」的可追溯 Issue→PR→CI→release→後續缺陷鏈。
- 為 Mainspace 選取 3–5 個有完整歷史的任務事件，先做時間切片與 R1–R5 試編碼，不急著計算比率。


## 5. 本輪跨來源綜合（2026-12-10）

1. **需求辨識不等於需求確認。** CIGH-LIT-010 的 74 篇研究映射中，辨識、結構化、整合與利害關係人驗證的自動化深度逐步下降；這是該映射的研究樣本結果，不可外推為所有 Agent 的人類確認率。
2. **功能通過不等於部署適用。** CIGH-LIT-009 指出所選 benchmark 在正式評分中對安全、成本與維護性涵蓋不足；因此 ACQJ 應把功能、過程、部署、整合及實際使用分開。
3. **交付後品質必須實測，不能按 AI 標籤預判。** CIGH-LIT-011 提供大型真實 repo 的靜態分析問題存活訊號；CIGH-LIT-012 則在特定受控實驗中未發現後續維護顯著差異。兩者研究對象、方法與指標不同，不能合併成一個總體失敗率。
4. **最終分數不足以描述長時程任務。** CIGH-LIT-013 支持記錄 Solution Framing、Execution、Feedback Control 與 run 間穩定性。
5. **完成研究需加入交付後追蹤，但保持分軸。** 功能缺陷、維護性、資安、成本、整合與使用者目的偏離是不同現象；一個缺陷可能影響多軸，但不能未經分析就重複計數。
6. **需求流程與交付流程必須接起來。** 候選需求 → 結構化 → 去重／整合 → 利害關係人確認 → 實作 → 驗收 → 部署／使用 → 後續維護，任何一段中止都不能宣稱全流程已完成。

以上為研究綜合，不是 CIGH-01 正式升版；待 Mainspace 與外部事件試編碼後再評估。
