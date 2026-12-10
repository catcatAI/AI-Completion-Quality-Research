# ACQJ-R01：第一輪重新蒐集登錄表（探索性）

**標準版本：** ACQJ-STD-02 v0.2.0  
**檢索截止：** 2026-12-10  
**狀態：** 第一輪探索性重新蒐集已啟動；本表只登錄已取得可核對來源的候選，逐筆核對仍持續。  
**編碼者：** 單一研究者（ChatGPT 輔助檢索／摘要）；未經第二編碼者覆核。  
**外部審查：** 尚未取得獨立方法專家審查。  
**注意：** 來源數不等於獨立定義數；同一來源衍生頁面不重複計數。此表不提供跨領域排名或總分。

## 1. 本輪來源範圍與檢索紀錄

| 檢索批次 | 日期 | 平台 | 檢索式／入口 | 目的 | 結果處理 |
|---|---|---|---|---|---|
| R01-SW-01 | 2026-12-10 | Scrum Guides 官方站、Scrum.org | “Scrum Guide 2020 Definition of Done Increment” | 找原始 Scrum DoD 定義及官方解說 | 原始 Scrum Guide 為主；Scrum.org 解說列衍生來源 |
| R01-SE-01 | 2026-12-10 | NASA 官方網站 | “NASA Systems Engineering Handbook verification validation acceptance criteria” | 區分規格符合、目的驗證、接受 | 納入 NASA SP-2016-6105 Rev2 |
| R01-PM-01 | 2026-12-10 | European Commission PM² 官方站 | “PM2 glossary acceptance criteria deliverables acceptance” | 專案交付物及正式接受 | 納入官方 glossary；另追 v3.1 artifacts |
| R01-SW-02 | 2026-12-10 | Atlassian 官方文件 | “Atlassian Definition of Done acceptance criteria” | 操作性產品團隊指引 | 納入，但標示供應商二級解說，不視為正式標準 |
| R01-AI-01 | 2026-12-10 | SWE-bench 官方站／ICLR | “SWE-bench task resolution fail-to-pass tests benchmark” | AI 軟體工程任務的可執行成功判定 | 納入 benchmark 原始方法 |
| R01-AI-02 | 2026-12-10 | OSWorld 官方站／NeurIPS | “OSWorld benchmark task success execution evaluation scripts” | 桌面／GUI 任務端到端成功判定 | 納入 benchmark 原始方法；版本分開 |
| R01-AI-03 | 2026-12-10 | METR 官方站 | “METR task completion time horizon success probability task suite” | AI 長任務完成率及可靠度操作化 | 納入評估方法，不當作通用完成定義 |
| R01-AI-04 | 2026-12-10 | OpenAI 開發者文件 | “OpenAI evaluation best practices eval objective success criteria human feedback” | LLM 系統評估目標、指標、人工校準 | 納入評估方法指引；非通用完成定義 |

搜尋結果總數、初篩數與全文核對數：搜尋介面未提供一致可重現的總結果數，故記為「未取得」，不虛構數字。已取得並閱讀的來源記錄於下表。後續每輪將補充逐次查詢與排除紀錄。

## 2. 已取得來源與試編碼

### R01-001 — Scrum Guide 2020：Definition of Done

- 原始來源：https://scrumguides.org/scrum-guide.html
- PDF：https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf
- 發布者／作者：Ken Schwaber、Jeff Sutherland；Scrum Guide 官方網站。
- 版本／日期：2020 年 11 月；截至檢索日官方站仍列為目前版本。
- 來源屬性：一手、專業框架原始文件、規範性。
- 明示程度：EX。
- 規範功能：NOR。
- 操作程度：P+C；規定 Increment 必須符合 DoD、DoD 描述產品品質措施要求的 Increment 狀態，但具體品質條件由組織或 Scrum Team 定義。
- 適用對象：專案／產品開發流程、交付物／Increment。
- AI 關聯：未涉及；可供 AI 工作流程比較，但不可稱為 AI 專屬標準。
- 主要對象：定義／規準本身、交付物。
- 明示內容摘要：Increment 必須符合 Definition of Done 才可視為 Increment；DoD 是 Increment 符合產品品質措施時的正式狀態描述；若組織有標準，團隊至少遵守該標準，否則 Scrum Team 建立適合產品的 DoD。
- 外部任務必要條件覆蓋：UNK（沒有為特定產品建立獨立需求基準）。
- 初步缺失觀察：Scrum Guide 本身不替所有產品列出完整測試、資安、維運或使用者效益條件；這些需由產品／組織 DoD 補足。這是適用範圍與框架層級的限制，不直接等於框架缺陷。
- 注意：Scrum.org 的 DoD 網頁是解說，不與 Scrum Guide 原始文件重複計為獨立標準。

### R01-002 — NASA Systems Engineering Handbook, SP-2016-6105 Rev2

- 原始來源：https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf
- 發布者：NASA；封面標示 NASA SP-2016-6105 Rev2，取代 2007 Rev1。
- 版本／日期：Rev2；封面確認版本與替代關係。PDF 網頁路徑含 2023 上傳資訊，不把上傳日誤當出版日。
- 來源屬性：一手、政府機構系統工程手冊、規範／方法指引。
- 明示程度：EX。
- 規範功能：NOR+MIX（方法指引含應執行的程序與對程序的說明）。
- 操作程度：C+T；列出 test、analysis、inspection、demonstration 等驗證方式與流程產物。
- 適用對象：系統工程、產品／系統交付、整合、驗證與確認。
- AI 關聯：未涉及。
- 主要對象：交付物／產品、使用者／利害關係人目的、依規準執行的工作。
- 明示內容摘要：Verification 證明產品符合規格要求；Validation 證明產品在預定環境達成預期目的及利害關係人期待。兩者程序可能相似，但目標不同。產品驗證需有客觀符合證據；驗證／確認結果及差異處理需形成紀錄。
- 外部任務必要條件覆蓋：UNK（未指定單一任務與獨立 stakeholder baseline）。
- 初步缺失觀察：手冊提供工程流程，不是所有領域可直接套用的完成定義；任務專屬需求與利害關係人期待仍需另行建立。需再逐節擷取 5.3、5.4、驗收測試及需求驗證附錄，避免只用摘要代替全文。
- 關鍵區別：規格符合（verification）不能替代目的達成（validation）。

### R01-003 — PM² 官方方法與 Glossary

- 原始來源：https://pm2.europa.eu/pm2-methodologies/pm2-glossary_en
- 補充 artefacts：https://pm2.europa.eu/pm2-artefacts_en
- 發布者：European Commission, Directorate-General for Digital Services。
- 版本／日期：Glossary 網頁為持續維護頁；PM² Artefacts v3.1 EN 發布資訊為 2025-12-09，變更說明頁列 2026-03-09。須在取得 v3.1 原始 PDF／ZIP 後核實各 artefact 內容。
- 來源屬性：一手、公共機構方法論詞彙與範本。
- 明示程度：EX。
- 規範功能：NOR。
- 操作程度：C+T（接受條件、接受計畫、檢查表與正式簽核程序）。
- 適用對象：專案管理、交付物、專案成果接受與治理。
- AI 關聯：未涉及。
- 主要對象：交付物、工作流程、組織／接收方接受。
- 明示內容摘要：Acceptance 是交付物符合已定義接受條件後的批准／簽核；Acceptance Criteria 是最終交付物必須滿足的優先需求清單；Project Owner 負責接受；Glossary 亦區分 deliverable（可驗證輸出）與 outcome／value 的概念。
- 外部任務必要條件覆蓋：UNK（未指定特定專案需求基準）。
- 初步缺失觀察：交付物獲接受不自動證明預期效益已實現；專案後續效益與持續使用需其他評估。這是不同評估對象，不應混為同一完成狀態。

### R01-004 — Atlassian：Definition of Done 與 Acceptance Criteria

- 原始來源：https://www.atlassian.com/agile/project-management/definition-of-done
- 發布者：Atlassian。
- 版本／日期：持續更新網頁；本次存取 2026-12-10，頁面未見明確版本號。
- 來源屬性：供應商／產品文件與專業解說；二級方法指引，不是 Scrum Guide 原始規範。
- 明示程度：EX。
- 規範功能：NOR（建議性指引）。
- 操作程度：P+C；提供 DoD 與 Acceptance Criteria 的差異、具體與客戶導向的條件示例。
- 適用對象：敏捷軟體／產品團隊。
- AI 關聯：未涉及。
- 主要對象：定義／規準、交付物／產品、使用者需求。
- 明示內容摘要：DoD 是產品增量層級共享標準；Acceptance Criteria 是單一 user story／功能層級條件；兩者不可混為一談。建議條件具體、可測量、與客戶需求相關。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：供應商教學文章不能取代 Scrum Guide 或團隊實際規範；其建議需依情境審查。頁面是動態內容，後續需保存版本快照或存取日期。

### R01-005 — SWE-bench 原始 benchmark

- 原始來源：https://www.swebench.com/original
- 論文：https://proceedings.iclr.cc/paper_files/paper/2024/hash/edac78c3e300629acfe6cbe9ca88fb84-Abstract-Conference.html
- 作者：Carlos E. Jimenez、John Yang、Alexander Wettig、Shunyu Yao、Kexin Pei、Ofir Press、Karthik R. Narasimhan。
- 版本／日期：資料集原始工作 2023 發布；論文 ICLR 2024。
- 來源屬性：一手學術 benchmark／資料集方法。
- 明示程度：EX。
- 規範功能：DES（描述 benchmark 如何操作化任務成功，不是對所有軟體工作的規範）。
- 操作程度：C+T+E（任務、Docker 環境、Fail-to-Pass 測試及實際評估）。
- 適用對象：AI 軟體工程 Agent／程式修復任務。
- AI 關聯：AI 被測系統。
- 主要對象：AI 完成宣告、依規準執行的工作、程式交付物。
- 明示內容摘要：Agent 取得 GitHub Issue 描述並修改程式碼；以任務建構時指定的 Fail-to-Pass 測試作為主要成功訊號。原始資料由已合併 PR 與關聯 Issue 建構，測試在原始版本失敗、合併修正後通過。
- 外部任務必要條件覆蓋：僅限 benchmark 任務與測試所表示的問題；對真實使用者需求是否完整，UNK。
- 初步缺失觀察：測試通過只能支持指定測試所涵蓋的修復，不保證 Issue 所有隱含需求、未測路徑、維護性或使用者目的全部達成。任務選樣及測試品質決定可推論範圍。

### R01-006 — OSWorld v1 benchmark

- 原始來源：https://os-world.github.io/ （目前導向 OSWorld v1 官方頁）
- 論文：https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html
- 作者：Tianbao Xie 等；NeurIPS 2024 Datasets and Benchmarks Track。
- 版本／日期：論文 2024；官方頁於 2025-07-28 記錄 OSWorld-Verified 更新，2026-06-26 指向 OSWorld 2.0。不同版本不可合併成一筆成績。
- 來源屬性：一手學術 benchmark／執行環境與評估腳本。
- 明示程度：EX。
- 規範功能：DES。
- 操作程度：C+T+E；369 個桌面／網頁任務、初始環境設定、任務後處理及自訂執行評估腳本。
- 適用對象：AI 電腦使用 Agent、跨應用程式工作流程。
- AI 關聯：AI 被測系統。
- 主要對象：AI 完成宣告、工作流程結果、交付物／環境狀態。
- 明示內容摘要：任務源於真實電腦使用案例，使用可重現環境及執行式評估腳本；任務可涉及多個應用程式與檔案操作。
- 外部任務必要條件覆蓋：僅限該 benchmark 任務及其評分腳本；真實工作目的覆蓋 UNK。
- 初步缺失觀察：執行式評估可驗證指定狀態，但仍受任務集、環境設定、腳本及版本限制；不可把 benchmark 成功率當作普遍工作完成率。v1、Verified、2.0 必須分開。
 
### R01-007 — METR Task-Completion Time Horizons

- 原始來源：https://evals.alignment.org/time-horizons/
- 發布者：METR。
- 版本／日期：頁面標示最後更新 2026-09-08；Time Horizon 1.1 為頁面所示目前套件，但頁面已不再持續更新。
- 來源屬性：一手研究方法與公開測量結果。
- 明示程度：EX。
- 規範功能：DES。
- 操作程度：C+T+E；以人類專家完成時間為任務尺度，對 agent 多次測試成功／失敗，擬合成功機率與任務時間的 logistic curve，估計 50%／80% time horizon。
- 適用對象：前沿 AI Agent 長任務能力；任務主要涵蓋軟體工程、機器學習與資安。
- AI 關聯：AI 被測系統。
- 主要對象：AI 完成宣告、任務結果與可靠度。
- 明示內容摘要：time horizon 是 agent 在特定成功機率門檻下可完成的人類專家工時任務長度，不等於 agent 可連續自主運作的時間，也不保證任意同時長任務成功。
- 外部任務必要條件覆蓋：UNK（任務集為研究選定分布，非所有工作母體）。
- 初步缺失觀察：結果受任務分布、成功門檻、人類工時估計、重複次數與工具 scaffold 影響；不能將單一 horizon 當作通用完成標準。

### R01-008 — OpenAI Evaluation Best Practices

- 原始來源：https://developers.openai.com/api/docs/guides/evaluation-best-practices
- 發布者：OpenAI Developer Documentation。
- 版本／日期：持續更新文件；本次存取 2026-12-10。
- 來源屬性：一手供應商技術指引；不是獨立標準或學術驗證。
- 明示程度：EX。
- 規範功能：NOR（建議性流程指引）。
- 操作程度：C+T；要求定義 eval objective／成功條件、資料集、指標、比較及持續評估，並建議人類回饋校準自動評分。
- 適用對象：LLM 應用與 AI 系統評估。
- AI 關聯：AI 被測系統與評估者。
- 主要對象：評估規準、AI 完成宣告、模型／應用表現。
- 明示內容摘要：評估需先明確目標與成功條件，建立符合任務分布的資料集與指標；避免只用通用指標或「看起來有效」的主觀印象；自動評分應與人類判斷校準。
- 外部任務必要條件覆蓋：UNK（文件提供評估方法，不替個別應用建立需求基準）。
- 初步缺失觀察：供應商文件提供的是評估設計建議，不是跨領域完成定義；仍須由應用任務建立具體成功條件與外部效度證據。

## 3. 第一輪初步發現（僅限上述八筆來源）

1. 「完成」至少有不同層次：產品增量品質狀態（Scrum DoD）、規格符合（NASA verification）、預期目的達成（NASA validation）、交付物正式接受（PM²）、任務測試成功（SWE-bench／OSWorld）、AI 任務可靠度及時間尺度（METR）、評估流程是否設計妥當（OpenAI eval guidance）。
2. 這些不是互斥的定義類型；它們對應不同對象、尺度及判定責任，不能直接放到同一排名。
3. 最明顯的潛在缺口是「局部可測條件」與「整體目的」之間的連結：測試或接受程序可能只涵蓋被明確列出的要求；外部目的是否涵蓋仍需獨立證據。
4. 來源文件未說明的面向目前只標 OMI／UNK，不能推論其實務不存在。
5. 供應商文件、學術 benchmark、正式框架原文分屬不同來源層級，不能因內容相似而當作等權的獨立定義。

## 4. 本輪尚未完成／下一輪

- 逐節擷取 NASA Handbook 的 product verification、validation、acceptance testing、requirements validation matrix；目前是首輪定位與摘要，不代表全文逐條抽取完成。
- 下載並核對 PM² v3.1 原始 artefacts 及 Deliverables Acceptance Plan。
- 取得 Scrum Guide 官方繁中譯本，逐條核對術語翻譯；英文原文仍為主來源。
- 追查 SWE-bench Verified 與 OSWorld-Verified 的版本更新、資料修訂及任務排除規則。
- 擴展 UX／交互、美術／設計、研究／實驗、維運／服務及個人情境來源；不能因目前軟體／AI 來源較多而讓整體研究偏向軟體。
- 尋找失敗、撤銷接受、回歸缺陷、任務重開與實際使用者目的未達案例。
- 建立第二編碼者或外部專家審查；未完成前維持單人探索性編碼。

## 5. 外部來源清單

1. Scrum Guide 2020 — https://scrumguides.org/scrum-guide.html
2. NASA Systems Engineering Handbook SP-2016-6105 Rev2 — https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf
3. PM² Glossary — https://pm2.europa.eu/pm2-methodologies/pm2-glossary_en
4. PM² Artefacts — https://pm2.europa.eu/pm2-artefacts_en
5. Atlassian DoD — https://www.atlassian.com/agile/project-management/definition-of-done
6. SWE-bench — https://www.swebench.com/original
7. OSWorld — https://os-world.github.io/
8. METR Time Horizons — https://evals.alignment.org/time-horizons/
9. OpenAI Evaluation Best Practices — https://developers.openai.com/api/docs/guides/evaluation-best-practices



## 2.2 第二批跨領域來源（R01-009 至 R01-017）

本批特別補足 UX／無障礙、設計流程、研究報告與資料管理、建築設計交付、服務維運。部分來源是相鄰規範或流程模型，不直接定義「整體任務完成」；仍登錄以避免把相鄰概念誤當成完成定義。

### R01-009 — ISO 9241-11:2018 Usability

- 原始來源：https://www.iso.org/standard/63500.html
- 發布者：International Organization for Standardization（ISO）。
- 版本／日期：ISO 9241-11:2018，第二版，2018-03；ISO 頁面表示 2023 review 後確認仍為現行版本。
- 來源屬性：一手國際標準；標準全文付費，現階段依官方摘要及可公開核對的標準詞彙頁定位，不宣稱已全文抽取。
- 明示程度：EX。
- 規範功能：NOR（概念與應用框架）。
- 操作程度：P+C；定義 usability 為指定使用者在指定使用情境中，以 effectiveness、efficiency、satisfaction 達成指定目標的程度；本標準本身不規定具體設計或評估程序。
- 適用對象：UX／人因／交互系統、產品、服務及部分建成環境。
- AI 關聯：未涉及。
- 主要對象：使用者／情境結果、交付物／產品。
- 外部任務必要條件覆蓋：UNK（需對指定使用者、目標與情境另立基準）。
- 初步缺失觀察：易用性不是畫面看起來簡單，而是特定使用者在特定情境達成指定目標的使用結果；時間／資源只是效率部分，不可單獨替代效果與滿意度。標準未提供所有產品共用的數值門檻。

### R01-010 — WCAG 2.2 Web Content Accessibility Guidelines

- 原始來源：https://www.w3.org/TR/WCAG22/
- 發布者：World Wide Web Consortium（W3C）。
- 版本／日期：W3C Recommendation，2024-12-12。
- 來源屬性：一手 W3C Recommendation；規範性、公開且版本固定。
- 明示程度：EX。
- 規範功能：NOR。
- 操作程度：C+T；成功準則為可測試陳述，符合等級須滿足該級及其下層級所有準則，並遵守整頁等適用條件。
- 適用對象：網頁內容可及性；包含桌機、筆電、資訊站與行動裝置等。
- AI 關聯：未涉及；可作為 AI 產出網頁的品質驗收規準之一。
- 主要對象：交付物／網頁內容、特定使用者群體的可及性。
- 外部任務必要條件覆蓋：UNK（WCAG 不代表所有 UX 需求；官方摘要明確指出並非涵蓋所有身心障礙者需求）。
- 初步缺失觀察：符合 WCAG 只支持指定範圍內的可及性符合，不等於完整 UX、任務有效性、效率、滿意度或商業目的達成。符合範圍須明確標示版本、等級、頁面及例外。

### R01-011 — Design Council Double Diamond

- 原始來源：https://www.designcouncil.org.uk/resources/the-double-diamond/
- 歷史說明：https://www.designcouncil.org.uk/resources/the-double-diamond/history-of-the-double-diamond/
- 發布者：UK Design Council。
- 版本／日期：框架於 2003 年發展；現行網站為持續維護說明。
- 來源屬性：專業設計機構的一手流程框架說明；不是法規或產品驗收標準。
- 明示程度：EX（流程階段與階段活動明示）；完成條件多為 IM／未形成統一硬門檻。
- 規範功能：NOR（設計流程建議）。
- 操作程度：P+C；Discover、Define、Develop、Deliver，包含研究使用者需求、定義挑戰、發展／測試／迭代方案、選擇可行方案並準備交付／推出。
- 適用對象：服務設計、產品設計、創新與設計流程。
- AI 關聯：未涉及。
- 主要對象：依流程執行的設計工作、設計方案／交付物、使用者需求。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：這是流程模型，不是「作品符合什麼品質就算完成」的統一規準；Deliver 的推出也不保證長期使用者或組織結果。不得把流程走完等同設計目的達成。

### R01-012 — RIBA Plan of Work 2020

- 原始來源：https://www.riba.org/work/insights-and-resources/riba-plan-of-work
- 發布者：Royal Institute of British Architects（RIBA）。
- 版本／日期：官方頁介紹 RIBA Plan of Work 2020；本次存取 2026-12-10。
- 來源屬性：專業機構方法框架與交付資訊指南。
- 明示程度：EX（八階段、stage outcomes、core tasks、information exchanges 明示）。
- 規範功能：NOR（建築專案工作流程指引）。
- 操作程度：C；需取得完整 Plan of Work Overview、各階段 outcome 與資訊交付矩陣，才能進一步編碼 T。
- 適用對象：建築專案簡報、設計、建造、營運。
- AI 關聯：未涉及。
- 主要對象：工作階段、建築設計／建造交付物、資訊交接。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：階段完成、階段成果、信息交接與建築投入使用是不同判定；須以專案任務及階段具體要求驗收。當前只取得官方摘要頁，列為候選，待取得完整原始文件。

### R01-013 — PRISMA 2020 Reporting Guideline

- 原始來源：https://www.prisma-statement.org/prisma-2020
- 論文：https://doi.org/10.1136/bmj.n71
- 作者：Page MJ、McKenzie JE、Bossuyt PM 等。
- 版本／日期：2021 年發表；官方網站提供 27-item checklist、expanded checklist、abstract checklist 及 flow diagrams。
- 來源屬性：一手學術報告指引。
- 明示程度：EX。
- 規範功能：NOR（報告完整性指引）。
- 操作程度：C+T（逐項清單與流程圖可執行檢查）。
- 適用對象：系統性文獻回顧與證據整合研究。
- AI 關聯：未涉及；可用於 AI 協助的研究報告。
- 主要對象：研究報告／研究產物、研究程序透明度。
- 外部任務必要條件覆蓋：UNK（PRISMA 是報告指引，不是研究真實性或結論正確性的完整驗收）。
- 初步缺失觀察：報告符合 PRISMA 不代表研究問題有價值、檢索無遺漏、納入研究無偏差或結論必然正確；它主要提高報告透明度與可檢查性。

### R01-014 — NIH Rigor and Reproducibility Guidance

- 原始來源：https://grants.nih.gov/policy-and-compliance/policy-topics/reproducibility/guidance
- 發布者：National Institutes of Health（NIH）。
- 版本／日期：官方持續維護指引；本次存取 2026-12-10。
- 來源屬性：政府科研資助機構指引與審查要求。
- 明示程度：EX。
- 規範功能：NOR。
- 操作程度：C+T（研究設計、前期研究嚴謹性、相關變項、資源驗證與審查考量；具體要求依申請類型）。
- 適用對象：NIH 資助研究及其科學審查，尤其生物醫學研究。
- AI 關聯：未涉及。
- 主要對象：研究規準、研究執行與結果證據。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：研究程序嚴謹與可重現是知識可信度的重要條件，但研究完成不等於假設獲支持；負面或零結果也可能是有效研究結果。不能把「有顯著結果」當作唯一完成標準。

### R01-015 — FAIR Guiding Principles for Scientific Data Management and Stewardship

- 原始論文：https://pmc.ncbi.nlm.nih.gov/articles/PMC4792175/
- 作者：Wilkinson MD 等。
- 版本／日期：Scientific Data，2016。
- 來源屬性：一手學術原則論文。
- 明示程度：EX。
- 規範功能：NOR（研究資料管理原則）。
- 操作程度：C；Findable、Accessible、Interoperable、Reusable 四原則及子原則明確，但實際落地與評估仍需領域規準。
- 適用對象：科學研究資料、資料管理與再利用。
- AI 關聯：可涉及 AI 訓練／評估資料治理，但原則本身不專屬 AI。
- 主要對象：研究資料／資料管理成果。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：資料符合 FAIR 不等於研究已完成、分析正確或結論有效；它支持資料可發現、存取、互通及重用。資料可存取也不必然代表無限制公開，原則允許必要授權與身份驗證。

### R01-016 — ISO/IEC 25010:2023 Product Quality Model

- 原始來源：https://www.iso.org/standard/78176.html
- 發布者：ISO／IEC JTC 1/SC 7。
- 版本／日期：ISO/IEC 25010:2023，第二版，2023-11；取代已撤回的 2011 版。
- 來源屬性：一手國際標準；標準全文付費，現階段依官方摘要。
- 明示程度：EX。
- 規範功能：NOR（產品品質模型參考）。
- 操作程度：C；定義九項產品品質特性及子特性，作為需求規格、測量、評估、測試目標及接受條件的參考模型。
- 適用對象：ICT 與軟體產品／資訊系統。
- AI 關聯：未專屬 AI；可評估 AI 系統作為 ICT 產品時的產品品質。
- 主要對象：產品品質規準、交付物／產品。
- 外部任務必要條件覆蓋：UNK（品質模型不是特定產品的需求集合或完成狀態）。
- 初步缺失觀察：品質模型提供分類框架，但不會自動生成每個產品的必要品質門檻；必須依利益關係人、風險與使用情境指定量測與接受條件。2023 版不可與 2011 版無差別混用。

### R01-017 — Google SRE Error Budget Policy（示例政策）

- 原始來源：https://sre.google/workbook/error-budget-policy/
- 發布者／作者：Google SRE；頁面列示作者 Steven Thurgood，2018-02-19。
- 來源屬性：專業工程實務書籍中的示例政策，不是普遍服務標準。
- 明示程度：EX。
- 規範功能：DES+NOR（示例政策呈現可操作規則，並示範如何治理可靠度目標）。
- 操作程度：C+T（以 SLO 與 error budget 決定是否允許發布、何時暫停變更、何時進行事後檢討）。
- 適用對象：線上服務維運、可靠度工程、發布治理。
- AI 關聯：未涉及；可適用於 AI 服務營運，但不能直接推定為 AI Agent 完成標準。
- 主要對象：服務運行結果、組織維運決策與時間窗口。
- 外部任務必要條件覆蓋：UNK。
- 初步缺失觀察：達到 SLO 只表示指定時間窗與指標內的服務可靠度目標符合，不等於功能需求、使用者目的或全部服務品質已完成；錯誤預算耗盡可能觸發停止發布，表示「功能已交付」與「服務可持續運作」是不同狀態。

## 2.3 第二批來源的初步結構發現

- UX 的可用性定義明確依賴「指定使用者、指定目標、指定情境」，因此不能只以介面功能或平均操作時間判定。
- WCAG、PRISMA、FAIR 分別是可及性符合、研究報告完整性、研究資料管理原則；它們能補足特定品質面向，但都不是整體完成定義。
- Design Council 與 RIBA 顯示設計／建築工作有階段成果與交接要求，但流程到達末階段不等於使用目的或長期效益已達成。
- ISO/IEC 25010 提供產品品質分類，不替個別產品決定所有品質門檻；這再次顯示「品質模型」與「完成規準」不能混為一談。
- Google SRE 的 SLO／error budget 將服務可靠度放進時間窗口及治理決策；服務可靠度與功能交付、使用者目的屬不同判定對象。
- 本批仍未找到足以代表「個人藝術創作／美術作品完成」的高權威通用定義。這不能用軟體或設計流程標準代填，需另行找藝術家、委託契約、展覽／出版交付、保存修復等情境資料。



## 2.4 第三批：視覺藝術委託、設計交付與文化資產保存（R01-018 至 R01-020）

本批是對前兩輪「藝術／美術作品完成定義不足」的定向補查。重要界線：找到的主要是委託交付與保存修復規範，不能據此宣稱已找到藝術創作本體的普遍完成定義。

### R01-018 — DACS Commission Agreement Checklist

- 原始來源：https://www.dacs.org.uk/advice/articles/copyright-and-commissioned-works/commission-agreement-checklist
- 發布者：Design and Artists Copyright Society（DACS，英國藝術家與創作者著作權組織）。
- 版本／日期：持續維護網頁；本次存取 2026-12-10。
- 來源屬性：專業權益組織的一手實務指引；不是法律條文，也不是所有藝術家必須遵守的統一標準。
- 明示程度：EX。
- 規範功能：NOR（委託合約準備建議）。
- 操作程度：C；要求委託作品描述主題／目的、尺寸、媒材，並預先說明草稿與最終作品差異、修改次數、提交日期、接受／拒絕期限、修訂及付款關係、交付與運送責任。
- 適用對象：視覺藝術、創作者、藝術委託與商業交付。
- AI 關聯：未涉及。
- 主要對象：委託交付物、合約接受條件、創作者與委託者關係。
- 外部任務必要條件覆蓋：對某一委託案可由雙方合約建立；對自由創作或所有藝術作品 UNK。
- 初步缺失觀察：此來源顯示「完成」可由委託雙方預先約定的交付規格與接受流程決定；但不評判藝術作品在美學、原創性或文化價值上的普遍完成程度。合約接受與藝術價值判斷必須分開。

### R01-019 — AIGA Standard Form of Agreement for Design Services

- 原始來源：https://www.aiga.org/sites/default/files/2021-02/standard-form-of-agreement-for-design-services.pdf
- 補充版本線索：https://www.aiga.org/sites/default/files/2023-11/Standardformofagreement_2022update.pdf
- 發布者：AIGA（Professional Association for Design）。
- 版本／日期：可取得 PDF 顯示 Standard Form of Agreement；另有 2022 update 文件。需在後續核對兩版差異後確定本筆採用的現行版，不把 2021 PDF 與 2022 update 混為同一版本。
- 來源屬性：專業設計協會標準合約範本；非法律強制標準，且需依個案提案及條款模組組合。
- 明示程度：EX。
- 規範功能：NOR（合約條款範本）。
- 操作程度：C+T；定義 Deliverables、Final Deliverables、Final Works，要求客戶在指定期限內書面批准或提出具體異議；設有 Testing and Acceptance 流程及未於期限提出異議時視為接受的條款（需以具體簽署合約版本為準）。
- 適用對象：平面、互動、環境、動態等設計服務及委託交付。
- AI 關聯：未涉及。
- 主要對象：服務交付物、合約接受、智慧財產權與責任邊界。
- 外部任務必要條件覆蓋：對單一專案需由 Proposal／合約建立；對設計本身品質 UNK。
- 初步缺失觀察：交付物的「被接受」可能依合約期限與異議程序成立，不必然代表沒有瑕疵或達成所有終端使用者目標。設計成果的接受、作品權利移轉、最終使用效果是不同狀態。

### R01-020 — American Institute for Conservation Code of Ethics and Guidelines for Practice

- 原始來源：https://www.culturalheritage.org/conservation-at-work/uphold-professional-standards/code
- 發布者：American Institute for Conservation（AIC）。
- 版本／日期：網頁標示現行 Code and Guidelines 原文修訂於 1994；頁面於 2026-12-10 表示會員正在考慮更新，預計 2026 年 12 月中提出修訂、2027 年 5 月投票。需保留目前版本與修訂提案狀態，不預先當成已通過。
- 來源屬性：專業組織倫理守則與實務指引。
- 明示程度：EX。
- 規範功能：NOR。
- 操作程度：C；明確要求保存文化財產、依物件特性選擇適當處理、考量未來檢查與功能、記錄檢查／研究／處理過程，並提供後續照護建議。
- 適用對象：文化資產、藝術品、歷史／科學／社會意義物件的保存與修復專業。
- AI 關聯：未涉及。
- 主要對象：保存修復工作、文化資產狀態、專業紀錄與後續維護。
- 外部任務必要條件覆蓋：依特定物件、保存目標與委託情境建立；普遍藝術創作 UNK。
- 初步缺失觀察：保存修復的完成不必然是「改動越多越好」；在不介入更能保護物件時，可能建議不處理。完成條件包括適切性、風險、可逆性／可檢查性與永久紀錄，而不只是表面恢復。這是文化資產保存規範，不可外推成所有藝術創作規則。

## 2.5 藝術／美術領域的暫時結論與缺口

目前可核對的資料支持三種不同情境：
1. **委託作品交付完成：** 依委託內容、尺寸／媒材、提交、修訂、接受期限、付款與交付責任判定（DACS）。
2. **設計服務交付完成：** 依提案、具體交付物、測試、客戶批准／異議程序與合約條款判定（AIGA）。
3. **文化資產保存修復工作完成：** 依保存目的、處理適切性、風險、紀錄與後續照護判定（AIC）。

仍未建立：
- 自由藝術創作何時算「完成」；
- 藝術家自我判定、策展／評審判定、委託方接受、觀眾理解與文化價值之間的關係；
- 草稿、概念稿、展覽版、出版版、商品化版及永久保存版的完成標準差異；
- 作品的「未完成」是否有意圖，及開放式／持續演化作品如何判定；
- 美學品質、原創性、技術完成度與交付完成的不同判定者及證據。

因此本輪不得宣稱已找到藝術創作的通用完成定義。下一步應以具體藝術情境為單位，蒐集藝術家陳述、委託契約、展覽／競賽徵件規則、出版規格與保存修復案例，並保持多軸分類。


## 6. 檢索式補充紀錄（保留原始查詢文字）

以下為本次實際送出的搜尋查詢文字；同一批多條查詢在同一搜尋批次執行。搜尋服務未提供可一致核驗的完整命中總數，因此不填造結果數。查詢結果僅作來源發現入口，納入前已優先開啟官方／原始頁面核對。

### 6.1 第一批（2026-12-10）
- official Scrum Guide 2020 Definition of Done commitment Increment quality criteria
- NASA Systems Engineering Handbook verification validation acceptance requirements official PDF
- Atlassian definition of done acceptance criteria official documentation
- European Commission PM2 methodology project management guide deliverables acceptance criteria official
- AI agent task completion evaluation benchmark official SWE-bench Verified METR task horizon OpenAI evals

### 6.2 AI Agent 評估補查（2026-12-10）
- SWE-bench paper task success issue resolution tests benchmark definition official paper
- WebArena benchmark task success criteria website agent paper official
- OSWorld benchmark task completion success criteria computer use agent paper official
- METR time horizon task completion definition evaluation tasks official
- AI agent benchmark completion criteria success state verifiable environment official paper 2024 2025

### 6.3 UX／研究／維運補查（2026-12-10）
- site:iso.org ISO 9241-11 usability effectiveness efficiency satisfaction context of use
- site:w3.org WCAG 2.2 conformance requirements success criteria official
- PRISMA 2020 statement checklist official reporting guideline complete report systematic reviews
- FAIR principles research data findable accessible interoperable reusable original paper
- SRE service level objectives error budget incident resolution definition service reliability official Google
- ITIL incident management restore normal service operation definition official AXELOS
- design project acceptance criteria design deliverables quality standard official design council double diamond evaluate
- design process evaluation criteria deliverable approval design quality criteria professional standard design council
- ISO 9001 design and development verification validation review outputs requirements official
- research reporting guidelines complete reporting reproducibility NIH rigor transparency official
- RIBA Plan of Work 2020 stage outcomes information deliverables stage completion official
- Design Council Double Diamond discover define develop deliver deliverables official
- ISO 9241-11:2018 usability effectiveness efficiency satisfaction context of use ISO official
- ISO 25010 product quality model functional suitability reliability usability security maintainability portability official ISO

### 6.4 藝術／美術定向補查（2026-12-10）
- American Institute for Conservation Code of Ethics Standards of Practice conservation treatment documentation completion treatment record
- AIGA standard form agreement design services client approval final deliverables revisions acceptance
- artist commission agreement final artwork acceptance deliverables professional association visual arts
- museum conservation treatment completion criteria documentation standards official
- National Endowment for the Arts grant final report project completion deliverables closeout

### 6.5 搜尋限制
- 搜尋引擎命中不等於來源納入；未開啟原始文件者不視為已核對。
- 搜尋服務沒有提供一致的可重現命中總數，本輪只報實際取得並登錄的來源，不報虛構的「搜尋 N 筆」或「篩選率」。
- 有些查詢未直接產生可用來源（例如 ITIL incident、NEA final report）；這些仍保留在檢索紀錄，後續可換官方來源庫再查，不將未命中當成不存在。
- 來源框架仍是探索性公開來源，不是有完整母體清單的系統性抽樣；本輪不得宣稱全球窮盡或代表性。
