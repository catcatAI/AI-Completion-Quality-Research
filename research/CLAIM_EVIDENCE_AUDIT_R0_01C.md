# R0-01C 主張－來源－證據抽查

**日期：** 2026-12-10  
**範圍：** CIGH 相關研究登錄表中四項會影響研究方向或容易被過度概括的外部主張。  
**性質：** 第一輪來源核對樣本，不是完整文獻回顧，也不是對整個研究庫所有主張的審查。

## 1. 狀態定義

| 狀態 | 意義 |
|---|---|
| S0 未追溯 | 找不到可定位來源或版本 |
| S1 來源存在 | 找到來源頁面或文件，但尚未核對主張內容 |
| S2 內容支持 | 原始來源中可定位內容支持登錄表所述主張 |
| S3 範圍與限制已核對 | 除支持主張外，已核對樣本、定義、方法或外推限制 |
| S4 獨立重現／再分析 | 已取得資料或材料並獨立重算／重做；僅閱讀論文不算 |

本輪最高只到 S3；沒有任何一項達到 S4。S3 也不代表研究本身已獨立重現。

## 2. 抽查矩陣

| Claim ID | 對應來源 | 主張內容 | 來源核對結果 | 狀態 | 主要限制／不得推論 |
|---|---|---|---|---|---|
| CE-01 | CIGH-LIT-002 / SWE-RPG, arXiv:2608.09072 | 163 個任務、31 個 Python／Java repo；平均 resolved rate 31.5%；需求澄清失敗佔 24.5%–46.0% agent runs | arXiv 原文摘要與結果段落支持任務數、resolved rate 與各 agent 設定下需求失敗比例；方法段落支持 GT 由 base repo、issue／PR 討論、developer patch、selected tests 合成，兩位作者獨立檢查 evidential support 與 cross-stage consistency。原文亦確認 taxonomy 來自十位 Fortune Global 500 科技公司的資深工程師 seminar-style interviews。 | S3 | 31.5% 是該 benchmark、指定 agent／模型組合的平均結果，不是所有 AI coding 任務失敗率。24.5%–46.0% 是該 benchmark 內依中間 GT 歸因的 requirement failure runs，不是普遍隱含需求遺漏率。GT 是可由 repo 與開發證據驗證的實作需求，不等於直接讀取使用者完整心理意圖。arXiv 預印本，不能未經確認稱為同儕審查定論。 |
| CE-02 | CIGH-LIT-004 / Evaluating AGENTS.md, arXiv:2602.11988 | Context files 對成功率沒有顯著改善，卻增加成本；developer-written 比 LLM-generated 好 | 原文 Table 3 可定位 p 值：SWE-bench None vs LLM p=.87；CTXbench None vs LLM p=.37；CTXbench None vs Dev p=.21；CTXbench LLM vs Dev p=.038。原文報告 LLM context 平均增加步數 2.45／3.92、成本約 20%／23%；developer context 相較 LLM context 的差異顯著，但相較無 context 不顯著。 | S3 | 不應簡化成「context files 會降低成功率」；作者的主要統計結論是沒有顯著改善／下降，平均下降 0.5%／2% 也非顯著。Developer-written 與 LLM-generated 的比較只在 CTXbench，不能推成普遍優越。CTXbench 是 12 個 Python repo 的 138 個任務；SWE-bench 測試的是自動生成 context，條件並不完全對稱。成本是推理成本／步數，不等於總開發工時。arXiv 預印本。 |
| CE-03 | CIGH-LIT-010 / Automated Software Requirements Elicitation: A Systematic Mapping Study, Information 17(8), 777 (2026) | 74 篇研究中，74/74 識別、38/74 結構化、17/74 整合、6/74 將利害關係人驗證納入流程 | 期刊原文 §5 可定位四階段操作定義及 74、38、17、6 的統計；原文說明兩位作者獨立編碼、分歧討論解決。 | S3 | 這些比例是該研究定義及篩選後語料中的「方法自動化深度」，不是全部 AI 產品的完成率或實際使用者驗收率。研究限定 2021–2025、英文、五資料庫、同儕審查文獻；排除主要目的為生成全新需求文字、分類既有清單或互動式對話的研究，且排除 32 篇低於其高品質門檻的報告。故不能把 8% 說成所有 AI 系統的人類確認率，也不能直接推論 coding agent 完成率。 |
| CE-04 | CIGH-LIT-012 / Echoes of AI, Empirical Software Engineering 31, Article 161 (2026) | 151 位參與者、95% 專業開發者；未發現 AI 協作程式碼後續修改時間或品質有顯著差異；Phase 1 中位完成時間降低 30.7% | Springer 原文摘要、方法與結論支持 151 人、兩階段預註冊研究、Phase 2 無顯著差異、Phase 1 中位時間降低 30.7%。全文 power 段落顯示 Phase 2 僅 75 人，對中等效果 power 約 .57，小效果約 .17；研究未達原定樣本目標。 | S3 | 不得概括成「AI 產生的程式碼維護性與人類完全相同」或「AI 不會產生技術債」。研究限於特定 Java web application 任務、特定工具與短期後續演化；Phase 2 對小至中等效果檢定力不足。30.7% 是 Phase 1 特定實驗樣本的中位時間差，不是一般生產力保證。研究者指出其資料收集在 2024 年末，研究結果不直接涵蓋當前自主 coding agents。 |

## 3. 本輪發現的證據使用規則修正

1. **無顯著差異不等於證明相同。** CE-02 與 CE-04 都必須保留檢定力、樣本與信賴／不確定性限制。
2. **benchmark 歸因比例不是母體盛行率。** CE-01 的 24.5%–46.0% 只適用於該任務集與 agent runs 的失敗歸因。
3. **研究語料比例取決於納入範圍及操作定義。** CE-03 的 8% 不是所有 AI 需求系統的 stakeholder validation 成功率。
4. **產物證據不等於心理意圖證據。** SWE-RPG 以 repo、issue、PR、patch、tests 建構可驗證的 implicit requirements；這是強化可追溯性的證據方法，但仍不等於直接觀察未公開的真實使用者意圖。
5. **來源頁面核對不等於獨立重現。** 本輪只核對原文及方法限制，未下載完整資料、重跑 benchmark 或重新分析參與者資料。

## 4. 對研究主線的實際影響

- CIGH：保留「可由當時環境證據推知」與「使用者未表達的心理意圖」兩種不同構念。SWE-RPG 支持前者的可操作化，不足以單獨解決後者。
- CIGH：脈絡提供不等於脈絡有效；AGENTS.md 研究要求新增「脈絡品質、必要性、成本、副作用」的分析欄位，而非只測資料量。
- ACQJ／CCSH：需求識別、結構化、整合、利害關係人驗證及實作交付必須分階段，不能把上游候選資訊產生算成端到端完成。
- 交付後品質：Echoes of AI 應作為限制 AI 技術債假設的反向證據；同時保留其 Phase 2 power 不足與外部效度限制。

## 5. 未完成事項

- 尚未對 CIGH 相關研究登錄表全部來源逐筆核對。
- 尚未核對所有 DOI、版本歷史、補充材料及資料集版本。
- 尚未對上述四篇研究進行資料層級獨立重現。
- 尚未建立雙人主張編碼與分歧裁決。
- 本矩陣僅抽查四項研究，不能用來估計整個研究庫主張的可追溯率或正確率。
