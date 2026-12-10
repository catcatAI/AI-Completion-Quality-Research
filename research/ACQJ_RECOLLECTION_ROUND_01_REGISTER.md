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

