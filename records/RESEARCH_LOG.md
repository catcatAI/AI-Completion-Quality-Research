# 研究紀錄

## 2026-12-10 — 研究庫初始化

### 起因

使用者指出，AI 的完成問題不只是程式功能未通過測試，而是美術、研究、交互、設計等領域都存在「完成？」：產物存在或局部功能成立，不代表品質、意義、適用性與整體目的已達成。

### 初始候選問題

1. 目標理解與保真不足。
2. 領域深度與品質標準不足。
3. 品質判斷與自我評估不可靠。
4. 局部成果被誤當成整體成果。
5. 證據不足仍宣告完成。
6. 未知與不可判定沒有被正確保留。

以上是研究問題，不是已證實結論。

### 本次初始化內容

建立研究主頁、問題定義、完成性分類、品質判斷、領域差異、研究問題、評估方法、證據要求、實驗規程、Benchmark 規劃及案例登錄表。

### 尚未完成

- 未蒐集並核對原始案例證據。
- 未建立領域專家評估規準。
- 未進行實驗或模型比較。
- 未驗證初始分類是否完整。
- 未證明任何初始假設。

### 下一步

1. 檢查文件是否有概念重疊、定義矛盾或不合理假設。
2. 從 Mainspace、Angela 各選一個具體案例，追溯原始需求、AI 產出、完成宣告與實際結果。
3. 先建立失效分析，不急著給模型打總分。
4. 加入美術與交互真實案例，避免研究被軟體工程主導。
5. 設計小規模試驗，比較 AI 自評與獨立評估。

### 治理規則

研究主張、案例結論與基準分數必須有可追溯證據。不得把計畫文件建立、程式碼產生或 AI 自述視為研究已完成。


## 2026-12-10 — 第一階段：完成定義盤點架構

### 決策

將第一個正式調查階段定為「完成定義盤點與缺失分析」，先調查現有定義與實際使用方式，再考慮提出新框架。涵蓋正式、操作性、隱含、情境／個人及 AI 特有定義。

### 建立內容

- 新增 `research/COMPLETION_DEFINITION_REGISTER.md`，定義資料卡、蒐集範圍、缺失分類、評估指標、0–4 定性分級、定義關係、時間／層級／可逆性分析及初始蒐集清單。
- README 增加第一階段說明與文件入口。

### 方法限制

- 「所有定義」限定為可追溯且明確界定來源範圍的蒐集，不宣稱全球窮盡。
- 定義成熟度與依定義執行的任務進度分開記錄。
- 覆蓋度需先建立必要條件集合；證據不足標記未知，不得當成零分。
- 不把不同領域分數直接加總或未校準比較。

### 狀態

本次完成的是登錄架構與研究程序初稿，不是定義蒐集、缺失分析或指標驗證的完成。

### 下一步

先蒐集各領域具代表性的原始定義及版本，再以真實案例檢查紙面定義與實際執行差距；每筆資料均保存來源、證據與未知項目。


## 2026-12-10 — 第一輪原始定義蒐集：軟體／系統工程

### 已核對來源

1. Scrum Guide（Ken Schwaber、Jeff Sutherland，2020 年 11 月版）：抽取 Definition of Done 與 Increment 的正式定義、適用層級及團隊遵循要求。
2. NASA Systems Engineering Handbook（NASA SP-2016-6105 Rev2）：抽取 Product Verification、Product Validation、產品驗證完成的客觀證據及差異結案要求。
3. Atlassian Definition of Done 指引：作為廠商實務二手說明，抽取 DoD 與 Acceptance Criteria 的層級區分；不將其當作正式標準。

### 初步觀察

- Scrum DoD 是 Increment 的品質狀態承諾，不等同單一工作項目清單。
- NASA 將規格符合（Verification）與預期目的達成（Validation）明確分開。
- Atlassian 的 DoD／AC 區分可作為操作層級參考，但來源屬廠商指引，證據權重不可與原始規範等同。
- 這些材料顯示完成判定具有層級差異，且「符合規格」不能直接推導「目的達成」。

### 限制

- 尚未取得實際團隊或專案的執行紀錄，不能判斷紙面定義與實務落差。
- 尚未建立可比較的必要條件集合，因此不進行 0–4 分評級。
- 目前樣本集中於軟體／系統工程，不能代表其他領域。

### 下一步

補查專案管理的正式交付／結案定義，並為已登錄的 DoD、Verification、Validation 尋找真實執行案例；之後擴展到 UX 與美術／設計領域。


## 2026-12-10 — 專案管理定義蒐集：PM² 交付接受與結案

### 已核對來源

- European Commission PM² 官方方法論資源與 Glossary。
- PM² Project Management Methodology Overview（2025 v1.2），核對執行階段、RfC 階段閘門、交付物接受與結案流程。
- 官方資源頁列有 PM² Project Management Guide 3.1；本輪沒有把 Overview 與 Guide 混為同一文件版本。

### 新增登錄

- research/COMPLETION_DEFINITION_REGISTER.md 新增 PM-001：分開記錄交付物接受、Ready for Closing（RfC）及專案正式結案。

### 初步觀察

- 交付物接受、進入結案階段、專案行政結案是不同狀態，不可互相代替。
- RfC 要求交付物已完整交付、Project Owner 至少暫時接受、轉移完成並經階段核准；條件不足時應延長階段。
- 行政結案不能直接證明交付後的長期效益已實現。
- 「fit for purpose」雖比純規格符合更接近使用目的，但仍需具體情境與指標才能驗收。

### 限制

- 目前取得的是官方方法論文件，未取得實際專案執行紀錄。
- 未評定分數；未調查 provisional acceptance 到 final acceptance 的實務落差。
- 長期效益實現仍是待蒐集的獨立定義／流程。

### 下一步

1. 對照 PM² 的正式流程與實際專案案例，檢查規定與執行是否一致。
2. 蒐集 UX 的使用者任務成功／可用性定義，以及美術／設計的交付與品質驗收定義。
3. 開始建立不同領域共用的比較欄位，但不強迫共用同一品質尺度。


## 2026-12-10 — 新增主線：人類目標預期與 AI 學習／操作分布落差

### 使用者提出的觀察

人類可能因為能見度而接觸到遠高於平均的完成專案與成果，因而形成較高的完成預期；AI 學到的資料分布可能不同，而 AI 實際使用的完成標準又可能經部署、上下文與資源限制再次壓縮或偏移。

### 概念拆分

1. Human Exposure Distribution：人類實際接觸、看見並記住的成果分布。
2. Model Learning Distribution：模型訓練及後訓練資料與程序形成的學習分布。
3. Operational Judgment Distribution：模型在特定提示、上下文、檢索、解碼、工具與資源限制下實際採用的判定標準。

### 重要修正與限制

- 不把「AI 學到平均」當作技術事實。模型參數不是訓練資料的算術平均；應研究資料選擇、訓練目標與有損表徵。
- 不預設人類曝光一定偏高；須量測媒體、作品集、推薦、專業展示與實際工作等來源。
- 不預設壓縮必然降低品質；須區分資訊遺失、長尾弱化、摘要失真、上下文截斷與資源取捨。
- 不假設人類較高的預期一定正確；高期待也可能是不切實際的參照點。

### 新增研究問題與假設

在 research/RESEARCH_QUESTIONS.md 新增 H7–H10 及測量方向，要求分別測量人類曝光、模型學習代理、部署操作標準與參照點落差。

### 初步文獻線索

加入 Google ML 資料偏差指南、NIST SP 1270、Blodgett et al. NLP bias survey、Nature 2024 model collapse 研究，以及 2026 ACL 使用者提示分布偏移研究。這些文獻支持抽樣／選擇偏差、訓練分布與部署分布差異等機制存在，但尚未直接驗證「人類完成預期高於 AI」的假設。

### 下一步

設計一個小型受控研究：以同一領域、同一批成果，分別測量人類參照來源與完成標準、AI 對完成條件的產生，以及在不同上下文／摘要／工具條件下的標準變化；先測量標準本身，再比較最後評分，避免把標準差異藏在單一分數裡。


## 2026-12-10 — EOD-01 三種分布受控試驗設計初稿

### 本輪決策

將三種分布主線轉成第一個可執行試點：EOD-01「完成標準在不同資訊條件下的形成與變化」。先選小型個人待辦清單 Demo 驗收情境，因為任務、功能、資料保存、錯誤情境及使用目的較容易固定與留存證據；此選擇只為控制變因，不代表軟體領域能代表所有領域。

### 新增文件

- `methodology/EXPOSURE_LEARNING_OPERATIONAL_DISTRIBUTION_EXPERIMENT.md`：建立研究問題、未證實假設、任務包、候選成果證據包、人類曝光測量、AI A/B/C/D 資訊條件、盲評、指標、分析計畫、替代解釋、反證與停止條件、倫理及交付驗收清單。
- README 增加 EOD-01 文件入口。

### 關鍵方法決策

1. 分開測量「完成條件集合」與「最後完成判定」，避免單一分數掩蓋標準差異。
2. AI 第一輪固定模型與工具狀態，只改變任務資訊條件，避免模型、工具、提示與上下文同時變動。
3. 設置完整條件、保真摘要、有損摘要及不完整需求四種條件；保真摘要與有損摘要須經獨立核對，不能把短文本自動視為資訊遺失。
4. 人類曝光來源在展示候選成果前測量，避免被本次材料誘導。
5. 由獨立評估者盲評同一批成果；保留評估分歧，不以多數決掩蓋規準問題。
6. 模型完整訓練分布不可直接觀測；本試驗只測量部署操作條件與可取得的學習分布代理，不反推訓練資料內容。

### 狀態與限制

本輪完成的是實驗設計初稿與文件登錄，不是任務包、成果證據包或評估規準的完成，更不是實驗結果。尚未招募參與者、執行模型測試或取得評估資料。樣本數僅為可行性試點規劃，正式研究需重新估算；等效範圍、排除規則與主要指標數值須在正式試驗前預先設定。

### 下一步

1. 建立固定待辦清單 Demo 任務包與版本識別。
2. 建立至少數個完成狀態不同的候選成果證據包，並由獨立人員核對真實狀態。
3. 由領域評估者審查必要條件清單，先確認規準效度與可理解性。
4. 完成問卷、盲評表、預註冊數值與資料治理檢查後，才開始招募及執行。


## 2026-12-10 — 啟動 GHACT-01：GitHub 人類／AI 協作紀錄追蹤

### 本輪工作

- 開始搜尋公開 GitHub repositories、Issues、Commits，優先尋找 AI coding agent／AI 軟體工程專案及明確 AI 使用披露。
- 建立 GHACT-01 方法文件：`methodology/GITHUB_HUMAN_AI_COLLABORATION_TRACE_STUDY.md`。
- README 增加研究入口。

### 初步候選

第一個深度追蹤候選為 `dmprav/merit`（公開 TypeScript grant-management prototype）。初步搜尋定位到：
- Issue #1004：Claude Code 生成披露；包含 failing-test 重現、預期行為、實作計畫、非目標及驗證命令。
- Issue #1005：Claude Code 生成披露；包含 surviving-mutation 證據、測試計畫及驗證要求。
- Issue #219：Claude Code 生成披露；包含多個定期維護 scout 的狀態游標。
- Commit `76b7b410d7307ba0e6a110ddcf325824f4f61d2e`：文件審查紀錄，含 Claude Code session 生成標記及 Claude co-author。
- Commit `50b31edff7d95bde72e323410ee7877aa8dde687`：測試審查紀錄，含 Claude Code session 生成標記、權限測試補強與 mutation checks。

### 初步觀察

- GitHub 作者帳號與內容產生者不是同一概念；上述 Issue 由人類帳號發布，但內容明確披露由 Claude Code 生成。
- Commit co-author 與生成標記是 AI 參與的直接披露，但仍不能完全還原人類修改、批准及實際執行的比例。
- merit 的部分 Issue 有問題證據、驗收條件、範圍限制、測試計畫及驗證命令，適合研究 AI 是否能建立可驗收的工作規格。
- Commit 記錄測試未執行項目、mutation testing 與 follow-up，適合研究完成宣告與證據完整性。
- 全域搜尋曾混入未來時間戳及隨機文字的無關 commit 結果；已在方法文件列為資料污染／排除警示。

### 限制與工具狀態

- 本輪只建立候選，不代表樣本具代表性，也未進行人類／AI 成效統計比較。
- GitHub API 後續請求觸發 secondary rate limit，因此完整 Issue timeline、PR、reviews、diff 與 CI 尚未核實；不得把摘要搜尋結果當完整事件鏈。
- 未披露 AI 使用的事件不能直接分類為人類；主要比較採直接披露 E1，間接證據另列，風格推測不作身分判定。
- 單一專案不能建立因果結論；需同專案可比事件及跨專案重複樣本。

### 下一步

1. 待 GitHub API 限流解除後，核實 merit 的 #1004、#1005、#219、#64、#65 相關 timeline、PR、commits、reviews、CI。
2. 尋找同一專案中未披露 AI 的工作事件，先標記 U／未披露，不預設 H。
3. 再找至少兩個不同類型、具有直接 AI 披露與可追蹤驗證結果的專案。
4. 建立事件級資料表、證據等級、排除理由與資料擷取時間戳，再開始比較。


## 2026-12-10 — GHACT-01 第二輪：merit 原始 Issue／PR／Commit 核驗與更正

### 本輪核驗

取得並檢查 dmprav/merit 的 Issue #1004、#1005、#219，PR #64、#65，PR timeline，及 commits c849ea243e401f20e8419d3c853cc4637ebd9ab7、76b7b410d7307ba0e6a110ddcf325824f4f61d2e、50b31edff7d95bde72e323410ee7877aa8dde687。

### 重要更正

- Issue #1004、#1005 都是 Open 提案，不能視為修復完成。
- #1004 引用的 c849ea24 已核實為 Claude 帳號提交的 failing integration test commit；該 commit 新增失敗測試，不是修復實作。
- #1005 有 surviving-mutation 證據及測試設計，但本次未發現完成修復 PR。
- PR #64、#65 均已合併，屬 AI 明確參與的實際維護工作。
- PR #64 修改兩份文件（6 additions、4 deletions）；PR #65 修改兩份測試檔（110 additions、132 deletions）。兩者均有 Claude Code session 生成披露與 Greptile Bot review 摘要。
- PR #65 記錄兩種 package test commands 及 pre-commit checks 通過、五種 mutation checks 的結果，並披露 persisted integration suites 未執行及一項 follow-up。
- Issue #219 為 Open 狀態，取得 298 則 comments；最新內容包含 scout start/advance、mutation/test 結果與狀態游標。這是持續性維護流程，不可把每則 comment 計為獨立成果。

### 新增方法觀察

- 失敗測試、驗收規格、實作、合併與長期結果必須分開編碼。
- PR 合併只支持該 PR 範圍內的流程完成，不證明整體系統或文件／測試品質全面完成。
- Mutation checks 比單純 coverage percentage 更能提供測試敏感度證據，但仍不證明所有重要缺陷皆可被抓到。
- Bot review、AI 生成、GitHub 帳號發布／批准分欄記錄。
- 對 PR #64/#65 查詢 push 與 pull_request workflow runs 均回傳空陣列；這是本次未取得 CI run 證據，不代表 CI 未執行。Commit／PR 文字中的測試執行聲明仍待原始 workflow 證據佐證。

### 文件更新

- GHACT-01 文件新增 7.5「第二輪原始資料核驗與更正」，修正初步分類及事件狀態，並記錄證據缺口。

### 下一步

1. 追蹤 #1004、#1005 後續 PR／關閉／放棄狀態。
2. 追查 #64/#65 的 checks、workflow 與合併後缺陷／revert。
3. 把 #219 comments 聚合成 scout run 事件資料，不按 comment 數計成果。
4. 尋找同一專案內有可驗證人類主導證據的對照事件。
5. 再擴展其他專案，避免單一專案與單一維護者偏差。


## 2026-12-10 — GHACT-01 第三輪：加入 Goose 作為跨專案候選

### 候選專案
- Repository：aaif-goose/goose。
- 深度核驗 PR #13673、#13684、#12105；Issue #13672、#11726、#13736、#14143。

### 主要觀察
- PR #13673：Claude Code 生成的 Gemini 4 thinking-level 修改，Codex review 提出 P2 catalog 缺口及 P1 Ready 流程問題；PR 合併前可見人類批准。P2 後續由 PR #13684 新增 Gemini 4 Neon catalog entries 與 tests 補上；P1 是否有例外批准或處置，目前資料不足。
- PR #13684：Claude Code 生成披露、Claude co-author、catalog entries 與 xhigh tests；Codex review summary 無 findings，maintainer approval，已合併。
- PR #12105：Claude Fable 5.2 co-author，ADC source continuity 安全修正；PR body 記錄 focused tests、Rustls build、Clippy、formatting 通過；Codex review 無 findings，maintainer approval。
- Issue #13736：指出 Databricks v2 Gemini 4 Neon Max 仍傳 high 而非 xhigh，顯示另一條 provider-specific 路徑仍有獨立缺口；不可直接推論 #13673 的 Google native provider 修復失敗。
- Issue #14143：內容有完整技術分析但無 AI 披露，分類 U／未披露，不可自動列為人類主導。

### 方法修正
- 增加跨 PR 的 review finding → follow-up PR → 後續缺陷鏈追蹤。
- 分開記錄 AI 產出者、AI reviewer、Bot reviewer、人類 maintainer approval、CI automation。
- 對 AI review finding 記錄 finding severity、提出時間、被處理方式、修復 PR 與殘留缺陷。
- 技術修復範圍與 repository governance/process compliance 分開驗收。
- 同一功能在不同 provider、model mapping 或 adapter 路徑的行為應獨立列出，不以單一路徑測試推論全域完成。

### 限制
- Issue #14143 沒有 AI 披露不等於已確認人類獨立撰寫。
- PR #13673 的 P1 process finding 未找到明確處置證據；目前只記錄疑似流程缺口，不定性違規。
- PR body 的測試描述仍是提交者聲明；原始 CI runs 尚待核實。
- PR #13684 只補上 catalog entry 與相關測試；Issue #13736 顯示 Databricks v2 路徑仍有獨立問題。

### 下一步
1. 追蹤 Issue #13736 的後續修復鏈。
2. 查明 PR #13673 P1 process finding 是否有例外／治理核准。
3. 取得 Goose PR 的 CI/check runs 與測試 job。
4. 在 merit 與 Goose 內尋找直接證據確認的人類主導事件。
5. 擴展第三個專案，並建立跨專案事件資料表。


## 2026-12-10 — GHACT-01 第四輪：Qwen Code 的 PR 完成／原始問題未完成候選

### 核驗材料
- Repository：QwenLM/qwen-code。
- Issue #11929、PR #16669、PR comments/reviews、11 筆 PR commits、merge commit 5ce6007154e76d0c61de29c003d473843ae75661。
- PR #16669 merged 於 2026-12-02；最終 diff 是單一 troubleshooting 文件（+6/-0），commit 含 Claude Sonnet 5 co-author；v0.29.3 release bot 記錄該文件已發布。

### 關鍵觀察
- PR 早期曾嘗試 runtime code 偵測與測試；Qwen Code review bot 多輪指出 OS build 與 Terminal version 不等價、WSL 判斷不可達、WSL1/WSL2 格式混淆、變數優先順序錯誤，以及與 Ink 已有 DECSET 2026 標記重複等重大問題。
- review bot 亦記錄部分測試 fixture 注入非真實環境變數、Windows test skip、完整專案測試未執行、review timeout／log write failure、CI failure 無法分類等狀態。
- 後續 PR 作者將 runtime code 移出最終 diff，最終只提交 troubleshooting 文件，並明確承認未在 Windows 實際重現 flicker。
- 原始 Issue #11929 在本次擷取仍 Open；使用者升級 Windows Terminal 後的重測欄位仍是未選擇的 placeholder。
- 2026-12-02 maintainer 對最終 docs-only head 做人工核對，補足 Risk & Scope、修正 tmux 版本資料並等待檢查；PR 最終合併。2026-12-03 release bot 記錄文件已發布 v0.29.3。

### 研究意義
- 文件 PR 完成與原始使用者故障解決是兩個不同驗收對象。
- runtime fix 被移除，代表最終 PR 的範圍收斂，而非原始 bug 已被修復。
- 早期 review findings 被 dismiss，是因最終 PR 不再包含該 runtime code；不能解讀成 finding 已修正。
- 此案例提供高價值觀察：AI 生成／協作程式修改經多輪 AI review 後撤回，最後只完成較小文件交付；原始目的仍未知。
- Review bot 的多輪 findings 及 CI 狀態本身也要接受證據審核；review pipeline failure 不等於通過或未通過程式品質。

### 限制與下一步
- 需追蹤 #11929 後續使用者重測、Issue 關閉狀態及 v0.29.3 後續回報。
- 需確認最終 head 的 Windows CI/job 執行情況及完整測試結果。
- 需還原早期 runtime code 變更被移除的決策鏈與人類／AI 貢獻比例。
- 不把 Qwen Code review bot 的 finding 數直接當成真實缺陷數；需逐條核對及追蹤處置。


## 2026-12-10 — GHACT-01 第五輪：建立事件級登錄表

### 新增資料表
- 新增 `case_studies/GHACT_EVENT_REGISTER.md`。
- 以事件為單位登錄 MERIT、GOOSE、QWEN 三個候選專案的 11 個事件列，分別記錄來源分類、證據等級、事件狀態、完成判定與缺失證據。
- 登錄表明確禁止把未披露事件算成人類主導、把 co-author 當作 AI 主導、把 Bot review 無 findings 當作無缺陷、把 PR merged／release／CI／coverage 單獨當成目的完成。
- 初步建立五個可比方向：提案品質與實際完成、AI coder 到 AI reviewer 到 follow-up repair、多 provider 路徑覆蓋、局部交付與原始目的、持續性 Agent 維護。

### README 更新
- 增加 GHACT 事件級登錄表入口。
- 將案例蒐集狀態改為「探索性候選已登錄，尚未形成代表性樣本」。

### 狀態
- 已建立三個專案、11 個事件列的探索性登錄；事件列不是獨立樣本數，部分列屬同一事件鏈。
- 未建立人類／AI 成效率，未做統計檢定或因果分析。
- 目前最強的完成性案例是 Qwen PR #16669：文件 PR 完成並發布，但原始 Issue #11929 仍開啟且使用者端重測未知。
- 下一步優先補齊原始 CI、後續缺陷、Issue/PR 狀態變化及可確認的人類主導對照事件。


## 2026-12-10 — CCSH-01：完成覆蓋形態假說與操作化草案

### 使用者提出的觀察

使用者提出：早期 AI 的成果可能像「尖」，集中在少數局部；現代 AI 可能像「包」，觸及較多部分但不一定完整；人類成果大小不一；完整完成的理想狀態像「面」，覆蓋全部要求。此為研究假說，不是既定世代事實。

### 本輪概念修正

- 真實任務的要求不是單一線性軸，而是多維要求集合及其依賴關係。
- 「尖／包／面」只作為形態比喻，不直接等於品質、能力或完成狀態。
- 將要求級覆蓋、單項深度、覆蓋均勻度、關鍵缺口、整合、證據、目的保真度及範圍偏移分開記錄。
- 明確區分「僅提及」與「實際實現」；文字中描述功能不代表功能已完成。
- 要求集合本身可能漏項，因此即使清單全數完成，也不能自動推導原始目的達成。
- 未知不得當成零分；不適用需附理由；關鍵要求未達標不得由其他項目高分抵銷。
- 第一版不建立單一 CCSH 總分，避免以面積或平均值掩蓋關鍵缺陷。

### 新增與更新文件

- 新增 methodology/COMPLETION_COVERAGE_SHAPE_HYPOTHESIS.md：定義要求空間、覆蓋、深度、整合、證據及範圍外產出；提出最小資料模型、分項指標、可視化規則、待驗證假設、反例及初步實驗設計。
- research/RESEARCH_QUESTIONS.md：新增 CCSH-RQ1–RQ6 及 CCSH-H1–H6。
- research/COMPLETION_TAXONOMY.md：增加要求級覆蓋與整體形態的對應規則。
- README.md：加入 CCSH-01 文件入口。

### 本輪狀態與限制

完成的是概念拆分、研究問題與操作化草案，並非測量結果。尚未建立正式要求拆分量表、評估者一致性、跨領域深度尺度或 AI／人類比較資料。不得據此宣稱早期 AI、現代 AI 或人類具有固定的典型形態。

### 下一步

1. 將 EOD-01 個人待辦清單 Demo 任務包擴充成 CCSH 試點要求圖：列出要求 ID、重要性、驗收條件與依賴。
2. 先讓獨立評估者審查要求集合是否完整、可理解、可驗證。
3. 建立候選成果的逐項覆蓋記錄與證據連結。
4. 以盲評檢查覆蓋狀態、品質深度與整合判定的一致性。
5. 完成試點資料前，不比較 AI 世代，也不建立跨執行者成功率。


## 2026-12-10 — CCSH-TODO-REQ-01：建立待辦清單 Demo 候選要求圖

### 本輪工作

- 依 EOD-01 的個人待辦清單 Demo 任務方向，新增 benchmarks/CCSH_TODO_DEMO_REQUIREMENT_MAP.md。
- 建立 11 項候選要求 R01–R11，涵蓋建立、查看、修改、完成切換、刪除、資料持久化、無效輸入、保存失敗保護、操作狀態理解、使用者任務成功及可重現啟動。
- 為每項要求提出暫定重要性、驗收條件、證據類型及依賴關係。
- 區分 K（關鍵）、M（主要）、S（支援）；本版暫定關鍵要求為 R01、R02、R04、R06、R08、R10，尚待獨立審查。
- 建立 U/N/M/P/V/NA 覆蓋狀態，明確區分未知、未觸及、僅提及、部分實現、已驗證達標與不適用。

### 重要限制

- 這是研究用候選任務規格，不是產品需求，也不是使用者原始要求。
- 平台、資料欄位、保存時機、故障注入、使用者測試成功條件等尚未凍結。
- 尚無候選程式成果、證據包或評估者資料；不得計算覆蓋率或宣告試點完成。
- 要求集合本身仍可能漏項，必須先經獨立審查，避免用研究者自行制定的清單證明研究者的假設。

### 下一步

1. 逐項審查 R01–R11 是否有歧義、重疊、遺漏或錯誤重要性分級。
2. 凍結平台、資料模型、保存語義、故障注入及使用者測試腳本。
3. 建立至少數個完成狀態不同的候選成果及等量證據包。
4. 由獨立評估者檢查要求規準與證據包是否足以作出一致判定。
5. 在以上工作完成前，維持「候選規格／未實測」狀態。


### 要求圖內部一致性檢查與修正

初稿把「可重現啟動與驗收」列為 R11 產品要求。檢查後發現這是研究程序／證據可重現性條件，不是待辦清單使用者目的本身。若保留在產品覆蓋分母，會把研究方法品質與產品功能覆蓋混在一起，扭曲 CCSH 形態。因此已將 R11 從產品要求移出，改列為「研究程序條件」，不計入產品要求覆蓋率，但仍要求保存版本、環境、啟動方式與重現結果。

修正後為 10 項產品候選要求（R01–R10）及獨立研究程序條件。此修正是內部一致性檢查，不等同獨立專家審查；R09 操作狀態可理解與 R10 端到端使用者任務成功仍需檢查重疊及評估邊界。


## 2026-12-10 — CCSH-TODO-REQ-01 內部一致性修正與要求審查

### 發現並修正
- 回讀要求圖時發現研究程序條件區塊曾以字面 \\n 儲存，已改為正常 Markdown 換行。
- 清除已移出產品要求的 R11 殘留引用；證據包步驟改為 R01–R10。
- 將 R02 限定為列表資料可被查看，避免與 R09 的空列表／狀態理解重複。
- 將 R06 依賴修正為 R01、R03、R04、R05 的資料變更持久化；R02 作為讀取核對。
- 明確區分 R06 正常保存持久性與 R08 保存失敗時的回饋／資料保護。
- 明確指出 R10 是跨功能端到端使用者驗收，不是額外 CRUD 功能；計算功能要求廣度時不得與 R01–R05 重複計數。
- 因此，要求表共有 10 個評估項目，但應分為 9 項產品功能／品質要求（R01–R09）及 1 項跨功能可用性驗收（R10）；研究程序條件另列，不進產品覆蓋分母。

### 新增審查文件
新增 benchmarks/CCSH_REQUIREMENT_REVIEW_CHECKLIST.md，記錄：
- 本輪內部一致性檢查結果；
- 內容完整性、驗收可重現性與 K/M 分級的未決問題；
- 獨立審查者及目標使用者審查程序；
- 版本凍結前的必要工作。

README 已加入該審查文件入口。

### 狀態
本輪只是研究者內部桌面審查，不是外部專家審查，也不證明要求集合完整或具有內容效度。候選規格仍未凍結，尚無候選成果及實測證據。

### 下一步
1. 取得外部審查意見；若目前無法招募審查者，先把未決事項轉成明確決策紀錄，不可假稱已審查。
2. 決定 R06「已保存」語義與 R08 安全故障注入方案。
3. 定義 R10 使用者任務腳本與成功判定。
4. 對要求集合做一次範圍外檢查，找出目前任務目的未覆蓋的必要情境。
5. 完成上述工作後才凍結規格並建立候選成果。
