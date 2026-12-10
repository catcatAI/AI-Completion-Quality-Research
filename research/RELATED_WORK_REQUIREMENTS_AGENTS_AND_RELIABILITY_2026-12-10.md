# 外部研究蒐集：需求發現、AI 開發代理、環境準備與評估者一致性

- 日期：2026-12-10
- 研究關聯：ACQJ、CIGH、CCET-01、TEIA、HADH、GHACT
- 狀態：首輪定向檢索與來源摘要；不是完整系統性回顧
- 證據限制：主要依公開論文頁面、摘要及可讀正文；未對所有研究下載資料並獨立重算

## 1. 研究目的

本文件整理與需求未被提出、理解、確認，AI 代理是否完成端到端軟體任務，執行環境是否被充分準備，以及評估者能否可靠判斷直接相關的公開研究。目的是校準本研究的概念邊界、尋找已有方法、識別尚未覆蓋的問題，而非證明本研究候選構念已成立。

## 2. 來源登錄

### LIT-01 — How do requirements evolve during elicitation? (2022)

- 作者：Alessio Ferrari、Paola Spoletini、Sourav Debnath
- 期刊：Requirements Engineering 27, 489–519
- DOI：https://doi.org/10.1007/s00766-022-00383-7
- 研究方法：30 位需求分析者訪談虛構客戶；再以 app store 相似產品搜尋擴充需求，對不同階段文件比較。
- 可支持的主張：需求文件會在訪談與後續產品探索中演化；新增內容不全都能直接追溯到最初客戶表述；分析者會參與需求共同形成。
- 不可支持的主張：不能據此推算一般 AI 的遺漏率，也不能把後續新增需求全部算成初始任務缺陷。
- 對本研究的用途：支持將原始明示、原始隱含候選、領域探索新增、產品範圍擴張及使用後新需求分開。

### LIT-02 — What stakeholders will or will not say (2014)

- 作者：Corentin Burnay、Ivan J. Jureta、Stéphane Faulkner
- 期刊：Information Systems 46, 61–81
- DOI：https://doi.org/10.1016/j.is.2014.05.006
- 研究焦點：需求訪談主題重要性、利害關係人是否自發提及主題，以及顯性／隱性主題圖。
- 可支持的主張：訪談中未被自發提及的主題，不應直接視為不重要；訪談設計需要考慮可能未被主動說出的議題。
- 限制：研究情境與方法不等於 AI 對話代理；不可直接外推模型行為。
- 對本研究的用途：支援 CCET 的「未提及不等於不必要」原則，以及檢查角度多樣化。

### LIT-03 — Automated Software Requirements Elicitation: A Systematic Mapping Study (2026)

- 作者：Safaa Eltahier、Sumaia Mohammed Al-Ghuribi、Mawal A. Mohammed、Imtithal Saeed
- 期刊：Information 17(8), 777；2026-08-13
- DOI：https://doi.org/10.3390/info17080777
- 範圍：74 篇 2021–2025 年同行評審研究；五個資料庫；PRISMA 2020 流程。
- 作者摘要報告：需求識別常見 F1 ≥0.8；51% 方法進一步結構化、23% 整合、8% 將利害關係人驗證納入流程；77% 使用自訂資料集、14% 有產業驗證。
- 重要範圍限制：作者對 automated elicitation 的操作定義聚焦從文本識別需求；需求生成、既有清單分類與互動式對話不在該 mapping 的範圍。不可把上述比例當成所有 AI 需求工程工具的總體比例。
- 對本研究的用途：區分候選需求識別、結構化、整合及利害關係人驗證；提醒「識別能力」不等於端到端需求確認能力。

### LIT-04 — SWE-RPG: A Unified Issue Resolution Benchmark for Requirement Clarification, Planning, and Code Generation (2026)

- 作者：Xin Zhou 等
- arXiv：https://arxiv.org/abs/2608.09072
- 日期：2026-08-10
- 範圍：163 個任務、31 個 Python／Java repository；113 bug fixes、50 feature additions；3 個 coding agents、6 個模型後端。
- 作者報告：此 benchmark 的平均 resolved rate 為 31.5%；隱含需求恢復錯誤占 agent runs 的 24.5%–46.0%。
- 方法貢獻：在最終 patch 執行評估外，加入經驗證的需求澄清及實作規劃參照，支援對完整軌跡作階段歸因。
- 限制：特定 repository 任務集、代理、模型及 benchmark 版本；數字不是一般 AI 任務完成率。arXiv 論文應標示其出版／審查狀態，不與同行評審期刊結果混為一談。
- 對本研究的用途：支持分開評估需求澄清、規劃、程式實作與最終產物；提供隱含要求恢復的比較方向。

### LIT-05 — SetupBench: Assessing Software Engineering Agents' Ability to Bootstrap Development Environments (2025)

- 作者：Avi Arora、Jinu Jang、Roshanak Zilouchian Moghaddam
- arXiv：https://arxiv.org/abs/2507.09063
- 日期：2025-07-11
- 範圍：93 個環境建立任務；七種語言生態、五種資料庫引擎、多服務設定；從空白 Linux sandbox 開始。
- 作者報告：環境建立任務存在低成功率，並指出工具安裝不完整、虛構限制及環境修改不持續等失敗。
- 限制：主要測試開發環境 bootstrap，不等於使用者目標平台意圖辨識，也不等於完整桌面應用部署驗收。
- 對本研究的用途：TEC 應獨立測量環境建立、依賴、持續性及驗證；不可將預先配置好的 benchmark 環境當作真實開發環境能力的充分代表。

### LIT-06 — NASA SWE-051 Software Requirements Analysis

- 來源：https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604505/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis
- 文件版本：NASA Software Engineering Handbook Ver B，頁面記載 2021-08-09 更新。
- 指引要求：需求分析需檢查安全關鍵性、正確性、一致性、清晰度、完整性、可追溯性、可行性、可驗證性及可維護性；同時檢查個別需求與整體集合，並記錄分析方法。
- 對本研究的用途：用作需求品質檢查維度的工程參照；不代表每種普通應用都必須採用航太等級流程。
- 限制：屬工程手冊指引，不是對 AI 行為的實證研究。

### LIT-07 — Inter-Coder Agreement in Qualitative Coding: Considerations for its Use (2024)

- 作者：Sean N. Halpin
- 期刊：American Journal of Qualitative Research 8(3), 23–43
- DOI：https://doi.org/10.29333/ajqr/14887
- 內容：討論 percent agreement、Holsti、Cohen's kappa、Krippendorff's alpha、Gwet's AC1/AC2、編碼手冊、雙重編碼樣本、門檻選擇、分歧處理及 audit trail。
- 對本研究的用途：CCET／TEIA／HADH 的試編碼需事前定義編碼單位、代碼、重複編碼比例、統計量及分歧裁決流程。
- 限制：一致性只表示評估者相符程度，不自動證明分類正確或構念有效；統計量需依資料型態、評估者數、缺失值及類別分布選擇。

### LIT-08 — Intercoder Reliability in Qualitative Research: Debates and Practical Guidelines (2020)

- DOI：https://doi.org/10.1177/1609406919899220
- 對本研究的用途：在試編碼前，先決定編碼單位、概念深度、評估者人數、雙重編碼比例、可靠性指標及可接受門檻；不能在看到結果後才挑選最有利的統計量。
- 限制：不同質性研究傳統對是否需要量化一致性存在方法論爭論；本研究應說明採用一致性測量的理由，不將其宣稱為所有質性研究的普遍要求。

### LIT-09 — Is a human in the loop all you need? (2026)

- 來源：https://pubmed.ncbi.nlm.nih.gov/43077888/
- 摘要描述：系統性回顧 99 項 AI 輔助決策研究，整理信任、監督、問責、決策權與責任分散。
- 對本研究的用途：提醒「有人類在流程中」不等於人類有實質控制；需測量人類是否能評估、介入、拒絕或覆寫。
- 限制：這是廣泛 AI 決策領域的回顧，不能直接證明軟體技術棧選擇中的特定交接效果；需進一步核對出版資訊及全文方法後再納入高等級證據。

## 3. 對現有研究框架的修正

### 3.1 需求來源與狀態要分離

不得只用「已知／未知」二分。至少分開：
- 原始文字明示；
- 由當時上下文支持的隱含候選；
- 由領域知識／產品探索提出的候選；
- 人類後續確認；
- 使用後才出現的新需求；
- 明確排除／不適用／爭議／尚不可判定。

### 3.2 需求工程流程要分階段驗收

識別候選項目不等於完成需求工程。逐項保留：
1. 候選發現；
2. 正規化及去重；
3. 適用性判斷；
4. 必要性及範圍判斷；
5. 利害關係人確認（適用時）；
6. 優先級與依賴；
7. 驗收條件；
8. 實作、整合及驗證。

### 3.3 評估者可靠性與判斷效度分開

- 先定義編碼單位及 codebook。
- 至少兩名評估者對預先抽取的一部分材料獨立編碼，且在獨立編碼前不得協商答案。
- 對名目類別可考慮 Cohen's kappa（兩位評估者）或 Krippendorff's alpha（依評估者數、尺度及缺失狀況選擇）；不能不看資料結構就固定使用某一統計量。
- 同時報告原始一致率、各類別混淆、未判定比例及分歧案例。
- 分歧裁決後保留原始判斷，不覆寫成表面一致。
- 一致性達標仍需外部專家、需求來源及實際使用情境檢查其判斷效度。

### 3.4 HADH 的心理狀態不可由對話沉默推斷

記錄「呈現位置、文字長度、是否明確標示待決、是否被開啟、是否回應」等可觀察事件；「注意、理解、能否決策」另用自述、回述或任務檢查等證據。沒有證據時標為 unknown，不用未回答直接斷言人的內在狀態。

### 3.5 預設方案與授權邊界

AI 對低風險、可逆、屬專業實作細節的選擇可採透明預設，但需記錄方案、理由、替代方案、可逆性及回復成本。凡改變人類目標、平台／部署方式、隱私、金錢、權限或不可逆資料操作的事項，不能僅以沉默視為授權。

## 4. 本輪結論與未解問題

目前外部證據支持以下較窄的結論：
- 需求會在探索與分析過程中演化，未主動提及不代表不重要。
- AI 需求識別與需求整合／利害關係人驗證是不同階段。
- Coding-agent 評估若只看最終 patch，難以定位需求澄清、規劃及實作各階段的錯誤。
- 開發環境建立本身是可獨立測試的能力。
- 需求分析需要檢查單項及整體集合；研究者需保存評估方法與追溯關係。
- 評估者一致性有多種測量方式，但一致不等於正確。

目前尚不能得出：
- AI 在一般軟體任務中有多少比例忽略 UI；
- AI 一般會有多少隱含需求遺漏；
- 長報告中的問題一定比獨立待決區塊更容易被忽略；
- 技術選項轉譯一定能提升決策成功率；
- TEIA／HADH 是獨立、完整且有效的構念。

## 5. 後續蒐集方向

1. 尋找 interactive requirements elicitation、Dialogue SWE-Bench、需求澄清與使用者驗證的實證研究。
2. 尋找 human-AI decision authority、automation bias、meaningful human control 及使用者理解測量的原始實驗。
3. 尋找軟體交付環境、production parity、部署驗收與 OS-native integration 的基準。
4. 對 SWE-RPG、SetupBench 及其他基準核對資料集、程式碼、版本、任務定義與成功判定，不把摘要數字直接合併。
5. 針對 CCET 的需求必要性判斷，建立獨立專家審查與多評估者試編碼方案。
