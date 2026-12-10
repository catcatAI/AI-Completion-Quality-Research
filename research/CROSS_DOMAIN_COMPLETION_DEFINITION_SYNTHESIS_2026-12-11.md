# ACQJ 跨領域完成定義第二輪蒐集與主線綜合分析

**日期：** 2026-12-11  
**狀態：** 探索性來源抽取與概念綜合；未完成系統性回顧、專家審查或跨領域效度驗證。

## 1. 本輪研究問題

第一輪來源已涵蓋 Scrum／NASA／PM²、文化資產保存、自由藝術、時間型與互動作品、研究透明／可重現及出版後更正。但來源仍有領域偏差，且容易把不同對象的「完成」當成互相競爭的定義。

本輪補查建築交付、教育學習成果、醫療療程及 AI 生命週期治理，檢查更根本的問題：

**不同來源說的「完成」是否其實在判定不同對象、不同階段、不同目的或不同時間尺度？**

## 2. 新增來源

### CON-001 — Western Australia Finance TG009: Commissioning and Handover

- 來源：Government of Western Australia, Department of Finance, Finance Technical Guideline TG009。
- 原文：https://www.wa.gov.au/system/files/2021-12/Commissioning%20and%20Handover.pdf
- 類型：政府建築工程技術指引，一手來源。
- 觀察：新政府建築需在 practical completion 前完成 commissioning；之後在 practical completion 至 final completion 之間持續 tuning。Commissioning 不只檢查設備是否安裝，還包含系統是否按設計意圖運作、操作維護文件是否完整、設施管理與維護人員是否受訓。缺陷責任期間需監測與調校，期末再檢查並更新報告。
- 完成對象：建築系統的安裝、運作、交接與後續調校。
- 證據：commissioning report、設備測試、O&M 文件、人員訓練、缺陷責任期間監測與調校紀錄。
- 限制：已讀取頁面未清楚顯示發布日期，不推定版本年份；調校深度依系統複雜度不同。
- 初步意義：可使用／交付、營運交接與最終完成是不同節點；交付也包含操作及維護知識轉移。

### EDU-001 — TEQSA: Course Design, Learning Outcomes and Assessment

- 來源：Tertiary Education Quality and Standards Agency, Guidance Note: Course Design。
- 原文：https://www.teqsa.gov.au/guides-resources/resources/guidance-notes/guidance-note-course-design-including-learning-outcomes-and-assessment
- 類型：高等教育監管機構官方指引；正式要求以 HES Framework 2021 為準。
- 觀察：課程完成前，所有指定學習成果均須被評量；評量方法須適合目的且有效；單元層級評量需能合理支持整體課程成果。指引指出，評量方法無效可能導致學生畢業卻未真正達成學習成果。
- 完成對象：學生是否達成課程／資格指定的學習成果，以及課程評量制度品質。
- 證據：課程規格、學習成果與教學／練習／評量對照、實際評量紀錄、moderation、peer review、benchmarking。
- 限制：指引版本紀錄為 1.0（2016）至 1.3（2017），適用背景為 HES Framework 2021；尚未調查機構實際遵循。
- 初步意義：完成教學活動、修完單元與達成學習成果不可互推；局部評量也不必然證明整體成果。

### MED-001 — WHO Global Breast Cancer Initiative: Treatment Completion

- 來源：World Health Organization, Global Breast Cancer Initiative Implementation Framework (2023)。
- 原文：https://www.iccp-portal.org/sites/default/files/resources/9789240065987-eng.pdf
- 類型：WHO 公共衛生計畫框架中的操作性定義。
- 觀察：治療完成是完成治療序列全部組成步驟，除非因醫療原因中斷；abandonment 是非醫療原因導致療程未完成。WHO 提醒 abandonment 可能由醫療系統障礙造成，不應簡化歸責病人，並要求追蹤原因以改善系統。
- 完成對象：患者依個別建議方案接受的治療序列，不是疾病是否治癒。
- 證據：治療方案、實際接受步驟、醫療原因中斷、未完成原因及追蹤資料。
- 限制：針對乳癌服務框架，不能直接套用所有疾病或治療方案。
- 初步意義：流程完成與治療結果不同；中斷原因及系統責任也屬完成判定脈絡。

### MED-002 — Ireland NCCP AML Patient Pathway V3: End of Treatment

- 來源：Ireland National Cancer Control Programme, NCCP National Haemato-oncology Adult Patient Pathway: AML, Version 3, 2026-02-27。
- 原文：https://assets.hse.ie/media/documents/NCCP_Haemato-oncology_AML_patient_pathway.pdf
- 類型：國家臨床路徑，一手機構文件。
- 觀察：End of treatment 是患者治療計畫結束或治療重大變更；正式檢視結果可能是 remission，也可能是反應不足而需改變治療。療程結束後仍需 follow-up、檢查、復發／毒性症狀諮詢及個別化照護計畫。
- 完成對象：目前治療計畫／階段結束及後續照護交接。
- 證據：治療計畫、正式臨床檢視、結果通知、follow-up plan。
- 限制：特定疾病路徑；未調查各醫療中心實際遵循率。
- 初步意義：停止或改變治療活動不等於治療目標已達成；「結束階段」本身也可能是重要交付。

### AI-001 — NIST AI RMF 1.0: AI Lifecycle（邊界參照）

- 來源：NIST, Artificial Intelligence Risk Management Framework 1.0, NIST AI 100-1, 2023-01。
- 原文：https://doi.org/10.6028/NIST.AI.100-1
- 類型：AI 風險管理框架，不是完成定義。
- 觀察：AI lifecycle 區分 Plan and Design、Collect and Process Data、Build and Use Model、Verify and Validate、Deploy and Use、Operate and Monitor、Use or be Impacted by。
- 完成對象：AI 系統生命週期與風險治理活動。
- 限制：不得把生命週期圖直接當作 AI 產品完成標準。
- 初步意義：模型驗證通過、部署、營運監測與受影響者結果不是同一狀態；此來源只作邊界參照。

## 3. 跨領域比較

| 領域／來源 | 主要完成對象 | 完成主張 | 重要後續狀態 |
|---|---|---|---|
| Scrum DoD | Product Increment | 達到當前產品品質標準 | 產品演進 |
| NASA V&V | 產品／系統 | 符合需求；在預期環境達成目的 | 生命週期中重新驗證 |
| PM² | 交付物／專案階段／專案 | 接受、階段閘門、正式結案 | 轉移、最終接受、歸檔 |
| 建築 commissioning | 建築系統／設施 | 符合設計意圖並可交接運作 | 缺陷責任期調校、final completion |
| TEQSA | 學習成果／課程 | 指定成果被有效評量與證明 | 持續監管與課程改進 |
| WHO／NCCP | 治療序列／治療計畫 | 療程完成或計畫結束／改變 | 臨床結果、追蹤與照護 |
| 自由藝術 | 特定作品／創作決策 | 創作者決定停止，或刻意保持開放 | 可能重啟、展示或參與式變化 |
| 時間型／互動藝術 | 作品身份＋單次展示／啟動 | 本次實現完成且保留作品身份 | 下一次 iteration／重新啟動 |
| 研究 | 研究流程／主張／資料與方法 | 報告、計算重現、獨立複製、泛化 | 出版後更正與新證據 |
| NIST AI RMF | AI lifecycle | 不提供單一完成狀態 | 部署後運作、監測與影響 |

### 暫定發現 A：定義之間不一定互相矛盾

Scrum DoD、NASA Validation、PM² Closure、WHO Treatment Completion、藝術家停止創作與研究 Replicability，不是在回答同一問題。若不先識別完成對象與主張，直接比較哪個定義「更完整」會產生類型錯置。

### 暫定發現 B：完成對象至少有不同層級

目前來源顯示至少存在：活動／任務、產物／交付物、系統／產品、人的能力／狀態、專案／組織程序、知識主張、作品身份／一次實現、長期運作／影響。這是候選分類，尚未證明窮盡或互斥。

### 暫定發現 C：時間尺度是定義的一部分

同一成果可同時具有當下已交付、暫時被接受、可在指定環境運作、缺陷責任期尚未結束、長期穩定性未確認、後續可能被新證據修正等狀態。「完成」應帶有效時間與後續責任，不宜只存一個永久 DONE。

### 暫定發現 D：完成流程與完成結果必須分開

醫療療程結束可伴隨 remission，也可伴隨 inadequate response；研究程序完成不代表假設成立；專案結案不代表長期效益已實現；藝術家停止修改不保證作品品質優秀。程序結束與目標結果達成是不同主張。

### 暫定發現 E：判定者與責任角色不是裝飾欄位

創作者、交付者、業主、監管者、臨床團隊、獨立評估者、使用者可能分別對不同主張有判定權。把所有角色壓成「AI 自己判斷完成」會抹除治理結構與責任分配。

## 4. 候選綜合模型：完成主張最小描述

暫不建立通用完成分數。每項完成主張先識別：

1. 對象：活動、任務、產物、系統、專案、能力、治療計畫、研究主張、作品或長期服務。
2. 主張：已產生、已執行、符合規格、已接受、可使用、達成目的、穩定、可重現或正式結案。
3. 範圍：版本、要求、排除項目及環境。
4. 判定權：誰有權作判定、誰提供證據、誰接受結果。
5. 證據：哪些可追溯觀察支持主張，是否足以支撐該層級。
6. 時間：在哪個時間點有效，是否有保固、追蹤、監測、再驗收或撤銷條件。
7. 結果：程序完成後的實際結果是否另行確認；結果可為成功、未達成、部分達成或未知。

這是對現有分類的「主張描述層」補充，不是取代領域品質標準或完成狀態分類。

## 5. 對既有主線的影響

- 完成定義盤點：每筆來源先辨認完成對象、主張、範圍、判定權、證據與時間，避免錯把不同定義互相打分。
- ACQJ 完成與品質判斷：程序結束、規格符合、目的達成、品質達標及長期有效性分開。
- CCDR：要求命中率須標示要求集合所屬層級；流程步驟命中不等於目標達成。
- CCSH：要求空間應包含不同層級要求與跨層依賴；但不把後續生命週期責任全算成當下交付缺失。
- CIGH：事後發現的新要求需區分當時可推知、當時應澄清及後來才形成。
- TEIA：目標環境與使用情境必須成為完成主張範圍的一部分。
- HADH：判定權與責任角色應分離；重大結果不可由沉默推定授權。
- 交付後品質／維護：建築缺陷責任期、AI operate/monitor、研究出版後更正支持縱向觀察，但不可回溯混淆交付時狀態與後續狀態。
- GHACT：Issue close、PR merge、CI pass、release、後續缺陷要視為不同事件，不能合併為一個完成事件。

## 6. 新發現的研究缺口

1. 完成對象分類尚未成為每筆資料的標準化強制欄位。
2. 結果狀態可能被程序狀態掩蓋；需標記 process end 是否等於 outcome attained。
3. 後續責任與長期有效性尚未一致操作化；不同任務不能套用相同追蹤期限。
4. 判定權與使用者接受度需分開；監管者、專業者、業主、患者、藝術家及觀眾的權限不同。
5. 定義文件與實際採用證據仍分離；不能由制度文件推論遵循率或效果。
6. AI 特有完成定義仍未直接補足；NIST AI RMF 只是生命週期參照，仍需蒐集 Agent benchmark 的 task success、grader、stop condition、partial success、retry、human approval 與 deployment outcome。

## 7. 下一輪主線研究（優先於新增 Runner 功能）

### R-MAIN-01：跨領域標籤試編碼
以既有 12 筆定義及本輪 5 筆來源為材料，試編碼 subject type、claim predicate、scope level、authority role、evidence type、time validity。允許一筆來源包含多個主張；檢查重疊、無法歸類及不適用，不強迫單一分類。

### R-MAIN-02：直接蒐集 AI／Agent 完成判定定義
比較軟體工程、電腦操作／GUI、研究 Agent 的 task success、grader、stop condition、environment state、partial success、retry、human approval 與部署後結果。區分 benchmark 作者定義與模型實際能力證據。

### R-MAIN-03：規範—實務配對
建築、教育、醫療及 AI 各尋找實際執行證據；無法取得時標示資料缺口，不由文件條文推論實際遵循。

### R-MAIN-04：候選模型反例測試
至少包含：活動結束但結果失敗；交付已接受但缺陷責任仍在；創作者認定完成但品質評價分歧；列出要求全達標但原始目標未達；新證據撤銷先前完成判定；刻意開放或持續迭代而非以終止為完成條件。

## 8. 研究治理與基礎設施界線

PILOT-10 Runner 0.4 preflight 仍有價值，但它只支援研究可重現性與後續 A/B/C 比較，不回答本文件的跨領域定義問題。

後續工具工作採研究問題驅動：只有當工具缺口阻止一個明確研究問題被回答時，才優先實作；每次工具工作須指出對應主線、必要證據與停止條件。每輪主線至少產出新資料／來源、比較、反例、分析或可檢驗假設之一。若沒有，應明確標示該輪只是治理／基礎設施維護。

**本文件不宣稱建立通用完成定義；它提出的是可被反例推翻的比較框架。**
