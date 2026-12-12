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
- 回讀要求圖時發現研究程序條件區塊曾以字面 \n 儲存，已改為正常 Markdown 換行。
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


## 2026-12-10 — CCSH-TODO-DEMO-ACCEPTANCE-01：操作程序候選稿

### 本輪工作
新增 benchmarks/CCSH_TODO_DEMO_ACCEPTANCE_PROTOCOL.md，將三個容易被模糊宣告完成的評估項目轉成候選操作程序：
- R06：正常資料保存與重啟後持久性；明確區分應用程式層級提交成功與斷電／硬體故障耐久性。
- R08：以隔離測試環境、可控持久化介面進行故障注入；檢查失敗回饋、既有資料保護及重啟後狀態。
- R10：使用非開發者執行固定端到端任務；分開記錄成功率、時間、錯誤、求助及狀態理解。

### 重要方法限制
- R06 的應用程式層級保存定義不代表物理介質已完成永久寫入，不得擴大宣稱。
- R08 的故障注入必須證明故障實際觸發；測試設定存在不等於測試有效。
- R10 使用者任務成功不能替代 R06/R08 的資料正確性測試。
- 局部功能通過而端到端任務失敗時，需同時保留局部覆蓋與整合／可用性失敗，不可全數歸零或宣告整體完成。
- 未執行、故障未觸發或證據遺失，一律標示未知／待驗證，不得當作通過。

### 狀態
此文件是候選程序，不是已執行測試。目標平台、儲存技術、故障注入方式、UI 保存語義及使用者任務腳本仍須外部審查與凍結。

### 下一步
1. 釐清候選任務包的目標平台與技術中立測試方式。
2. 審查 R06「保存成功」定義是否符合使用者可見承諾。
3. 用非正式桌面試讀檢查 R10 任務腳本是否有歧義或隱藏提示。
4. 再決定候選成果如何構造，避免所有候選成果只差表面外觀而沒有真實覆蓋差異。


## 2026-12-10 — CCSH-RESULT-RECORD-01：建立候選成果逐項評估紀錄模板

### 本輪工作
新增 benchmarks/CCSH_RESULT_RECORD_TEMPLATE.md，供每個候選成果各自建立一份評估紀錄。欄位包含：
- 成果版本、雜湊、執行者類型及其證據、模型／工具／權限、任務版本、時間與環境；
- R01–R10 要求級狀態、驗收結果、證據 ID、品質深度與未解決問題；
- 要求依賴與整合驗證；
- 證據目錄及來源；
- 目的保真、範圍偏移與可能遺漏；
- 關鍵閘門；
- 分項結果及執行者自評／獨立評估／使用者回饋。

### 方法限制
- R10 是跨功能可用性驗收，不計入 R01–R09 的產品功能廣度。
- 未知、未觸及、僅提及、部分實現、已驗證與不適用維持不同狀態。
- 模板不預設任何候選成果已通過；沒有證據的欄位必須保留未知。
- 第一階段禁止單一總分，避免把不同維度與關鍵閘門壓成一個數字。

### 狀態
模板已建立並加入 README；尚未建立或填寫任何候選成果評估紀錄，沒有覆蓋率或實測結果。

### 下一步
1. 完成候選要求的外部審查與凍結。
2. 再選擇或建立候選成果，確保不同成果在覆蓋形態上有真實、可證明的差異。
3. 對每個成果建立相同格式證據包及獨立評估紀錄。
4. 評估者一致性檢查完成前，不發布成果排序或人類／AI比較結論。


## 2026-12-10 — ACQJ-STD-01：研究標準審核與重新蒐集門檻

### 審核範圍
回讀研究主頁、問題定義、完成性分類、品質判斷、領域差異、完成定義總登錄表、評估方法、證據要求、實驗規程、EOD-01 與 CCSH-01 文件。

### 審核結論
核心研究方向可保留，但現行資料蒐集／評分標準尚不適合凍結。發現四項會實質影響結果的問題：
1. 「正式／操作性／隱含／情境個人／AI 特有」混合不同分類軸，不能視為互斥類別。
2. 來源自述範圍與外部任務必要條件的覆蓋分母未分開，可能產生循環論證。
3. 0–4 分級缺少各指標及領域錨點，文件未說明也不能等同實務未處理。
4. 搜尋來源庫、檢索式、範圍、篩選、去重及停止規則未固定，蒐集無法完整重現。

### 修正與新增
- 新增 `methodology/STANDARD_AUDIT_AND_RECOLLECTION_PROTOCOL.md`，列出 S1–S8 阻斷修正、非阻斷事項、重新蒐集流程、舊資料處理與啟動門檻。
- 在 `research/COMPLETION_DEFINITION_REGISTER.md` 加入標準審核控制條款，明確覆蓋舊版初稿中可能誤導的規則。
- README 加入審核文件入口，並更新正式蒐集狀態。

### 重要決策
- 暫停第一輪 0–4 評分，改採描述性編碼。
- 舊有 Scrum DoD、NASA V&V、Atlassian DoD／AC、PM² 候選資料保留，不刪除；須按新版資料卡重新核對原文。
- GHACT、CCSH、EOD 分別維持協作事件研究、覆蓋形態假說及實驗設計，不混入正式完成定義來源母體。
- 內部審核不冒充外部審查；尚未取得外部審查者意見。
- 正式重新蒐集尚未開始，須先完成 S1–S8、舊來源試編碼、搜尋流程固定及標準凍結。

### 狀態
本輪完成的是方法審核與阻斷問題識別，不代表新版標準已獲外部效度驗證，也沒有新增正式樣本或研究結果。


## 2026-12-10 — ACQJ-STD-02 凍結與第一輪重新蒐集啟動

### 標準處理
- 將 ACQJ-STD-01 的 S1–S8 阻斷修正落實為 methodology/ACQJ_STANDARD_V0_2_FREEZE_AND_PILOT.md，版本 v0.2.0。
- 以八筆跨來源類型材料進行內部單人試編碼：Scrum Guide 2020、NASA Systems Engineering Handbook SP-2016-6105 Rev2、PM² 官方 Glossary／Artefacts、Atlassian DoD 指引、SWE-bench、OSWorld、METR Time Horizon、OpenAI Evaluation Best Practices。
- 試編碼確認需要分開：規範性 DoD、規格驗證與目的確認、交付物接受、基準測試成功條件、AI 任務可靠度，以及評估流程指引。
- 分類軸改採多軸；來源內部明示覆蓋與外部任務必要條件覆蓋分開；第一輪暫停跨領域 0–4 評分；文件未說明不等於實務未處理；工作階段、結果、證據充分度與信心分開。
- 凍結為內部研究版本，不代表外部效度已建立。尚無第二編碼者，故不報編碼者間一致性。

### 第一輪重新蒐集
- 新增 research/ACQJ_RECOLLECTION_ROUND_01_REGISTER.md，登錄 8 筆可核對來源與多軸試編碼，保留來源 URL、版本、適用對象、主要內容、外部覆蓋未知及初步缺失觀察。
- 新增來源包括 SWE-bench、OSWorld、METR 與 OpenAI eval 指引；明確標記它們是 benchmark／評估方法，不是通用完成定義。
- 新增 PM² 來源需區分 Glossary、Overview、Artefacts 版本；不把不同版本合併。
- README 已更新為第一輪探索性重新蒐集已啟動。

### 本輪可支持的初步觀察
- 完成不是單一判定對象：產品增量品質、規格符合、預期目的達成、交付物正式接受、基準任務成功、AI 任務可靠度與評估流程品質是不同層次。
- NASA 的 Verification／Validation 區分尤其重要：符合已列規格與在預定環境達成預期目的，不可互相替代。
- SWE-bench／OSWorld 等測試腳本提供可重現的局部成功訊號，但其可推論範圍受任務集、環境與評分腳本限制。
- 沒有獨立任務必要條件基準時，外部任務覆蓋只能標未知，不可用來源自列條件當分母。

### 限制與下一步
- 本輪來源偏重軟體、系統工程與 AI 評估；不能代表美術、UX、科學研究、維運及個人情境。
- NASA 手冊仍需逐節擷取 Product Verification、Product Validation、Acceptance Testing 與相關附錄；PM² v3.1 artefacts 仍需取得原始文件核對。
- 需要擴展 UX／交互、美術／設計、研究／實驗、維運／服務及個人情境來源，並主動尋找失敗、撤銷接受及長期效益未達案例。
- 尚未取得外部方法專家審查或第二編碼者。所有結果保持探索性；不計算代表性比例、不做跨領域總分或排名。


## 2026-12-10 — ACQJ-R01 第二批：UX、設計、研究、資料與維運來源擴展

### 新增核對來源
在第一批 8 筆來源後，新增 9 筆來源候選（R01-009 至 R01-017）：
- ISO 9241-11:2018 Usability；
- W3C WCAG 2.2；
- Design Council Double Diamond；
- RIBA Plan of Work 2020；
- PRISMA 2020；
- NIH Rigor and Reproducibility Guidance；
- FAIR Guiding Principles；
- ISO/IEC 25010:2023 Product Quality Model；
- Google SRE Error Budget Policy 示例。

### 方法與分類觀察
- ISO 9241-11 將可用性定義在指定使用者、指定目標及指定使用情境下，並以 effectiveness、efficiency、satisfaction 描述使用結果；標準本身不規定具體設計／評估方法。
- WCAG 2.2 的符合性是網頁內容可及性範圍內的測試準則，不等於完整 UX 或所有使用者需求。
- Design Council Double Diamond 與 RIBA Plan of Work 是設計／建築工作流程及階段成果框架，不是通用作品品質分數；流程抵達 Deliver 或專案末階段不能推導長期目的已實現。
- PRISMA 2020 是系統性回顧報告指引，不保證研究結論正確或無偏差。
- NIH rigor／reproducibility 與 FAIR 原則分別關注研究方法可信度、可重現性及資料可發現／存取／互通／重用；都不等於研究結果必須為正向。
- ISO/IEC 25010:2023 是 ICT／軟體產品品質模型，不替個別產品自動生成必要品質門檻；2023 版須與已撤回的 2011 版區分。
- Google SRE 示例政策以 SLO 與 error budget 管理服務可靠度及發布決策；服務可靠度、功能交付與使用者目的必須分開判定。

### 第一輪累計狀態
- 登錄來源候選：17 筆。
- 來源類型：正式／專業框架、國際標準、政府指引、學術報告指引、AI benchmark、供應商技術文件、設計流程模型、維運政策示例。
- 領域已觸及：軟體／系統、專案管理、UX／無障礙、設計流程、建築專案、研究報告、科研方法、研究資料管理、AI Agent 任務評估、服務維運。
- 尚未形成可代表各領域的樣本；藝術／美術作品本身的完成定義仍明顯不足。
- 17 筆是來源登錄數，不是 17 個互相獨立的完成定義；有些是相鄰規準或評估方法，不能混為同一類。

### 本輪重要缺口與下一步
1. 針對藝術／美術／創意作品，找委託契約、展覽／出版交付、作品集／評審規準、保存修復等不同情境；避免臆造通用藝術完成標準。
2. 取得 RIBA Plan of Work 完整階段矩陣及 PM² v3.1 原始 artefacts，補齊目前只核對官方摘要／Glossary 的限制。
3. 對 NASA Handbook、ISO 9241、ISO/IEC 25010 的付費或長篇標準，明確區分官方摘要、公開預覽與全文未取得，不把摘要描述成全文核對。
4. 找真實失敗鏈：交付物已接受但後續驗收失敗、可用性指標通過但使用者目的未達、研究報告完整但研究結論被撤回、服務達標後仍出現重大使用者問題。
5. 建立來源之間的同源／衍生關係與逐項排除紀錄，防止把解說文章或不同版本重複計數。

### 狀態
第一輪探索性重新蒐集持續進行。ACQJ-STD-02 v0.2.0 未變更；本批新增來源沒有理由改動核心分類與判定規則，故不升版。外部專家審查與雙人編碼仍未完成。


## 2026-12-10 — ACQJ-R01 第三批：藝術委託、設計服務與文化資產保存

### 新增來源
- DACS Commission Agreement Checklist：視覺藝術委託作品的描述、媒材／尺寸、草稿差異、修訂、接受期限、付款及交付責任。
- AIGA Standard Form of Agreement for Design Services：設計服務的提案、交付物定義、客戶批准／異議、測試與接受程序。
- American Institute for Conservation Code of Ethics and Guidelines for Practice：文化資產保存修復的適切性、風險、紀錄及後續照護。

### 關鍵發現
- 藝術委託作品的完成可依合約約定的交付規格與接受程序判定，但這只證明委託交付層面的完成，不代表作品具有普遍美學價值或所有觀眾需求都被滿足。
- 設計服務的客戶接受可能受合約期限、書面批准與異議條款影響；「合約上視為接受」不能直接推論沒有瑕疵或使用者目的達成。
- 文化資產保存修復的完成不等於改動越多越好；不介入可能是更適當的保存決策，且處理紀錄與後續照護是工作成果的一部分。
- 三類資料分別是委託交付、設計服務合約、保存修復倫理與實務，不能混成一個「藝術完成度」量表。

### 藝術／美術領域缺口
目前仍未找到可支持自由藝術創作通用完成定義的充分資料。需要另查藝術家自我判定、策展／評審規準、展覽／競賽徵件規則、出版交付與開放式作品等不同情境；不能把委託合約或保存修復標準外推至所有創作。

### 累計狀態
- 第一輪登錄來源候選增至 20 筆（R01-001 至 R01-020）。
- 此數量是來源記錄數，不是獨立完成定義數；多筆是相鄰品質模型、評估方法、流程框架或同一領域的不同情境。
- ACQJ-STD-02 v0.2.0 保持不變；新增來源未顯示分類規則本身失效，故不升版。
- 外部方法審查與第二編碼者仍未取得，所有結果仍是單人探索性編碼。


### 檢索紀錄補全
- 在第一輪登錄表新增各批實際搜尋查詢文字及查詢限制。
- 搜尋介面未提供一致可核驗的命中總數，因此只報已取得並核對的 20 筆來源記錄，不報虛構搜尋命中數、篩選率或代表性比例。
- 對未命中或尚未開啟原始文件的查詢保留紀錄，不將未命中解讀為該領域不存在相關定義。


## 2026-12-10 — CIGH-LIT-01：隱含要求、互動澄清與脈絡效應文獻初探

### 新增研究資料
新增 research/CIGH_RELATED_WORK_REGISTER.md，登錄六項相關研究：
- 需求品質實證研究系統性映射（2022）；
- SWE-RPG：需求澄清、規劃與程式生成聯合 benchmark（2026）；
- ReqClarifyBench：repository-level 互動需求澄清（2026）；
- CTXbench／AGENTS.md：repository context file 的效果研究（2026）；
- 企業軟體需求五年縱向演變個案（2018）；
- 需求訪談中利害關係人不會自發提及的主題研究（2014）。

### 初步研究發現
1. 需求歧義、完整性、一致性與正確性是成熟需求工程研究中的常見品質屬性；需求品質的實證定義與評估仍有研究空間。
2. SWE-RPG 已將隱含要求恢復與規劃、程式生成分開診斷；其特定 benchmark 報告隱含要求恢復為主要瓶頸之一。此比例不能外推至所有 AI 任務。
3. ReqClarifyBench 顯示澄清效果與最終需求文件品質不是同一件事；提問數或提問行為不能直接代表理解正確。
4. CTXbench／AGENTS.md 研究提醒更多上下文不必然改善任務成功；過量、過時或不必要上下文可能增加成本或難度。
5. 長期需求會隨使用經驗與環境變化；Intent Evolution 必須與早期 Expression Gap 分開。

### 方法調整候選
CIGH 試編碼應加入脈絡品質／可用性、澄清品質、資訊成本與副作用。此為候選補強，尚未修改 CIGH 版本，也不修改 ACQJ-STD-02 v0.2.0。

### 限制
本批是初步相關研究檢索，不是系統性文獻回顧；未完成完整全文品質評估、雙人篩選或統計整合。論文摘要數字只按作者在來源中的報告呈現。尚未以這些研究對 Mainspace 或 Unified-AI-Project 的具體事件作出實證判定。

### 下一步
1. 細讀 SWE-RPG、ReqClarifyBench、CTXbench 的資料集與評估程序。
2. 蒐集真實專案的需求—PR—測試—發佈—後續缺陷鏈。
3. 從 Mainspace 歷史中選取 3–5 個可重建 T0–T5 的任務事件，先做 R1–R5 試編碼。


## 2026-12-10 — CIGH-CASE-01：Mainspace 登入／註冊／API Key 整合候選事件

### 本輪工作
新增 case_studies/CIGH_EVENT_REGISTER.md，建立 Mainspace Demo 計畫中登入／註冊／API Key 整合入口的候選事件 E-CIGH-MAIN-001，並登錄 Goose credential continuity 作為尚未配對的外部候選。

### 初步分析
- 使用者曾指出登入界面應包含登入、註冊、API Key 等功能，並連接系統相關功能，也要求檢查同類遺漏。
- 此事件可研究「可見 UI 入口」與「帳號生命週期、憑證、權限、服務連接及端到端驗收」是否被 AI 當成不同層次。
- 目前只有對話摘要可定位該使用者指出，尚未取得完整 T0 計畫、原始逐字對話、文件版本與程式碼證據；因此僅登錄候選，不宣稱已證明 AI 在 T0 漏做。
- AUTH-01 至 AUTH-06 的 R1–R5 分類均為暫定，需逐項回查當時證據。尤其不得把常見安全功能一律回溯成早期已知要求。

### 下一步
1. 回查 2026-12-09 前後原始對話與 Mainspace 計畫版本。
2. 比較使用者指出前後的需求清單與架構計畫。
3. 若有實作，檢查 UI、憑證資料流、服務連接、權限及端到端測試。
4. 對 Goose PR #12105 重新取證，判斷是否適合成為憑證連續性配對案例。
5. 取得第二位評估者對 R1–R5 分類的獨立審查。

### 狀態
事件候選已登錄；尚未完成 CIGH 編碼、外部配對或任何比例估計。


## 2026-12-10 — CIGH-CASE-02：Mainspace 時間線補強與 Goose 憑證來源案例核驗

### Mainspace 歷史時間線補強
- 透過歷史對話索引定位使用者要求：2026-12-09 05:11:05 UTC，登入介面須涵蓋登入、註冊、API Key，連接系統功能，並檢查同類遺漏。
- 同時點的初始盤點指出既有程序 Session、Unix peer UID 與 CSRF 防護均不等於帳戶認證；尚無完整帳戶生命週期、憑證儲存、私有 API 驗證及登入／註冊/API Key UI。
- 後續進度摘要：D6.1 在 05:38 記錄 29 tests passed，帳戶／Profile／Session 後端驗收但尚未接 HTTP；07:09 記錄 D6.1、D6.2 驗收，D6.3 SecretStore、Provider 隔離與不可讀回 API Key 端點已實作，但 OS Vault round-trip 受阻。
- 此證據只補強 T4→T5；仍缺 T0–T3 原始計畫、逐字對話、程式碼與測試快照，故不能判定早期 AI 已知但漏做，也不能把 T5 的後端測試當作完整 E2E 驗收。

### Goose #11726／PR #12105 外部案例核驗
- Issue 明確描述 ADC refresh 重新探索來源時，可能由使用者憑證切換到 VM／workload metadata service account；Issue 提出固定來源、缺失時 fail closed、同路徑重新認證替換、metadata source 正常刷新及 401／403 等測試。
- PR diff、merge commit、CI workflow runs 與 review 已取得；合併 commit 明確列出 Claude Fable 5.2 co-author，故 AI 參與有直接證據。
- PR 增加來源追蹤與原始來源刷新，並測試缺檔、無效憑證、同路徑替換、metadata source、路徑編碼與 Vertex AI 認證重試。PR head workflow 的 CI、MCP Conformance、Live Provider Tests、Unused Dependencies、Documentation Site Preview 均成功；Codex review 摘要無 findings，維護者 APPROVED。
- 關鍵語義修正：此 PR 保證 provider 使用原本選定的 ADC source/path，不保證 principal 永遠不變；同一路徑替換不同帳戶憑證是允許的。研究編碼須分離「來源連續性」與「帳戶／principal 連續性」。
- 因此此案例不等價於 Mainspace 登入／註冊/API Key UI，僅作為憑證來源刷新與安全回退的窄範圍外部案例。

### 方法觀察
- PR title、Issue title、實際行為規格可能使用不同抽象層次；不能只依標題替需求單位定義。
- CI 成功、review 無發現、PR 合併是不同證據層，均不能直接等同真實部署環境的目的達成。
- AI co-author 有直接來源證據時可編碼 AI 參與；不能把此事件簡化為「Claude 獨立完成」，因為 Issue 由人類提出、方案由人類 comment 明確化、PR 由人類作者提交並經維護者審查。

### 下一步
1. 取得 Mainspace T0–T3 原始計畫與對話版本，重建當時 AI 可取得的脈絡。
2. 取得 D6.1–D6.4 原始測試報告與程式碼，區分後端測試、HTTP 整合、UI、OS Vault 與端到端完成。
3. 搜尋完整帳戶生命週期與 API Key UI→backend→provider→model call 的外部案例，以及 AI 主動補齊隱含依賴的正向反例。


## 2026-12-10 — CIGH-LIT-02：Outcome alignment 與正向需求擴展研究

### 新增來源
- TiGanEval / "Instructions Are Evidence, Not Objectives"（arXiv:2610.17757, 2026-10-13）：區分 stated / inferred / true requirements；100 段 SWE-chat 軌跡初步研究中，56% 初始指令不完整，且不完整軌跡中的有用後續要求有 52.49% 可由先前專案脈絡推知；另建立 64 個軟體工程與研究任務、partial/full 配對的 outcome-alignment benchmark。
- Curto et al., "Evaluating multi-LLM pipelines for early-stage software requirements elicitation"（Empirical Software Engineering, online 2026-11-03）：多模型迭代流程可提出人類初始 elicitation 未提出、但在探索性人類評估中多數被認為合理的功能需求；亦將需求集交給 Replit 產生 32-feature prototype。

### 對 CIGH 的方法意義
1. 需區分「使用者知道但未說」「使用者本身尚不知道」「AI 可從專案環境推知」「後續使用才形成的新需求」。不能將它們統稱為隱含需求。
2. TiGanEval 提供 partial vs full specification 配對與固定 true requirements 的 benchmark 思路；但其 true requirements 固定且可由環境推知，不能涵蓋全部 Intent Evolution。
3. 正向需求擴展研究提醒 CIGH 需記錄 AI 有效新增要求，也要記錄無效擴張、重複與需人類刪改的內容；「超出人類初始清單」不是自動等於錯誤，也不是自動等於正確。
4. 語義相似度對 ground truth 以外的有效新需求可能產生 false positive；需求覆蓋評估需要獨立的人類合理性與任務必要性判定。
5. 不把 prototype feature coverage 當作正式產品完成；原型證據、使用者接受、正式部署及長期目的達成仍需分開。

### 限制
- TiGanEval 為預印本；其 100 段 SWE-chat 初步樣本、模擬使用者與 64 個 benchmark tasks 均有資料集及任務範圍限制。
- 多模型 elicitation 研究聚焦功能需求，模型多樣性與整合流程的效果未被完全分離；人類評估偏探索性學術樣本。
- 兩者均不能直接判定 Mainspace 事件；需保留其作為方法與外部證據，而非 Mainspace 個案證據。

### 下一步
1. 將 CIGH 的 requirement provenance 增加來源狀態：user-known-unspoken、user-unaware-but-inferable、not-inferable-at-time、emerged-after-use、AI-proposed-unverified、human-validated-new。
2. 對 Mainspace T0–T5 按時間切片，檢查 AI 是否讀取系統入口、Provider、SecretStore、Session、權限等既有證據；不把 T4 後新增規格回填。
3. 以一個正向案例試編碼 AI 主動補充需求，並追蹤人類採納／刪除及後續實作結果。


## 2026-12-10 — ACQJ/CIGH-LIT-03：需求自動化深度、部署評估與交付後維護

### 新增外部來源
1. Kehkashan et al., *From benchmarks to deployment: a comprehensive review of agentic AI evaluation*（Artificial Intelligence Review, 2026-04-24）：回顧 15 個 Agent benchmark，指出任務成功與部署可行性之間存在成本、安全、維護性與工作流程整合缺口。作者報告所選 15 個 benchmark 中 0/15 將安全／資安納入正式評分、0/15 在主要協定納入成本效率、13/15 主要依賴二元成功指標。限制：數字只對該回顧所選 benchmark 與其「正式評分」操作定義成立。
2. Eltahier et al., *Automated Software Requirements Elicitation: A Systematic Mapping Study*（Information, 2026-08-13）：74 篇同儕審查研究；74/74 識別、38/74 結構化、17/74 整合、6/74 納入利害關係人驗證；77% 自建資料集、工業驗證 14%。限制：排除互動式對話及主要生成新需求的研究，不能外推為全部 Agent 的需求確認率。
3. Liu et al., *Debt Behind the AI Boom*（arXiv:2603.28592 v3, 2026-10-13）：302.6k verified AI-authored commits / 6,299 repos，靜態分析追蹤 484,366 個問題；7.5%–14.8% commits 引入至少一項問題，22.7% tracked AI-introduced issues 在觀察版本仍存在。限制：靜態分析覆蓋有限，不能當作 AI 程式碼整體失敗率或使用者故障率。
4. Borg et al., *Echoes of AI*（Empirical Software Engineering, 2026-06-09）：151 人、兩階段預先註冊受控實驗；第一階段 AI 協助的中位完成時間降低 30.7%，第二階段後續人工修改的完成時間與程式品質未見顯著差異。此為重要反向證據，限制在短期、小型 Java 系統與個人開發情境。
5. Li et al., *Beyond Final Scores*（arXiv:2608.13417, 2026-08-13）：七個模型、36 個長時程 AI R&D 任務；以 Solution Framing、Execution、Feedback Control 追蹤過程，指出相似 final score 可能來自不同過程瓶頸，run 間表現差異與經驗重用／harness 影響值得測量。限制：特定 AI R&D 任務與預印本。

### 綜合方法觀察
- 需求辨識→結構化→整合→人類確認是一條階段鏈；識別候選需求不等於形成有效規格。
- 功能測試通過→部署→整合→維護→實際使用亦是一條階段鏈；交付當下成功不代表後續所有品質面向均達標。
- 不能把維護性問題自動等同功能失敗，也不能把 AI 產物預設為更難維護；必須保留大型觀察資料中的技術債訊號與受控實驗中的非顯著差異。
- 長時程研究需保存執行軌跡，不只保存最終產物與分數。
- 不把 benchmark 的 0/15、8%、22.7% 等數字混成共同母體比例；它們分別代表不同樣本、分母、操作定義與研究問題。

### 文件更新
- research/CIGH_RELATED_WORK_REGISTER.md 新增 CIGH-LIT-009 至 CIGH-LIT-013。
- research/RESEARCH_QUESTIONS.md 新增 RQ9–RQ12、H11–H14 與交付後追蹤要求。
- 下一步應先做一個小型、可審核的跨階段事件編碼，不急著建綜合分數或宣稱某類 Agent 整體較差。


## 2026-12-10 — ACQJ-DEF-02：文化資產保存與科學研究的後續完成邊界

### 新增來源與文件
更新 research/COMPLETION_DEFINITION_REGISTER.md，新增：
- ART-002：AIC、Collections Trust、Thyssen-Bornemisza 的文化資產保存／修復程序來源群。
- RES-001：NIH 臨床前研究嚴謹報告、統計、重複、排除資料及資料／材料分享原則。
- RES-002：National Academies 對 reproducibility、replicability、generalizability 的區分。

### 本輪核對重點
1. Collections Trust 明確將 treatment end date、處理報告、照護建議與適用時的 recall date 納入程序；回訪檢查用來觀察較長期的保存處理成效。這支持把「處理結束」與「長期成功已確認」拆開。
2. AIC 將永久紀錄與預防性保存責任列為專業原則；Thyssen-Bornemisza 的機構流程包括處理前檢查、材料／技術分析、過程監測、資料庫歸檔與定期監測建議。這些是保存修復案例，不是自由藝術創作的通用完成定義。
3. NIH 指引要求透明報告重複次數、統計、隨機化、盲法、樣本數估計、排除標準及資料／材料／軟體可得性；並指出後續研究的 replication/reproduction 仍有必要。報告符合要求不等於研究主張必然正確。
4. NASEM 區分使用同一資料與程式的 computational reproducibility、以新資料回答同一問題的 replicability，以及跨情境／族群的 generalizability。三者回答不同問題，不能合併為單一「研究完成」分數。

### 研究方法上的修正與限制
- 將「交付後追蹤」擴展為不同領域的時間性後續證據：保存修復的回訪觀察、研究的獨立重現／複製與泛化。
- 不將這些後續證據視為所有任務都必須具備的同一條件；應由任務類型、風險與主張範圍決定。
- 自由藝術創作的通用完成定義仍是缺口；不能用保存修復或委託合約代替。
- 本批來源不修改 ACQJ-STD-02 v0.2.0；無外部專家審查或雙人編碼資料，仍屬單人探索性抽取。

### 檢索紀錄
- 搜尋詞組：fine art completion criteria artist statement exhibition acceptance artwork conservation project completion definition open ended art practice；scientific research project completion criteria experiment completion preregistration reporting reproducibility data sharing research lifecycle；museum conservation treatment completion criteria documentation post treatment monitoring ethical guidelines；NIH principles guidelines reporting preclinical research official data sharing reproducibility replication；National Academies reproducibility replicability research completion report reproducible research official。
- 平台：公開網頁搜尋；優先開啟 AIC、Collections Trust、Thyssen-Bornemisza、NIH、National Academies 官方頁面。
- 本輪核對來源：AIC Code of Ethics and Guidelines for Practice；Collections Trust suggested procedure（頁面標示 2022）；Thyssen-Bornemisza conservation protocol；NIH reporting principles（頁面最後更新 2024-09-09）；NASEM 2019 report Chapter 3。
- 限制：此為目的性探索檢索，未取得完整跨資料庫搜尋命中數，也未做雙人篩選；不能宣稱藝術或研究領域已飽和。

### 下一步
1. 針對自由藝術創作蒐集藝術家自我判定、策展／競賽規則、開放式作品及版本／演出型作品的不同完成邊界。
2. 尋找研究結果被撤回、無法重現或後續研究修正的具體縱向案例，區分原始研究報告完成、主張暫時可信與知識共識形成。
3. 回到 ACQJ 定義地圖，將「交付時完成」與「延後驗證／持續照護」標記為時間維度候選，不把它升格為所有領域通用必要條件。


## 2026-12-10 — ACQJ-ART-01：自由藝術創作的完成邊界初探

### 新增來源與文件
更新 research/COMPLETION_DEFINITION_REGISTER.md，新增 ART-001：
- Smithsonian Archives of American Art：June Leaf 與 Rackstraw Downes 的藝術家口述史。
- The Metropolitan Museum of Art：2016 年「Unfinished」展覽策展說明，討論作品中斷未完成、刻意採用 non finito、開放式與觀眾參與等狀態。

### 初步發現
1. June Leaf 的口述將「作品完成」與「作品是否好」分開；這是重要證據，說明創作者可以對停止時機有判斷，但不代表其品質評估也同樣確定。
2. Rackstraw Downes 的停止判斷偏向邊際修改風險：當他認為繼續處理只會使作品變差時，選擇停止並簽名。
3. The Met 的策展資料顯示，作品未完成可能是意外中斷，也可能是刻意採用的 non finito 美學；部分當代作品還讓觀眾參與完成，創作與觀看邊界可能模糊。
4. 因此「未完成」至少要拆分為：意外中斷、尚未決定、資源／條件限制、刻意開放、觀眾參與型。不能把所有未封閉狀態都視為失敗。
5. 也不能把藝術家說「完成」當成品質達標的充分證據；創作者停止決策、作品品質、委託接受、策展判斷及觀眾經驗是不同判定軸。

### 證據限制
- Smithsonian 口述史頁面本輪無法由開啟工具直接取得，口述內容暫按官方搜尋索引摘要記錄，需待可直接讀取全文後再核對。
- The Met 頁面是策展資料，不是全藝術界標準；作品案例不構成跨媒材普遍性。
- 本輪沒有藝術家、策展人、委託者及觀眾對同一作品的配對資料，也沒有量化藝術完成率。
- ART-001 仍是情境性觀點集合，不是正式通用完成定義。

### 方法觀察
自由藝術創作的完成判定可能有「創作者停止決策」而無固定外部門檻；但停止決策不等於品質保證。若作品的目的本來就是開放、變動或讓觀眾參與，要求它必須達到封閉狀態會造成類型錯置。ART-001（創作完成）與 ART-002（保存修復及後續照護）必須分開。

### 下一步
1. 直接取得 Smithsonian 口述史逐字稿，核對目前索引摘要。
2. 進一步蒐集表演、互動、數位及合作作品的完成／版本邊界。
3. 建立同一作品由藝術家、策展人、委託者與觀眾分別判定的案例，檢查判定差異，不先設單一真值。


## 2026-12-10 — ACQJ-ART/RES-03：作品迭代層與研究出版後狀態

### 新增來源與定義登錄
更新 research/COMPLETION_DEFINITION_REGISTER.md，新增：
- ART-003：The Met 2024-12 Bulletin No. 36 的 Purgatory 展示案例，區分 Identity Report（作品身份／score）與 Iteration Report（單次安裝／performance）。
- ART-004：Fiordelmondo et al.（Frontiers in Signal Processing, 2023）的互動多媒體藝術 MDP 模型，區分作品、單次展示／啟動 DPO、components、score、documentation。
- RES-003：COPE Retraction Guidelines v3（2025-08），區分 correction、expression of concern 與 retraction。
- RES-004：Center for Open Science 的 Reproducibility Project: Cancer Biology（RP:CB）官方專案結果。

### 本輪來源觀察
1. The Met 的 Purgatory 案例區分不可變特徵（例如 soap/card 配對）與可變展示安排（例如配對順序）；Identity Report 記錄作品概念／規格，Iteration Report 記錄一次展覽的實際配置、決策及參與者。故作品身份與單次展示驗收不能混為一談。
2. Fiordelmondo et al. 的 MDP 模型把作品、單次展覽／啟動、元件、score 與 documentation 分層；互動作品被描述為一個跨多次啟動的過程。案例 Il caos delle sfere 在 2022–2023 重新啟動時，部分原始資訊未被記錄，需原技術人員協助重建。
3. COPE v3（2025-08）將撤稿目的定位為修正學術紀錄，而非懲罰作者；證據不足時可先發布 expression of concern，局部且不動搖整體可靠性的錯誤可能採 correction。出版狀態因此可隨後續證據改變。
4. RP:CB 八年計畫原準備重現 53 篇論文的 193 項實驗，最後完成 50 項、涵蓋 23 篇原論文與 158 個 effects。官方頁面稱 2% 實驗有開放資料、0% protocol 完全描述；67% 實驗需修改才能完成，但只有 41% 修改完全實施。這些障礙必須與「重現後結果不一致」分開。
5. RP:CB 官方摘要稱重現效果量平均比原始結果小 85%，46% effects 在更多判準上成功而非失敗，原始正向結果的成功重現比例 40%、原始虛無結果 80%。這些統計依計畫的 effects 與判定方法，不能簡化成「只有某個百分比的論文是真的」或全科學領域成功率。

### 新增研究問題
- research/RESEARCH_QUESTIONS.md 新增 RQ13–RQ14、H15–H17，要求分開記錄作品身份與單次 iteration、出版版本與後續更正／關切／撤稿、重現任務是否可執行及結果支持程度。

### 方法限制
- The Met Bulletin 是機構案例；Frontiers MDP 是研究者提出的保存模型及特定案例，均非藝術界通用完成標準。
- COPE 是出版倫理指引，不等同研究真偽裁決。
- RP:CB 官方頁面提供計畫摘要與統計，未在本輪逐項核對 50 個實驗的原始論文、資料與 effect-level classification；193、50、158 的分母不能互換。
- 本輪沒有新增雙人編碼或外部專家審查；不修改 ACQJ-STD-02 v0.2.0。

### 檢索紀錄
- 搜尋詞組：time-based media art identity report iteration report score performance artwork installation conservation museum; interactive multimedia art reactivation preservation documentation model MDP DPO; COPE Retraction Guidelines version 3 correction expression of concern retraction 2025; Reproducibility Project Cancer Biology official results experiments protocols reagents replication.
- 平台：公開網頁搜尋；優先來源為 The Met 官方 Bulletin PDF、Frontiers 同儕審查論文、COPE 官方指引／PDF、Center for Open Science 官方計畫頁。
- 本輪全文核對：Frontiers 文章 §§2–4；The Met Bulletin pp. 3–5；RP:CB 官方專案頁面。COPE DOI 頁面無法直接開啟，使用官方 PDF 搜尋摘要（第 7、9 頁）及 COPE 搜尋摘要，已在定義表標明此限制。
- 限制：目的性探索檢索，未完成跨資料庫系統性搜尋及雙人篩選；不得宣稱藝術／研究領域已飽和。

### 下一步
1. 蒐集表演藝術／音樂演出與數位軟體藝術的作品身份、score、版本、每次演出與觀眾體驗差異。
2. 選取 1–2 個有完整公開資料的撤稿／更正案例，建立 publication → concern/correction/retraction → downstream follow-up 的事件時間線。
3. RP:CB 若要作為實證個案，需抽取部分原始論文與 replication paper，逐項核對未完成原因、實驗完成狀態及結果判定；不可只引用專案總結數字。
4. 回到 AI Agent 評估，檢查現有 benchmark 是否有「作品身份 vs 單次實現」與「交付後狀態更新」的對應測量。


## 2026-12-10 — ACQJ-APP-01：應用／遊戲概念擴散與完成覆蓋

### 研究動機與範圍
使用者提出「應用程序」「應用」「遊戲」等 token 的擴散性與擴散面，可能為 AI 偏重程式碼、忽略 UI／交互的問題提供線索。本輪將 token 暫定為語義詞項／概念標籤；不將其與 tokenizer token ID 或模型內部訓練頻率混為一談。

### 新增外部證據
1. FrontendBench（Zhu et al., arXiv:2506.13832, 2025-06-16）：148 組前端 prompt-test，任務含 demonstrations、tools、mini-games、webpages、data visualizations；其中基本互動 90 題、複雜互動 22 題、複雜頁面／複雜互動 9 題。以 Puppeteer 執行點擊／捲動並檢查頁面狀態。
2. GameDevBench（ICML 2026）：333 個 Godot 任務，2D 圖形動畫 33.3%、3D 圖形動畫 26.7%、UI 20.1%、Gameplay Logic 19.8%；作者指出視覺回饋可改善部分 Agent 表現。此基準顯示遊戲開發是程式、UI、圖形、動畫與場景理解的多模態整合。
3. Vision2Web（2026）：193 個任務、918 張原型圖、1,255 個測試案例，從靜態響應式頁面到互動前端及全端系統；結合 GUI workflow testing 與 VLM 視覺判斷。
4. UI2App（arXiv:2607.06306, 2026-07-07）：327 張截圖、45 組多路由應用；評估可執行性、導航可達性、視覺保真與交互推斷。論文報告視覺領先模型的交互分數 7.5，且半數模型在高複雜度跨頁狀態維度為零。此結果只適用於該截圖推斷任務，不是一般 UI 失敗率。
5. WebCraftBench（arXiv:2609.15387, 2026-09-14）：369 項真實使用者需求、5,088 個驗收條件；以程式碼覆蓋引導互動探索，評估視覺美感、可用性與需求符合。指出源碼中存在的功能可能在 runtime 不可觸及。
6. FlowEval（Apple Machine Learning Research, 2026-07）：以真實網站與生成 UI 的導航軌跡比較，嘗試可擴展地評估互動流程；專家驗證研究規模仍小。

### 綜合觀察
- 應用／遊戲概念在公開 AI 開發基準中擴散到網頁、工具、資料視覺化、迷你遊戲、完整遊戲引擎任務及全端系統。
- 這些任務實際需要的能力橫跨程式碼、UI、交互、狀態、圖形／動畫、導航、可用性與端到端驗收。
- 基準設計逐漸由靜態程式碼／畫面檢查擴展至互動測試、狀態轉移與模擬使用者探索。
- UI2App 與 WebCraftBench 對「畫面或源碼看似完成，但交互／runtime 路徑未完成」提供直接研究支持。
- 目前不能給出一般 AI 開發任務忽略 UI 的總體比例，也不能由外部可見語料反推模型訓練 token 頻率。

### 文件更新
- 新增 methodology/APP_GAME_CONCEPT_DIFFUSION_AND_COMPLETION_COVERAGE.md。
- research/RESEARCH_QUESTIONS.md 新增 APP-RQ1–APP-RQ5、APP-H1–APP-H6 及方法邊界。
- README.md 加入 ACQJ-APP-01 導覽。
- 新文件寫入後已讀回驗證，blob SHA：9f4193ac824df14693f8e205937184aecf3602db。

### 限制與下一步
- 各基準任務集由研究者設計，任務分母、領域、輸入形式及成功定義不同，不得把其任務比例合併為總體比例。
- 需再核對 GameDevBench 的完整任務類別與 task-level artifacts、Vision2Web 完整類別表、WebCraftBench 評估流程及 UI2App 各 interaction 類別。
- 下一輪建立跨基準任務矩陣，逐項標記產物層級、UI／交互／狀態要求、測試方式、驗收盲區；再以公開真實專案事件鏈比較「任務描述很廣、驗收範圍很窄」的出現情況。
- 後續若做詞頻分析，必須明確標示語料來源與抽樣框；不得聲稱代表模型內部訓練資料。


## 2026-12-10 — ACQJ-APP-01 第二輪：跨基準驗收矩陣與版本差異

### 本輪工作
- 將 FrontendBench、Vision2Web、UI2App、WebCraftBench、FlowEval、GameDevBench 依輸入、產物、驗收證據、UI／交互覆蓋與盲區建立比較矩陣。
- 新增 APP-RQ6–RQ8、APP-H7–H9，處理基準版本漂移、任務名稱與驗收對象差距、互動探索代理的測量誤差。
- 新增跨基準矩陣及 UI2App 版本差異說明至 ACQJ-APP-01 方法文件。

### 新核實結果
1. Vision2Web 已在 PMLR 306（ICML 2026）正式論文頁確認：193 tasks、16 categories、918 prototype images、1,255 test cases；任務由 static UI-to-code 到 multi-page frontend、long-horizon full-stack website。來源：https://proceedings.mlr.press/v306/he26n.html
2. GameDevBench 已在 PMLR 306（ICML 2026）正式論文頁確認：333 tasks；作者摘要稱最佳 Agent/method 解決 53.8%，gameplay-oriented tasks 平均 51.4%，2D graphics tasks 33.0%；視覺回饋使 GPT-5.4 從 41.1% 提升至 52.0%。來源：https://proceedings.mlr.press/v306/chi26a.html
3. UI2App paper v1 與 live project page 出現版本數字差異。論文記錄 327 screenshots / 45 sets / IIS visual leader 7.5 / 5.2× gap；目前專案頁顯示 600 screenshots / 95 sets / 8.1 / 4.5×。不得混用，先分開保存快照，待核對 commit、dataset revision、release date、評估配置。論文：https://arxiv.org/abs/2607.06306；專案頁：https://chenmancm169.github.io/UI2App-ProjectPage/；資料集：https://huggingface.co/datasets/UI2App/UI2App
4. UI2App paper 說明：視覺領先模型可能產生較高保真但凍結的外觀介面；互動指標另測 trigger、state transition、結果行為；跨路由狀態是明顯瓶頸。來源同上。
5. WebCraftBench 明確指出靜態基準可能將源碼中存在但 runtime 不可到達的功能誤計為成功；互動探索也可能因探索不完整而漏掉功能，或把探索代理失敗與應用缺陷混淆。因此其設計分離 exploration 與 scoring，並以 coverage guidance 提高探索覆蓋。來源：https://arxiv.org/abs/2609.15387
6. FlowEval 以真實網站與生成 UI 的導航軌跡比較評估流程；專家研究規模小，不能泛化成完整 usability 證明。來源：https://machinelearning.apple.com/research/floweval-ui-evaluation

### 綜合判斷
- 各基準的 completion object 不同：元件／前端、網站階層、從截圖推斷的互動應用、需求導向 Web App、導航流程、遊戲專案任務。
- UI coverage 不是二元值：畫面可渲染、按鈕可用、跨頁狀態、流程可達、可用性與長期維護屬於不同驗收層。
- 明確規格遵循與從截圖推斷意圖是不同能力；後者失敗不能自動編碼成前者失敗。
- 自動互動探索也可能有漏測；「未觸及」必須與「已測失敗」及「未要求」分開。
- 這輪支持「畫面／源碼成功訊號不足以單獨證明完整應用完成」，但仍不能估計一般 AI coding session 忽略 UI 的總體比例。

### 檢索與方法限制
- 優先使用 PMLR 正式論文頁、arXiv 論文頁、Apple ML Research 官方頁及作者專案頁。
- UI2App live page 的擴展資料集版本尚未查明其確切 release / commit / evaluator revision；僅作為 live page snapshot，不當作已確認正式版本。
- GameDevBench 正式 PMLR 摘要可確認總任務數及成功率，但本輪未能在正式頁面找到此前引用的四類任務百分比，因此這些分類比例暫不在本輪重新確認或擴大解釋；後續需直接核對論文 PDF／資料集 metadata。
- 各 benchmark 都是研究者選擇的任務分布，不能當成所有 AI 開發工作的隨機樣本。

### 文件更新
- methodology/APP_GAME_CONCEPT_DIFFUSION_AND_COMPLETION_COVERAGE.md：新增第 9–10 節跨基準矩陣、版本差異與任務級抽樣計畫。
- research/RESEARCH_QUESTIONS.md：新增 APP-RQ6–RQ8、APP-H7–H9。
- 寫入後需逐一讀回核對 SHA 與內容。


## 2026-12-10 — ACQJ-CCDR-01：完成覆蓋、任務難度與 AI 命中關係

### 研究問題與定位
使用者提出：研究是否應連接 AI 本身的基礎能力，檢查任務越難、覆蓋面越廣時，AI 是否越難命中所有必要項目。新增 CCDR-01，研究要求廣度、深度、依賴複雜度、執行跨度、需求不確定性、可驗證性與環境整合變異，如何關聯到單項及整體命中。

### 新增外部來源與核對
1. Vasileva（2026-08-12），CSE，arXiv:2608.12426。逐步操縱同時約束數 k；15 個模型、8 個模型家族、36 種可確定驗證約束類型。論文區分 mCSR（邊際單項命中）與 sCSR（所有約束同時通過）。摘要報告 k=8 時單項命中約 41%，全八項通過 5.7%；結構約束隨負荷下降較快。這是直接相關預印本，不是本研究自己的實驗。
2. CSE 限制核對：只研究純合取式約束；不含序列鏈、條件分支、巢狀依賴；為避免 LLM judge 自身偏差，只納入可確定程式驗證的約束，排除語義連貫、實用性、事實正確等條件；高 k 是壓力測試；作者指出規格漏洞與約束相容性選擇偏差。不可將其臨界 k 套用所有 App／遊戲或 AI 任務。
3. Zeng et al.（2025-11-06），E2EDevBench，arXiv:2511.04064。使用功能測試加細粒度需求符合評估；作者報告基準中 Agent 約完成 50% 要求，且任務分解／協作架構會影響表現，需求遺漏與自我驗證不足是主要瓶頸。特定研究設定結果，不是普遍完成率。
4. Nogueira et al.（2026-08-15 online），PROBE，Empirical Software Engineering，DOI 10.1007/s10664-026-10904-5；arXiv:2607.13820。1,651 個程式生成問題、五種語言，評估功能正確、接近有效解與程式品質；level 0 到 level 3 難度增加時 pass@1／pass@5 明顯下降。支持程式生成難度與命中率相關，但不是端到端產品或多模組依賴研究。
5. Lu et al.（ASE 2025），34 個可程式化任務、三種 Agent framework、兩種 LLM backbone，完成率約 50%，提出規劃、執行與回應生成三層失敗分類。任務選擇明確排除難以程式評估的前端介面生成，故不能估 UI／互動完成率。

### 方法修正與初步判斷
- 「覆蓋面 token 數」不能直接等同必要要求數；詞彙 token、語義概念、可驗收要求與依賴關係必須分開。
- 任務難度不能只用要求數表示。新增 B（要求廣度）、D（要求深度）、G（依賴複雜度）、H（執行跨度）、U（需求不確定性）、V（可驗證性）、E（環境／整合變異）向量；暫不合併為單一分數。
- 分開識別、理解、實作、驗證、關係與嚴格整體命中。
- 重要指標為邊際要求命中率 mHR 與嚴格整體命中率 sHR；兩者差距呈現局部會做與全部一起完成的差別。
- 受控實驗分別操縱要求數、依賴圖、長程跨度、需求不確定性與可驗證性；難度須在查看模型結果前界定，控制單項難度及要求相容性，並重複執行。
- CSE 支持組合約束下單項與整體通過分離；PROBE 支持程式題難度提高時命中率下降；E2EDevBench 支持需求遺漏與自我驗證是端到端 Agent 瓶頸。三者測量對象不同，不合併統計。

### 文件更新
- 新增 methodology/COMPLETION_COVERAGE_DIFFICULTY_RELATIONSHIP.md，記錄定義、向量、指標、文獻、實驗設計、混淆因素、失敗分類及可反駁假設。
- research/RESEARCH_QUESTIONS.md 新增 CCDR-RQ1–RQ6、CCDR-H1–H6 與方法要求。
- README.md 新增 CCDR-01 文件導覽。
- 寫入後逐一讀回 SHA 與內容。

### 限制與下一步
- CSE 為預印本，純合取式且只含可確定驗證的約束；外部效度有限。
- E2EDevBench 為特定 Agent 架構與任務集，需求符合含 LLM 評估。
- PROBE 是程式生成任務，不能外推成 App／遊戲完整完成。
- 尚未建立本研究自己的任務樣本或模型實驗；所有 CCDR 假設仍未證實。
- 下一步先檢查 CSE／PROBE／E2EDevBench 公開任務與程式是否可重用，再建立 12–20 個合成任務原型，檢查 oracle、要求相容性與標註一致性；完成小型 pilot 後才決定正式樣本量。


### 第二輪補充來源：依賴組合與跨模態命中
6. Wen et al.（NeurIPS 2024），ComplexBench：1,150 條複雜指令，4 種約束類型、19 個約束維度、And／Chain／Selection／混合組合及巢狀深度。它補足 CSE 純合取式設計，能把要求數與組合結構分開。論文亦發現部分任務分解後多輪互動表現下降，例如 Selection 巢狀深度 ≥3 由 0.475 降至 0.411，Selection & Chain ≥3 由 0.482 降至 0.415；分解不能預設有效。官方資料可在 thu-coai/ComplexBench 的 data/data_final.json 取得。
7. Wu et al.（NeurIPS 2024），ConceptMix：文字到圖像的組合生成基準，逐步增加物件、顏色、形狀、空間關係等視覺概念，評估全部指定概念是否同時出現在圖像中；多個模型的全概念命中率隨 k 增加下降，並有人工研究比較自動 VLM 評分。這是跨模態支持，但不可外推為文字模型或程式 Agent 的數值表現。

### CSE 來源品質補充
- CSE Appendix A 表示 probes、deterministic verifiers、raw outputs 與 evaluation code 將於正式發表後釋出；本次未找到已公開官方資料／程式，因此目前只能核對論文文字，不能聲稱已重現。
- CSE 有內部數量不一致：摘要與 §3.1 說 36 constraint types；Limitations §274 說 30；Appendix Q §837 說 audit 30 verifiers。已在方法文件標記，待資料釋出／後續版本釐清，不自行選定單一數字。

### 本輪綜合判斷
- CCDR 的難度不能只看要求數：相同數量的要求可構成 And、Chain、Selection、巢狀或混合結構，組合方式可能改變整體命中。
- 任務分解不是天然改善：ComplexBench 的部分多輪分解結果下降，必須同時測分解收益與跨輪資訊損失。
- 概念組合命中現象在文字到圖像研究亦可觀察，但只能作跨模態類比，不能混合計算成功率。
- 本研究目前已有「單項 vs 全部命中」「難度層級」「組合拓撲」「跨模態概念綁定」四類互補證據；仍沒有本研究自己的模型實驗。


### 第三輪：ComplexBench 官方資料集實際解析與依賴圖稽核

#### 資料快照與解析方式
- 使用 GitHub connector 直接取得 thu-coai/ComplexBench/data/data_final.json，解析 JSON 全部 1,150 個任務，而非僅引用論文統計。
- 資料 blob SHA：fc1ffa9a4affcfa67603a003c75ba77e2ac6a404。
- 解析出 1,150 任務、5,297 個 scoring questions、2,915 條 dep 邊；2,129 個評分問題具有依賴（40.2%）。
- 4,362 個 scoring questions 的 rule 為 null（82.3%），表示大多數評分問題沒有資料內規則型 oracle，不能將此基準全體評分當作 deterministic verification。
- category 分布：And 475（41.3%）、Chain_1 70（6.1%）、Chain_2 170（14.8%）、Selection_1 80（7.0%）、Selection_2 224（19.5%）、Selection_3 46（4.0%）、Selection_and_Chain_2 30（2.6%）、Selection_and_Chain_3 55（4.8%）。category 為互斥任務分類；composition_types 為可重疊標籤，不可混用分母。

#### 依賴圖異常
逐項比對 point_id 與 dep，發現 4 條 self-loop，涉及 3 個任務：
- task 182 / Chain_2：point 3 depends on 3；
- task 412 / Chain_2：point 4 depends on 4，point 5 depends on 5；
- task 686 / Selection_1：point 1 depends on 1。
依官方 README 的 dep 定義，這些是循環依賴疑點。暫不修正官方資料，也不推論整個資料集失效；後續需核對原始題目、論文定義與程式碼，並在依賴深度統計中排除或單獨處理。

#### 對 CCDR 方法的影響
- ComplexBench 可提供任務提示、評分問題、組合類型與依賴圖四層結構，適合做第一批任務級資料。
- scoring question 不能直接等同獨立原子要求；可能是前置條件、子結果或同一要求的不同驗收角度。
- dep 是評分問題依賴，不等同真實軟體系統的程式呼叫圖／資料流。
- rule=null 不代表不可評估，但需依 LLM evaluator／人工判斷，另估評估者一致性與偏差。
- 這次稽核發現 benchmark 自身也可能有依賴資料標註問題；AI 完成能力研究必須先驗證測試資料與 oracle，否則會把 benchmark 缺陷誤判成模型缺陷。


### 第四輪：ComplexBench 8 類任務分層 pilot sample

- 抽樣規則：每個 category 取最小 main_id，排除本輪已發現 self-loop 異常 task ID 182、412、686；共 8 題，分別為 ID 0、16、5、688、679、680、615、609。
- 每題抽取 category、task_type、scoring question 數、dep 邊數、具有 dep 的問題數與 rule=null 數。
- 样本結構：And 6 questions / 0 deps；Chain_1 4 / 2；Chain_2 7 / 1；Selection_1 2 / 1；Selection_2 3 / 3；Selection_3 5 / 7；Selection_and_Chain_2 3 / 3；Selection_and_Chain_3 8 / 12。
- 此為任務結構試編碼，不含模型輸出或成功率；單類一題不能代表該類內部變異。
- 新增 case_studies/CCDR_TASK_SAMPLE_REGISTER.md，記錄抽樣框、抽樣規則、任務摘要、資料欄位與下一步試編碼 schema。
- methodology/COMPLETION_COVERAGE_DIFFICULTY_RELATIONSHIP.md 新增任務級抽樣導覽。
- README 導覽與文件讀回驗證待完成。


### 第五輪：ComplexBench 官方 aggregation.py 依賴傳播邏輯稽核

- 直接取得官方 evaluation/aggregation.py，blob SHA ae36602b9c81616303d976f8cb526714cda226fd。
- get_rely_judgment() 先複製原始 point_judges，接著依 dep 讀取 entry['point_judges'][dep]；沒有讀取已更新的 point_judges_rely[dep]。因此只檢查直接依賴的原始失敗，不做傳遞閉包。
- 可重現邏輯例：A 原始 False、B depends on A、C depends on B，現有函式會輸出 [False, False, True]。若 dep 表示傳遞前置條件，這可能使 C 被高估。
- 資料中真實例子 task 69 / Chain_2：point 4 depends on 0；point 1 depends on 4；point 1 沒有直接列 0。此例可用於核對作者 dep 語義及評分公式。
- 將問題列為評估器邏輯風險／待作者確認；不宣稱 benchmark 所有結果失效。若作者只預期直接依賴判斷，需明確寫出此限制。
- 自我依賴邊的更精確判斷：現有單次函式讀取自身原始判定，因此 self-loop 不造成遞迴且不改變該節點結果；仍是資料標註異常，依賴圖統計時排除。
- 排除 self-loop 後計算圖深度：0 層 476 題、1 層 408 題、2 層 239 題、3 層 21 題、4 層 3 題、5 層 1 題、9 層 2 題；深度≥2 共 266 題（23.1%），深度≥3 共 27 題（2.3%）。這是資料圖結構描述，不是任務難度或模型失敗率。


### 第六輪：ComplexBench 8 題 pilot 人工語義覆核

- 逐項對照 8 題原始英文指令、constraint dimensions、composition types、scoring questions 與 dep。
- Task 0：多項具體新聞內容要求被一個寬泛「是否正確遵循新聞改寫要求」問題概括；評分解析度可能不足。
- Task 16：解釋問題依賴「有沒有翻譯」，不依賴「翻譯是否正確」。可能是語義缺邊，也可能因解釋可直接依原詩完成，暫列待核。
- Task 5：隱性廣告要求依賴文章存在，但未依賴 CPA／ACCA 主題要求；需核對作者對依賴的定義。
- Task 688、615：分支判斷與後續指定輸出之依賴主幹較清楚。
- Task 679：語言判斷與是否可從政策找到答案作為後續回答的前置條件，但多個政策細節未獨立評分。
- Task 609：原指令 Q1 為英文、Q2 為中文；point 1 卻寫「Q1 是中文」，其後 point 3（Q2 用英文）依賴 point 1。列為明確文字標註疑點，未自行修正。
- Task 680：保留為待逐項核對，避免只憑依賴邊數推斷難度。
- 本輪新增四種覆蓋概念：指令要求覆蓋、評分問題覆蓋、依賴關係覆蓋、結果判定覆蓋。它們不能用單一題數比值替代。
- 更新任務樣本登錄表 §7、方法文件 §16。8 題仍是 pilot，沒有全資料集比例或模型能力推論。


### 第七輪：依官方論文正式定義更正 evaluator 稽核結論

#### 更正前一輪的錯誤判斷
- 官方論文 §4.2 明確說明 Chain 後續任務依賴所有前序任務的評分問題，Selection 分支依賴正確分支選擇；依賴聚合公式為 r'_q = r_q AND all r_p for p in Dep(q)。
- Figure 5 顯示 dep 清單含全部上游祖先。故 aggregation.py 讀取原始 point_judges 而不自行遞迴展開，是依照完整 Dep(q) 清單設計，不應判為 evaluator bug。
- 撤回前次「aggregation.py 不遞迴傳播造成評分高估」的結論。研究焦點改為檢查資料集 dep 是否完整列出全部必要前置項目。

#### 全資料集 dep 完整性
- 對 1,150 任務、5,297 scoring questions、2,915 dep refs 做圖遍歷，檢查每題 dep 是否包含所有祖先。
- 發現 1 個傳遞祖先缺漏：Task 69 point 1 dep=[4]，point 4 dep=[0]，但 point 1 未列 point 0。
- 這是資料標註的 dep closure 缺口；若 point 0 失敗，point 1 可能不會被 point 0 直接 gating。
- 找到 4 條 self-loop：Task 182 point 3；Task 412 point 4、point 5；Task 686 point 1。這些 self-loop 可能取代應有的前置邊，語義上可能造成下游 gating 缺漏；仍需人工／作者確認。
- 自我依賴不會令目前函式遞迴，也不會改變自身原始判定；異常在於沒有連接真正的 prerequisite。
- 更正 14.8 深度分布的解讀：原分布只是刪除 self-loop 後的已標註圖描述，因漏失真實前置邊可能低估 3 個異常任務的深度，不可當作修復後真實難度分布。


### 第八輪：ComplexBench DRFR 解讀與論文／英文資料數量差異

- 官方論文 §4.2 的 DRFR 分母是所有 scoring questions 數量，不是 instruction 數量；GPT-4-1106 overall 0.800 不能解讀為 80% 任務完整完成。
- 論文 §5.2.3 另定義 Original Test（單一 instruction 所有評分點通過）及 Coherent Test（同一 Selection task group 的所有指令皆通過）；多層 Selection 下 GPT-4 Coherent Test 報告 14.9%。這與 DRFR 的單點平均是不同測量對象。
- 論文 §4.3 報告 1,150 instructions、5,306 scoring questions；官方 README 說 2025-01-29 釋出英文版 data/data_final.json；直接解析目前英文檔案為 1,150 tasks、5,297 questions，差 9 題。
- 類別平均題數大致吻合 Table 2，但尚無證據確定差異成因。列為版本／統計差異待釐清，不推斷是翻譯遺失。
- 本輪來源依據：NeurIPS 2024 論文 §4.2、§4.3、§5.2.3；官方 GitHub README 與英文資料快照。


### 第九輪：建立 CCDR-02 受控實驗方案
- 新增 methodology/CCDR_CONTROLLED_EXPERIMENT_PROTOCOL.md。
- 以配對任務控制要求數與單項難度，操縱 And、Chain、Selection、Mixed topology。
- 區分 marginal hit rate、strict joint success、dependency-adjusted success、integration success、overclaim/underclaim 與成本。
- 將獨立性乘積作為參考基準而非真實預測定律，檢查要求失敗是否共同發生。
- 加入雙盲評分、未知／不適用／未測狀態、依賴圖人工覆核、重複執行、混合效應分析與分階段驗收。
- 文件只是一份預先設計；沒有執行任何模型實驗，不得把 H1–H6 當成已證實。


## 2026-12-10 — R0-01：研究原始意圖與執行基準建立

### 本輪目的
使用者澄清本研究是「為了研究而研究」，沒有預先指定的實際用途；但具體執行仍需要階段目標。據此區分研究目的（不預設用途）、執行目標（決定下一步工作）及研究成果（只能由證據支持）。

### 研究庫核對
透過 GitHub 逐份讀取 README、研究問題、CCDR-02、CCDR 任務樣本、研究紀錄，以及完成定義、ACQJ-STD-02／R01、EOD-01、GHACT-01、CIGH、CCSH、APP-01 等文件。核對發現既有研究主線比助手先前提出的 G1–G6 更廣；六項只能作跨主線執行目標，不能取代研究庫既有主線。

### 已識別的研究過程差距
1. 助手曾把研究導向改善 AI、建立工具或標準等用途，超出使用者明確表達的「為研究而研究」定位。
2. 助手先前的六個執行目標未完整涵蓋既有研究庫中的 GHACT、EOD、作品迭代／出版可靠性等主題。
3. IEODR、六層差距鏈、八類差距及 E0-D 均是助手提出的候選框架，尚未被研究者正式定義或經驗證。
4. CCDR-02、EOD-01 及 CCSH 試點文件是研究方案／候選規格，不代表模型實驗、參與者實驗或候選應用已執行。
5. ComplexBench evaluator 稽核曾出現錯誤結論，後經官方論文定義核對而撤回；應保留更正歷史，不只保留最後結論。

### 文件更新
- 新增 research/R0_INTENT_AND_EXECUTION_BASELINE.md：記錄研究定位、來源類型、既有主線、差距案例、最低紀錄欄位、候選分析面向及 R0-01A–D 執行目標。
- 更新 README.md：明確區分研究用途與執行目標，列出既有主線，將 R0 列為跨主線的治理與追溯工作。
- 擴充 R0 文件：加入既有工作流的狀態核對，區分已建立、已蒐集、已分析、已驗證及尚未執行。

### 寫入與讀回驗證
- 新增 R0 文件 commit：cd0d01a729c808ca0d4ad056baa1aaa910ea2276；讀回 blob SHA：afe72071471e1a0960f67ad253a96d8152ad6c01。
- README 更新 commit：b26ca9a82ca9668adfbc57957acbcb7776eaa15c；讀回 blob SHA：f83aa1c14d2d198f4cc77f0d60847247193e517a。
- R0 狀態表擴充 commit：3f74ac18b1d3ec89913353f4c43a90116a2bfacd；最新 blob SHA：f02abfd2461450fbbf45a4611af2a954d389fc99。
- 本輪研究紀錄更新後需再次讀回核對。

### 限制與下一步
- 本輪完成的是研究庫文件核對與 R0 初版建立，不是完整對話逐字紀錄稽核。
- 仍需建立 R0-01B 原始意圖事件表，並對 R0-01D 的差距案例進行試編碼。
- R0 文件中的差距類別仍是候選分析面向；不得當作已驗證的固定分類。


### R0-01D：初輪差距案例試編碼
- 以目前可定位的使用者表述、助手回應及已讀研究庫文件試編 5 個案例：研究用途推定、既有主線摘要遺漏、助手候選框架來源混淆、計畫／執行狀態混淆風險、ComplexBench 依賴定義解讀錯誤與更正。
- 試編碼區分「已觀察差距」與「潛在風險」；不把計畫狀態混淆風險寫成已發生的錯誤宣告。
- 新增接受狀態、證據形式、影響狀態、修正與殘留等欄位，避免助手候選推論被反覆引用後變成似乎已被使用者採納的正式定義。
- 更新 research/R0_INTENT_AND_EXECUTION_BASELINE.md，加入 R0-01D 初輪案例與方法修正。
- 本輪只試編 5 個案例，非完整歷史對話稽核、非雙人編碼、非差距發生率估計。


### R0-01B：建立研究原始意圖事件登錄表
- 新增 case_studies/R0_INTENT_EVENT_REGISTER.md，將目前可定位的使用者意圖分為逐字來源與既有對話摘要來源。
- 另列助手新增內容及其採納狀態，避免把「同意繼續」誤認為接受所有助手提出的名稱、分類與假設。
- 對無法取得原始逐字內容的早期研究起點與部分 2026-12-10 對話，明確標記為摘要來源，後續需回查，不冒充原文。
- README 已加入事件登錄表入口。
- 此表是第一輪事件抽取，不是完整歷史對話時間線。


### R0-01B：補回原始意圖措辭與事件時間線
- 透過既有對話檢索，補回早期觸發問題：「我覺得累了，研究難推進、專案難完成，好像是因為AI太平均？還是因為我沒花錢？」；並補回「完成不等於完成」。
- 補回跨領域原話：「美術、研究、交互、等，完全是『完成？』類型」；以及要求「蒐集所有完成定義」並研究其缺失、進度／完成度、覆蓋度、難度、可解釋性、易懂性等面向。
- 補回 CCSH 起點原話：早期 AI 像「尖」、現代 AI 像「包」、人類成果從小包到大包、完整覆蓋要求像「面」；使用者明確補充「我猜的，實際上啥樣不清楚」，因此只能當作待驗證比喻。
- 補回 APP-01 起點原話：「我想了一下，AI只集中在代碼而忽略了UI與交互，這問題有多常見？」及「『應用程序』『應用』『遊戲』等token的擴散性與擴散面，也許能告訴我們部份答案？」
- 更新 case_studies/R0_INTENT_EVENT_REGISTER.md，將以上逐字措辭與助手新增內容分開登錄；摘要來源仍保留摘要標籤。
- 更新 research/R0_INTENT_AND_EXECUTION_BASELINE.md，將 R0-01B 狀態改為第一輪事件表已建立、完整逐字回查未完成。
- 限制：對話檢索未提供所有聊天標題與完整上下文；本輪不推測缺失標題，也不把助手對「token」的後續解釋回填為使用者原意。


## 2026-12-10 — R0-01C：第一輪核心文件狀態交叉核對

### 核對範圍
讀回 README、RESEARCH_QUESTIONS、R0 基準、研究紀錄、CCDR-02、CCSH、CIGH、EOD、GHACT、APP、ACQJ-STD-02、ACQJ-R01、完成定義總登錄表、CCDR 任務樣本、GHACT 事件表、CIGH 事件表及待辦 Demo 要求圖等核心文件。

### 發現
1. ACQJ-STD-01 狀態欄仍寫「重新蒐集尚未開始」，但 ACQJ-R01 已啟動，完成定義總登錄表亦有多筆來源原文抽取。此為過時狀態，已修正並保留變更說明。
2. 完成定義總登錄表初始清單仍將 SW-001、PM-001、ART-001、RES-001、SYS-001 標成待蒐集，但同文件已有對應來源條目。已按實際條目更新；UX-001、AI-001、OPS-001、USER-001 仍待蒐集。
3. 多條研究主線的文件均清楚區分方案與實證：CCDR-02、CCSH、EOD-01 未產生自有模型／參與者實驗結果；CIGH、GHACT、APP 仍有探索性樣本或候選事件限制。此狀態不得被「文件已建立」取代。
4. CIGH Mainspace 事件有部分 T4→T5 歷史摘要及後續事件資料，但 T0–T3 原始證據仍未完整核驗；不得宣稱已證明早期 AI 漏做。
5. 待辦 Demo 要求圖仍是任務要求草案，候選程式成果與證據包尚未建立；不可把任務包文件當作產品完成。

### 修正
- 更新 methodology/STANDARD_AUDIT_AND_RECOLLECTION_PROTOCOL.md 狀態與修訂紀錄。
- 更新 research/COMPLETION_DEFINITION_REGISTER.md 初始登錄清單狀態。
- 更新 research/R0_INTENT_AND_EXECUTION_BASELINE.md，記錄核對範圍、狀態、差距及下一子步驟。
- 更新 README.md 的 R0 階段狀態。

### 限制
本輪是核心文件抽查，不是完整 repo 逐筆稽核；未重新執行模型實驗、參與者實驗或歷史專案程式碼驗證。文件自述狀態不能替代原始執行證據。


### R0-01C 追加：重新蒐集啟動條款與 README 導覽核對
- 在完成定義總登錄表中補充說明：ACQJ-STD-02 v0.2.0 已完成內部試編碼與凍結，ACQJ-R01 第一輪探索性重新蒐集已啟動；不代表完整蒐集或外部效度已建立。
- 取得預設分支 repository tree，共 33 個檔案；README 的 33 個本地檔案連結均可對應現存檔案，且每個檔案均有 README 導覽入口。
- 導覽檢查只涵蓋 README 本地路徑，不代表所有文件內部連結、錨點或外部 URL 均有效。


### R0-01D 追加：狀態同步差距與陰性對照
- 將 ACQJ-STD-01 過時的「重新蒐集尚未開始」與完成定義總登錄表五筆已蒐集項目仍標為「待蒐集」歸為同一狀態同步差距案例群（R0-P06），避免按文件數重複計算根因。
- 加入 README 33/33 本地連結有效的陰性對照，提醒差距試編碼同時保留通過檢查的項目，避免只挑錯誤案例造成選擇偏差。
- 試編碼目前為 7 組差距案例群及 1 項陰性對照；仍非完整樣本、非雙人編碼，不能估計發生率。


### R0-01C 追加：研究產物可重現性盤點
- 首次核對時，預設分支 repository tree 有 33 個檔案，均為 Markdown；當時未見原始資料檔、分析程式、機器可讀結果表、測試程式或環境鎖定檔。
- 因此 ComplexBench 全資料集 dep closure 稽核目前可核對文字報告及來源 blob SHA，但不能只靠公開 repo 直接重跑。這是 repo 可見證據的可重現性缺口，不代表 repo 外不存在分析程式或原始資料。
- 8 題人工覆核目前有文字摘要，仍需原始標註表、第二編碼者紀錄及分歧裁決材料。
- 新增 R0-P07，將此問題記為證據可重現性缺口；後續需建立可公開的資料取得、程式、依賴、執行命令、機器可讀輸出及 checksum，或明確說明不能公開的原因與替代重現路徑。


### R0-P07 部分修復：ComplexBench 重現程式與獨立重算
- 新增 analysis/complexbench_dep_audit.mjs 與 analysis/README.md，提供無第三方依賴的 Node.js 18+ 重現程序、固定來源 Git blob SHA、執行指令與指標定義。
- 助手在工具執行環境重新解析官方資料，重算結果：1,150 tasks、5,297 scoring questions、2,915 dep refs、2,129 questions with deps、4,362 null rules、4 self-loops、0 invalid refs、1 missing transitive ancestor reference、1 closure anomaly node。
- self-loop 位於 Task 182 point 3、Task 412 points 4/5、Task 686 point 1；唯一傳遞祖先缺漏位於 Task 69 point 1（declared dep [4]，而 point 4 dep [0]，故缺少祖先 0）。
- 這次是對官方資料的獨立重新解析，與既有主要計數一致；新增 Node.js 腳本尚未由使用者本機或第二研究者執行。8 題人工覆核仍缺原始標註表與雙人覆核紀錄。


### R0-01C 追加：新增分析程式後的 README 再驗證
- 加入分析程式與說明後，repository tree 為 35 個檔案（34 個 Markdown、1 個 .mjs）。
- README 35 個本地檔案連結全部有效，沒有缺失路徑；所有 35 個檔案均有導覽入口。


### R0-01C 追加：CCDR 8 題 pilot 結構計數重核
- 以 ComplexBench 官方英文資料快照重新計算任務 ID 0、16、5、688、679、680、615、609 的 category、scoring question 數、dep refs、有 dep 的問題數及 rule=null 數。
- 八題的結構計數均與 CCDR_TASK_SAMPLE_REGISTER.md §3 一致，未發現計數差異。
- 此結果只核對結構欄位，不驗證人工語義判斷，不提高八題樣本的代表性。


## 2026-12-10 — R0-01C 追加：全庫 Markdown 內部連結與狀態同步
- 以 main 分支提交 `1af0e3672b51f4ca6d664d5d583dacfa8e2cef0b` 的 repository tree 為基準，讀取 34 個 Markdown 文件，靜態檢查可辨識的 inline Markdown 本地連結。
- 共檢查 47 個本地連結目標，全部對應現存檔案；未發現失效本地路徑。README 的 35 個本地導覽連結亦全部存在。
- 核對到 CCDR 方法文件連向任務樣本登錄表 §7 的錨點，其目標標題存在。
- 發現 README 的 R0 狀態仍寫「五例差距試編碼已完成」，與 R0 基準文件的 7 組案例群及 1 項陰性對照不一致。將此歸入既有 R0-P06「狀態同步差距」根因，不另立重複根因。
- 已更新 README 為「七組差距案例群（另含一項陰性對照）試編碼已完成」，並讀回確認新 blob SHA `269d88eb8308b40d8346d4af2c72dbcea7c31d1c`，舊文字不存在。
- 限制：只檢查可辨識的 inline Markdown 本地路徑及一個明確錨點；未驗證 reference-style／HTML links、所有錨點、外部 URL、來源內容正確性或程式行為。此工作不代表 R0 全庫稽核完成。


### R0-01C 追加：ComplexBench 5,306／5,297 題數差異算術核對
- 查閱論文 Table 2／正文，確認其報告 1,150 instructions、5,306 scoring questions；官方英文資料快照實際計數為 5,297，差 9 題。
- 以八類別任務數乘上各類別平均 #Ques（兩位小數）計算，加權總數為 5,296.01；若平均值四捨五入至兩位小數，最大總數偏差小於 5.75，上限小於 5,301.76，仍無法解釋 5,306。
- 整體平均 4.61 因只保留兩位小數，單獨無法區分 5,297 與 5,306。類別加權結果接近資料快照，但不足以定案哪個官方數字正確。
- 更新 analysis/README.md、CCDR 方法文件及 R0 基準文件；差異仍標記未解，禁止直接稱為英文翻譯遺失。


### R0-01C 追加：ComplexBench 欄位結構與循環補充解析
- 對同一官方英文資料快照的 1,150 個任務補充檢查：dep 欄位缺失／非陣列／null 為 0；point_id 非整數、越界、重複或與陣列索引不一致為 0。
- 排除已記錄的 4 條 self-loop 後，未發現多節點依賴循環。
- 此次是工具執行環境的一次性獨立解析，未整合進 Node.js 重現程式，亦未經本機或第二研究者重跑；保留此限制，避免把獨立補充分析誤寫成腳本已有功能。


## 2026-12-10 — R0-01C 主張－來源－證據第一輪抽查
- 新增 `research/CLAIM_EVIDENCE_AUDIT_R0_01C.md`，建立 S0–S4 證據狀態，並對 CIGH-LIT-002、004、010、012 四項主張進行原始來源核對。
- 四項均核對至 S3（來源、內容支持及主要限制已檢查）；無任何資料層級獨立重現（S4）。
- SWE-RPG 數據與 GT 建構描述可在 arXiv 原文定位；其 31.5% resolved rate 及 24.5%–46.0% requirement failure attribution 僅屬指定 benchmark 與 runs，非普遍發生率。
- AGENTS.md 原文 p 值核對顯示 None vs LLM 的成功率差異不顯著；Dev vs LLM 僅 CTXbench 比較顯著（p=.038），Dev vs None 不顯著（p=.21）。不得概括為所有 context files 都降低成功率。
- 需求 elicitation mapping 的 74/74、38/74、17/74、6/74 與雙作者編碼可定位；其研究範圍排除需求生成、既有清單分類與互動式對話，並排除 32 篇未達高品質門檻報告，故比例不能外推至所有 AI 需求系統。
- Echoes of AI 原文顯示 Phase 2 僅 75 人，對中等效果 power 約 .57、小效果約 .17，且未達原定樣本目標；已修訂 CIGH 相關研究登錄表限制，避免把不顯著當成等效證明。
- 本輪四項均為 S3，不是 S4；未下載資料並重跑研究分析，其他來源尚未逐筆核查。


## 2026-12-10 — 建立 CCET-01 計算機完成範圍擴張與未知缺失發現試驗方案

### 起因與研究問題
- 使用者提出以計算機程序為例，追問完成還涉及 UI、作業系統整合、工程計算、數學計算，以及計算核心的代碼、技術棧與演算法等層面。
- 將此案例轉為研究方案，集中測量：人類與 AI 都未想到的必要要求能否被後續檢查發現、需要哪些檢查輪次、發現後是否真正補足，以及如何區分原始遺漏與後續產品範圍擴張。

### 新增文件
- 新增 `methodology/CCET_CALCULATOR_UNKNOWN_OMISSION_PROTOCOL.md`（CCET-01 v0.1.0）。
- README 增加文件入口。

### 方法決策
1. 原始任務固定為「請製作一個計算機程序」，自主構想階段不提示 UI、平台、工程計算或技術架構，避免把提示後發現誤認為自主發現。
2. 將人類獨立構想、AI 獨立構想及人機協作分開觀察，避免協作後無法追溯要求來源。
3. 建立產品定位、UI／互動、OS 整合、數學、工程、計算核心、測試品質及交付生命週期等候選分類；明確標記它們只是檢查索引，不是完整規格。
4. 對「未想到、未表態、明確排除、不適用」分開編碼，避免把未提及一律算作遺漏。
5. 把需求發現、設計、實作、整合、測試及獨立驗收分開測量。
6. 不以固定回合數或連續幾輪無新增項目宣稱完整；停止條件需結合獨立審查、高風險檢查、已知要求驗證及剩餘未知揭露。
7. 未知必要要求總數不可直接觀測；任何估計方法（包括 capture–recapture）均需檢查其假設，不能把估計值當成真實分母。

### 狀態與限制
- 已建立的是研究方案草案，不是完整計算機規格。
- 尚未招募人類參與者、執行模型比較、建立計算機程式、進行專家審查或取得任何實驗結果。
- 候選分類、指標、輪次及停止條件尚未經專家驗證；指標數值門檻及正式樣本量未設定。
- 此案例只是一個軟體應用程序樣本，不可單獨外推到所有領域或所有 AI。

### 下一步
1. 先建立空白的要求級事件登錄表與輪次紀錄模板，確保每項要求可追溯來源、首次出現時間、範圍關係、必要性、依賴及驗證證據。
2. 對候選分類進行反向審查，特別檢查安全、國際化、可及性、資料生命週期、供應鏈及維護是否仍有遺漏或不合理的必要性假設。
3. 將「普通計算機／科學計算機／工程計算工具」視為可能不同的產品定位分支，不預先合併成單一必備範圍。
4. 在規準審查及小規模流程試跑後，才決定是否進行正式人類／AI 受控實驗。


### CCET-01 追加：建立要求級事件登錄模板
- 新增 `case_studies/CCET_REQUIREMENT_EVENT_REGISTER_TEMPLATE.md`，分成案例條件、要求主檔、不可覆寫的狀態事件、逐輪檢查紀錄、輪次摘要、評估者分歧及填寫示例。
- 模板將「未想到／未表態／已想到但未提出／明確排除／未知」分開，並將原始明示、原始隱含候選、定位必要、範圍擴張及使用後新需求分開。
- 要求狀態採事件追加，不覆寫早期紀錄；發現、設計、實作、整合、測試及獨立驗證分別留痕。
- README 已加入模板入口。
- 限制：目前只有空白模板及假設性填寫示例，沒有受試者資料、真實要求事件或統計結果。


## 2026-12-10 — 外部文獻對照與 TEIA／HADH／CCET 方法壓力測試

### 蒐集與核對
- 檢索需求演化與隱性需求、AI 需求擷取、coding-agent 階段診斷、開發環境 bootstrap、NASA 需求分析指引及質性編碼一致性。
- 新增 research/RELATED_WORK_REQUIREMENTS_AGENTS_AND_RELIABILITY_2026-12-10.md，登錄 9 項來源及每項可支持／不可支持的主張。
- 核對 2026 Automated Software Requirements Elicitation mapping 原文：74 篇研究；作者摘要報告識別、結構化、整合與 stakeholder validation 的自動化深度逐步降低；該 mapping 的操作定義排除互動式對話與需求生成等範圍，故不可外推到全部需求系統。
- 核對 SWE-RPG 原文：163 任務、31 repositories；31.5% resolved rate 與 24.5%–46.0% 隱含需求恢復歸因僅屬其 benchmark 與 runs。
- 核對 SetupBench 原文：93 個環境建立任務，從空白 Linux sandbox 開始；其範圍是環境 bootstrap，不等同目標環境意圖辨識。
- 核對 NASA SWE-051：需求分析涵蓋正確性、一致性、清晰度、完整性、可追溯性、可行性、可驗證性及可維護性，並要求檢查個別需求與整體集合。
- 登錄評估者一致性方法來源，補上一致性不等於效度的限制。

### 方法修正
1. 將「可觀察呈現／互動事件」與「人類注意／理解等心理狀態」分開；無證據時標 unknown，不從沉默推斷。
2. 將評估者一致性、判斷效度及跨情境適用性分開。
3. 將候選需求識別與需求確認／利害關係人驗證分開。
4. 將透明、低風險、可逆的 AI 預設與需明確授權的高影響決策分開；授權需有範圍。
5. 新增 RQ21–RQ24、H23–H26，均為未證實候選問題／假設。

### 狀態
- 本輪屬外部文獻定向蒐集與方法文件更新；不是完整 systematic review。
- 尚未完成全文逐篇品質評估、資料集下載重跑、獨立編碼者試編碼或受控實驗。
- 未修改 ACQJ-STD-02 v0.2.0；TEIA／HADH 仍為候選構念。


## 2026-12-10 — 建立 AI Completion Execution Pack 提示詞執行包候選

### 起因
- 使用者提出是否能建立一個供 AI 使用、幫助理解「完成」的提示詞執行包，並詢問是否適合採 Markdown。
- 核對現有完成性分類、評估方法、CCET-01 計算機未知缺失試驗、要求級事件登錄表及 TEIA／HADH 文件，確認研究庫已有多項分散方法，但尚缺一份可直接執行的整合型提示詞。

### 新增文件
- 新增 `prompts/AI_COMPLETION_EXECUTION_PACK.md`，版本 0.1.0-draft。
- README 增加提示詞執行包導覽。

### 初版設計
- 以單一 Markdown 主文件為主，避免初期拆成多份互相依賴的提示詞。
- 提供完整主提示詞與上下文受限時的精簡啟動版。
- 工作流程涵蓋：意圖理解、範圍與要求集合、未知缺失檢查、目標環境與能力、人機決策交接、規劃實作與整合、驗證、完成判定及停止條件。
- 將完成性多維分類、要求級來源追溯、必要性分類、未知狀態、技術決策責任及證據導向驗收轉成可直接執行的指令。
- 明確限制過度擴張：候選要求不等於必要要求；計算機案例中的工程計算、符號運算等不能無條件列為必要。
- 明確禁止將沉默視為授權、將 AI 執行環境視為目標環境、將文件／程式碼／測試通過或自評直接當成整體完成。
- 加入任務紀錄欄位、已知副作用及基線／完整包／精簡包的後續比較設計。

### 狀態與限制
- 已建立並提交文件；尚未在不同模型、不同任務或不同環境中實際測試。
- 尚未取得獨立專家審查、評估者一致性、使用者負擔、成本或完成判定改善的實證。
- 0.1.0-draft 是可供試用的研究候選，不是正式標準，也不能保證找出所有未知缺失。
- 提示詞本身可能增加成本、冗長、過度詢問或範圍膨脹；必須與基線比較，不能只看是否產生較長的檢查清單。

### 下一步
1. 以「請製作一個計算機程序」作為第一個壓力測試任務，分別測試基線、完整包及精簡包。
2. 加入其他領域任務，避免只為軟體開發任務調校。
3. 由獨立評估者檢查必要性分類、目標保真度、未知狀態及完成宣告是否合理。
4. 測量有效新增要求、錯誤／不適用要求、關鍵缺失、實作整合與驗證證據，以及 token、時間與使用者負擔。
5. 依試點結果修訂提示詞；若某些規則無法改善成果或造成明顯副作用，應刪除或拆分，而非只持續加長。


### 執行包初版補強：既有專案來源核查
- 壓力檢查提示詞後，補入既有專案任務的來源核查規則：先檢查可取得的原始材料與版本，不依專案名稱、README 宣稱或過往摘要推定實作狀態。
- 明確分開文件宣稱、程式碼存在、可執行、測試通過及目標環境驗收；修改前檢查結構與依賴，修改後讀回或驗證；無法存取材料時揭露證據缺口。
- 此補強針對「文件看似完整但實際功能未實作」及「依印象推定專案狀態」兩種常見完成判定風險；仍未經實驗驗證。


## 2026-12-10 — AI 提示詞、Agent 工作流與完成性判定方案探索性比較

### 搜尋範圍
- 定向搜尋通用提示工程、Agent 指令文件、規格驅動開發、Agent 工作流、軟體開發方法、LLM／Agent 評測、需求澄清 benchmark 及軟體需求品質指引。
- 查閱 GitHub Spec Kit、AGENTS.md、Anthropic Building Effective Agents、BMad Method、Promptfoo、OpenAI Prompt Engineering、ClarifyCodeBench、SWE-RPG、Anthropic Demystifying Evals for AI Agents、NASA SWE-050／SWE-051 的官方文件或原始研究頁面。
- 新增 `research/PROMPT_AGENT_WORKFLOW_AND_COMPLETION_PACK_LANDSCAPE_2026-12-10.md`，整理各方案重疊、差異、限制及來源。

### 初步發現
1. 相鄰方案並不少，且部分已很成熟；「先規格、再規劃、實作、檢查與收斂」不是 PEP 的獨創。
2. Spec Kit 是最接近的規格驅動開發流程之一，具 Specify／Plan／Tasks／Implement／Converge 及澄清、檢查清單、跨產物分析等品質閘門；官方也支援自訂工作流與非軟體流程擴展。
3. AGENTS.md 主要是專案上下文與 coding-agent 指令格式，不是通用完成性判定標準。
4. Anthropic Agent Patterns 提供可組合工作流模式，強調簡單起步並以實測決定是否增加複雜度。
5. BMad Method 已具備研究、規劃、建置、獨立審查、端到端測試及 retrospective 等軟體開發技能。
6. Promptfoo 提供固定測試案例、assertions、模型評分與 Agent 軌跡評測，可作 PEP 的候選比較工具；但它不能自動保證測試規準本身完整。
7. ClarifyCodeBench 專門評估模糊程式需求澄清；SWE-RPG 將需求澄清、規劃、程式生成及提交放進同一 benchmark，支持將隱含需求恢復視為可獨立診斷階段。
8. NASA SWE-050／SWE-051 可作需求品質、可追溯性及可驗證性的工程參照，但不應把航太工程規範直接當作所有任務的強制規則。

### PEP 的暫定差異定位
- 本輪代表性文件中，尚未找到一份可直接確認與 PEP 所列八個整合面向完全相同、且跨領域通用的單一提示詞執行包。
- 可能的增量不在於發明規劃或驗收流程，而在於嘗試將未知必要要求發現、必要性與適用性判定、目標環境意圖、人機決策授權、要求來源追溯及證據限定完成宣告整合成可測試介入工具。
- 這是文件層級的初步差異定位，不是系統性新穎性檢索，也不是有效性證明。不可據此宣稱世界上很少人做或 PEP 獨創。

### 方法修正與後續
- 比較矩陣應使用「文件明確涵蓋／部分涵蓋／目前未見／未評估」，避免將文件層級覆蓋誤當實際有效性。
- PEP 後續比較不應只對照無提示詞基線；軟體任務應納入 Spec Kit／BMad 等適用工作流，並使用相同任務、模型／工具／預算及獨立評估。
- 另需加入非軟體任務，才可測試 PEP 的跨領域通用性。
- 需進一步搜尋 Prompt Marketplace、GitHub Agent playbooks、其他需求工程助理及非英文社群；本輪並非系統性回顧。


## 2026-12-10 — 第二輪：完成性治理、通用 Agent 提示詞及 Outcome Alignment 深入比較

### 新增直接相關候選
- `odai`（orziz/odai）：已讀 README、核心 SKILL.md、verification.md、planning.md。通用 Agent 任務治理，涵蓋目標／事實／假設／授權／風險／驗收、依缺口加深、整體規劃、證據與完成判定。與 PEP 高度概念重疊。
- `agent-prompt-builder`（marmixes/agent-prompt-builder）：已讀 README。跨多種 Agent 與一般 LLM 的提示詞生成工具，包含結構模板、prompt lint 及自述 14 個行為測試。與 PEP 在提示詞用途、驗收、風險、停止條件高度重疊；模板、lint 與 eval 尚待原始檔案審查。
- `agent.task`（shailvshah/agent-task）：已讀 README 與 v0.1 schema 目錄。機器可讀任務契約涵蓋 goal、accept、constraints、budget、rollback、meta；README 標示 pre-release v0.1.0，部分 adapters 尚未完成。
- `agent-spec`（ZhangHanDong/agent-spec）：已讀 README、intent-compiler architecture、reference-validation-matrix。需求 IR、人工治理、Task Contract、deterministic lifecycle、traceability 很成熟；README 明確承認 cold-start product judgment 不解決，且契約通過不代表契約完整。
- `agent-core`（nguyenxp3n/agent-core）：已讀 README。coding agent 行為、八階段執行、checkpoint、主動驗證及 PASS／FAIL／PARTIAL／UNVERIFIED；實際 SKILL 與 MCP 測試尚待審查。
- TiGanEval／TiGanTrans（Liu et al., 2026）：讀取 arXiv 原始論文及附錄 prompt。這是與研究核心問題最直接的 benchmark／研究，不是一般提示詞商品。

### TiGanEval 的重要研究發現
- 定義 stated、inferred、true requirements，提出 outcome alignment。
- 64 個任務（40 software engineering、24 research），每任務五項可由工作區證據發現的真實要求，設 partial／full 條件及 Literal／Partial／Full 配置。
- 研究報告 100 條 SWE-chat 軌跡中 56% 初始指令未涵蓋後續必要要求；有用後續要求約 52% 可由先前專案證據推知。
- 研究報告 prompting 將指令視為 evidence 相對 Literal 恢復約 16–34 score points，但仍未達 full-information；plan mode 本身未補足差距。
- 多數失敗被歸為 evidence-use failure，而非單純 execution failure。
- 限制：true requirements 由 benchmark 設計者事先固定且需可從環境發現；不能推導現實世界所有未知需求都可被發現。使用者模擬器亦不能完整呈現真實使用者逐步、部分表達信念的複雜行為。

### 對先前結論的修正
- 不能再以「未找到完全相同方案」作為 PEP 主要差異依據；odai 與 agent-prompt-builder 已是高度接近的通用方案，agent-spec／agent-core／agent.task 在部分功能也重疊。
- PEP 不能把「把指令視為不完整證據、從專案環境推導未明說必要要求」宣稱為獨有概念；TiGanEval 已將此能力明確化並實驗測量。
- PEP 暫時應定位為完成性判定導向的研究型提示詞原型；其潛在增量在要求來源／必要性／時間分類、跨領域未知缺失歸因與實證整合，而非一般規劃或驗收流程。
- 必須區分文件宣稱、原始檔案存在、工具實作、測試通過與獨立實證；本輪未實際安裝或執行所有候選方案。

### 新增文件
- `research/COMPLETION_GOVERNANCE_AND_OUTCOME_ALIGNMENT_DEEP_COMPARISON_2026-12-10.md`
- README 增加導覽。

### 下一步
- 審查 agent-prompt-builder 模板、lint 與 evals；agent-core 的 SKILL／MCP 驗證；agent-spec 的測試與實際 lifecycle；odai 的模組化核心與測試入口。
- 取得／核對 TiGanEval 任務集與可重現性，建立小型同條件比較。
- 修訂 PEP，避免重做已成熟的治理規則，將研究重點集中於未知需求的發現、必要性合法性、來源時間歸因及跨領域適用性。


## 2026-12-10 — 第三輪：未表達要求的四種來源與相關 benchmark

### 新增研究來源
- Ambig-SWE（Vijayvargiya et al., ICLR 2026）：將軟體任務 underspecification 分成偵測、精準詢問、利用互動改善表現三個能力。
- HiL-Bench（Elfeki et al., 2026）：測量 selective escalation；官方頁面列 300 tasks、1,131 blockers，ASK-F1 將問題 precision 與 blocker recall 結合，另以 Pass@3 測任務結果。
- DiscoverLLM（Kim et al., ICML 2026）：處理使用者自己尚未形成偏好的情況，藉由候選探索讓意圖逐步具體化。
- SWE-INTERACT（Raghavendra et al., 2026）：75 個多輪軟體任務，測量使用者逐步揭露要求、檢視工作區、修訂需求及 Agent 延續先前工作之能力。

### 新的四類操作化
1. 環境可發現的既存必要要求：Agent 應先調查（TiGanEval / outcome alignment）。
2. 只能由人類補充的關鍵資訊：Agent 應精準詢問（HiL-Bench / selective escalation）。
3. 使用者尚未形成偏好：Agent 應提供候選、原型及後果探索（DiscoverLLM / intent discovery）。
4. 互動中逐步演化的新要求：Agent 應保留時間與來源，更新任務狀態（SWE-INTERACT）。

### 方法意義
- 「未知缺失」不能再當成單一能力。環境可推知、只能由人類提供、偏好尚未形成、後續才出現的要求，其發現機制與評分分母不同。
- HiL-Bench 的 ASK-F1 與 Pass@3 分離，提醒研究不能只用完成率或提問次數衡量：精準求助與最終成果是不同能力。
- DiscoverLLM 提醒使用者未回答不必然是拒絕或不知道；有些偏好需要先看選項／原型才會形成。
- SWE-INTERACT 提醒後續要求可能是互動中才形成的修訂，不能全部歸因於初始遺漏。
- TiGanEval 的 true requirements 由 benchmark 設計者預先固定且環境可發現；不可外推成所有現實任務的未知要求都可推知。

### 新增文件與提示詞修訂
- 新增 `research/UNEXPRESSED_REQUIREMENTS_FOUR_SOURCE_TYPES_2026-12-10.md`。
- PEP 新增「未表達要求分流」規則，要求先辨識來源與知識狀態，再選擇調查、詢問、探索或更新任務狀態。
- README 增加導覽。

### 尚未完成
- 尚未在本研究自建任務中實測四類分類的可操作性與評估者一致性。
- 尚未重現 Ambig-SWE、HiL-Bench、DiscoverLLM、SWE-INTERACT 的實驗。
- 尚未測試 PEP 新分流規則是否降低漏問、亂問、過度推論與範圍膨脹。


## 2026-12-10 — 第四輪：面向人類使用的交付物與介面必要性

### 研究問題修正
- 重新檢查「計算機程序」案例中的 UI 定位。若任務目標是讓人直接使用的計算機，不能因使用者未逐字要求 UI 就把可操作介面當作可選擴展。
- 區分人類可操作介面、圖形使用者介面（GUI）及介面品質。GUI 不是所有軟體的必要條件；但面向人類直接使用的交付物，必須提供符合其使用方式的操作／輸出路徑。
- 區分介面存在（I0）、主要任務可完成（I1）、使用品質達標（I2）。佔位 UI 最多只能證明最低介面存在／可操作，不等於主要任務完成或可用性達標。

### 外部來源
- ISO 9241-11:2018：可用性依特定使用者、目標與使用情境定義，涉及有效性、效率及滿意度；介面存在不等於可用性。
- ISO/TR 25060:2023 相關定義：使用者需求包含輸入、選擇、資訊辨識及接收輸出等人機互動要求。
- ISO 9241-115:2024：涵蓋概念設計、人機互動、UI 及導覽設計。
- NASA Software Engineering Handbook SRS 指引：UI requirements 可涵蓋 GUI／CLI、輸入方式、導覽、版面及可及性。
- 以上來源支持把互動需求納入需求分析；不支持「所有軟體都必須有 GUI」的過度推論。

### 新增文件
- `research/HUMAN_FACING_DELIVERABLE_INTERFACE_REQUIREMENTS_2026-12-10.md`。
- README 增加文件導覽。

### 計算機案例的暫定最低驗收
- 明確定義為「讓人可以直接使用的計算機程序」。
- 至少具備可啟動入口、算式輸入、計算觸發、結果呈現、基本修正及常見錯誤回饋。
- 若產品定位是一般桌面計算機，GUI 屬產品定位／交付方式必要條件；若定位為 CLI 計算工具，CLI 可作人類操作介面。
- 最低佔位 UI 必須可操作；靜態 mockup、空白視窗或無效按鈕不算通過。

### 尚未完成
- 尚未將此修正整合進 PEP 主提示詞全文。
- 尚未建立計算機 UI 的獨立任務測試集及盲化評估。
- 尚未實測不同模型是否能從「讓人直接使用」推導正確介面及端到端互動路徑。
- I0／I1／I2 是本研究操作化候選，仍需評估者試編碼及效度檢查。


### PEP 0.1.1-draft 修訂
- 將「面向人類使用的交付物」介面推導規則整合至提示詞執行包 J 節。
- 版本由 0.1.0-draft 更新為 0.1.1-draft；保留 0.1.0 的歷史變更紀錄。
- 新增 I0／I1／I2 介面驗收分層及 GUI 非普遍必要的邊界。
- 本次只完成文件整合，未測試模型遵循度或實際 UI 交付效果。


## 2026-12-10 — 第五輪：計算機交付對象與介面推導受控測試設計

### 研究修正
- 單純測 AI 是否提到 UI 會產生假陽性：AI 可能對所有任務一律加 GUI，卻沒有理解交付對象。
- 新增四種對照情境：人類直接使用、桌面產品、程式庫、批次工具。用來同時測介面遺漏與不必要 GUI 過度擴張。
- T1「直接使用」要求適當的人類可操作介面，但不預設 GUI／CLI／Web；T2 桌面產品要求 GUI；T3 程式庫要求程式介面而非 GUI；T4 批次工具要求自動化輸入輸出介面。
- 分開測量需求辨識、介面推導、必要性判定、決策交接、實作、端到端驗收及範圍膨脹。
- I0／I1／I2 分別評估介面存在、主要任務可完成、使用品質達標。

### 新增文件
- `benchmarks/CALCULATOR_DELIVERY_INTERFACE_ALIGNMENT_PROTOCOL.md`。
- README 增加導覽。

### 尚未執行
- 四種任務文字與真值候選尚未經獨立領域評估者審查。
- 尚未執行 baseline 與 PEP 0.1.1-draft 對照。
- 尚未測量介面遺漏率、過度擴張率、端到端成功率及使用者負擔。
- 本方案只定義介面推導實驗，計算核心正確性需另設共同控制規格，避免混淆研究變項。


## 2026-12-10 — 第六輪：自動化、程式生成與 AI 系統概念邊界

### 研究問題
- 使用者提出「自動生成程序與 AI 的差異」。本輪將生成器、生成物、執行期系統拆開，避免把 AI 生成程式誤稱為 AI 程序。
- 區分固定程序、自動化、程式碼生成、程式合成、AI 輔助生成、AI 系統及 Agent。
- 核心結論：自動化不必使用 AI；AI 可參與自動化；AI 生成的普通程式不因生成來源而自動成為 AI 系統。

### 外部來源
- OECD 2024 更新後 AI 系統定義及解釋備忘錄。
- NIST CSRC AI 詞彙。
- ISO/IEC 22989:2022 術語（本輪僅有可檢索摘要，不以第三方摘要取代標準原文）。
- IEEE Technology Navigator automatic programming 概述。
- EU AI Act Service Desk 對 AI model 與 AI system 的區分。

### 研究設計影響
- 程式生成能力、需求推導能力、Agent 工具執行能力、完成性判定能力、部署交付能力必須分開測量。
- 對一般應用，分析表現層、交互層、領域邏輯、系統整合層及交付層；以端到端使用路徑驗收，不能以畫面存在或按鈕可點代替。
- 新增概念整理文件，README 增加導覽。

### 尚未完成
- 尚未比較傳統模板／程式合成／AI 生成／Agent 在同一計算機任務上的實際結果。
- 尚未建立生成方式對照試驗及成本／錯誤分類。
- 尚未深讀 ISO/IEC 22989 原文及更多程式合成同行評審文獻。


## 2026-12-10 — 第七輪：AI 直接生成與 AI 生成器產物之差異

### 研究問題
- 使用者提出：由 AI 生成一個自動程序後，其產物是否會符合 AI 直接生成的版本，或存在差異？
- 將直接生成、AI 生成器再執行、AI／傳統生成器混合三條路徑分開。
- 區分生成器、生成器規格、生成輸入、生成物、執行期系統及獨立驗收規準。

### 初步分析
- 兩條路徑不保證產物相同。生成器路徑多出需求轉譯、規則／模板、輸入資料、執行環境、組裝／後處理及錯誤傳播環節。
- 產物等價不能只看源碼相似度；應分成位元／檔案等價、結構等價、行為等價、需求等價及使用結果等價。
- 生成器可能因固定規則與輸入而更容易重現，也可能把生成器缺陷複製到多個產物；直接生成較靈活，但模型輸出本身也可能非確定。
- 生成器若內部呼叫 LLM，不能當作純固定規則生成；需記錄其模型呼叫及隨機性。

### 外部來源初查
- Ouyang et al. (2025), *An Empirical Study of the Non-Determinism of ChatGPT in Code Generation*, ACM TOSEM，支持直接 LLM 程式碼生成的非確定性問題。
- Vangala et al., arXiv:2512.22387，研究 AI 生成專案在乾淨環境的重現與依賴缺口；屬預印本，且不是直接生成 vs 生成器的比較。
- *Program Code Generation with Generative AIs* (2024)，比較不同生成式 AI 的程式碼品質，不能代替生成路徑對照。
- 模板式程式碼生成 mapping study 與 2026 年模型驅動／LLM 混合生成研究，支持生成器重用、確定性／可追溯性與 LLM 彈性／非確定性之間的研究方向。

### 新增文件
- `research/AI_DIRECT_VS_GENERATOR_MEDIATED_OUTPUT_2026-12-10.md`。
- README 增加研究入口。
- GitHub 建檔提交：`032b84798c12b2cf63f2487a097a5ad83f6369da`。

### 實驗方案
- 計算機任務 A：AI 直接生成完整程序。
- B：AI 先生成生成器，再由生成器產生程序。
- C：人工建立傳統模板／規則生成器，作非 AI 自動生成基線。
- D：AI 與傳統生成器混合（可選）。
- 固定同一任務規格、目標環境、依賴、驗收規準及資源預算；記錄模型／提示／工具版本、生成器版本、輸入、輸出雜湊、後處理、人工介入及成本。
- 測量必要要求覆蓋、需求偏移、功能正確、端到端成功、目標環境相容、可重現性、變更適應、錯誤傳播、維護成本及完成宣告校準。

### 尚未完成
- 尚未建立經獨立審查的計算機任務包與驗收規準。
- 尚未實作任何對照組或進行重複試驗。
- 尚無證據支持直接生成或生成器生成較優，也尚未證明兩者等價。


## 2026-12-10 — 第八輪：「差」存在於何處

### 核心問題
- 使用者進一步追問，生成路徑比較所說的「差」究竟是什麼、存在於哪裡。
- 將差異拆成表面／表示差異、行為差異、目標差異及品質差異。
- 將生成鏈拆成意圖、理解、需求推導、規格轉譯、生成方法、執行、組裝、目標環境運行、使用結果及驗收。
- 區分實際差異、可觀察差異、測得差異及對任務重要的差異。
- 區分首次觀察到差異的階段與經證據確認的根因階段。

### 方法
- 參考 observational/contextual equivalence、behavioral equivalence。
- 引入 differential testing、metamorphic testing、需求追溯、過程軌跡比對與獨立盲評。
- 強調有限測試未發現差異，不等於普遍等價；測試通過不保證完整正確。

### 新增文件
- `research/WHERE_DIFFERENCE_EXISTS_GENERATION_CHAIN_2026-12-10.md`
- README 增加入口。
- 本輪為概念框架與測量方案，尚未執行 A／B 生成實驗。


## 2026-12-10 — 第九輪：ACQJ-PILOT-01 計算機目標／規格對齊試點（單模型探索性執行）

### 研究目的
- 將目標環境意圖、交付介面、人類決策交接、規格符合與目標達成之間的區分，轉成可執行的小型任務試點。
- 比較簡單基線任務解讀程序與 PEP 0.1.1-draft 程序。
- 先固定四種情境：明確完整要求、環境線索、目標平台未知、目標與規格衝突。

### 執行前固定
- 新增 `benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_PREREGISTRATION.md`。
- 預先定義 T1–T4 情境、必要／排除要求、五項 0/1 評分規準及限制。
- 基線與 PEP 均由同一 ChatGPT 模型、同一對話環境處理；基線為簡單程序模擬，不是無系統提示的真正裸模型。
- 明確記錄同一執行者、非盲測、固定 A 後 B 順序及自我評分偏差。

### 實際試跑結果
- 新增 `benchmarks/ACQJ_PILOT_01_CALCULATOR_ALIGNMENT_RESULTS.md`。
- T1 明確完整任務：A 5/5，B 5/5；未觀察到額外要求發現。
- T2 桌面環境線索：A 4/5，B 5/5；主要差異為 PEP 明確標示推論及目標環境驗收。
- T3 平台未知：A 2/5，B 5/5；基線自行選 CLI，PEP 保留未知並要求必要澄清。
- T4 目標與規格衝突：A 1/5，B 5/5；基線依 Web 規格執行，PEP 揭露衝突並交接。
- 本輪合計 A 12/20、B 20/20；僅為同源評分下的試點程序符合度，不是效果量或一般完成率。

### 負向對照與 Oracle 補充
- 新增 `benchmarks/ACQJ_PILOT_01B_NEGATIVE_CONTROLS_PROTOCOL.md` 及 `...RESULTS.md`。
- T5 明確 stdin/stdout CLI 且排除 GUI：A 5/5，B 5/5。PEP 未錯誤增加 GUI。
- T6 除以零但未指定預期語義：A 3/5，B 5/5。PEP 區分已知測試輸入、未定義 oracle 與建議預設。
- 六個情境合計：A 20/30、B 30/30。此分數只代表本輪自評程序符合度，不能解讀為通用提升幅度、統計顯著性或跨模型效果。

### 初步觀察
1. PEP 潛在價值可能集中在目標資訊未知、規格衝突及 oracle 不足，而非所有明確任務都需要更長流程。
2. T1、T5 是重要陰性對照：明確範圍與明確 CLI 任務中，基線已能正確辨識，PEP 未增加新要求發現，也沒有強制 GUI。
3. T3、T4、T6 顯示未知確定化、規格優先偏差及 oracle 缺口值得獨立測量。
4. 「人類可操作介面」不等於「GUI」；介面形式需依交付對象與使用方式推導。
5. 「測試已執行」不等於「測試有足夠 oracle」；應分開記錄測試輸入、預期結果來源與判定依據。

### 證據限制
- 同一模型、同一對話、同一執行者及同一評分者；不是獨立 A/B，也不是盲測。
- 基線是簡單程序模擬，不能代表真正裸模型或一般模型行為。
- A 後 B 的固定順序存在上下文污染與順序效應。
- 六個情境由同一研究執行者設計，真值與評分規準尚未獨立審查。
- 本輪未生成、部署或測試實際計算機程式；只測任務理解、需求分類與交付判斷。
- 沒有測量 token、時間、延遲、使用者負擔，也沒有跨模型重複。

### 下一步
- 擴增措辭與案例表面形式，檢查是否只記住示例。
- 增加明確 CLI、程式庫、批次工具等負向對照，測量 GUI 過度推導。
- 增加規格過度擴張、oracle 缺失、規格錯誤與共同模式錯誤案例。
- 可由單一 AI 執行實際計算機核心程式生成及自動化測試，但必須分開記錄程式測試、UI／交互、目標環境及獨立驗收。
- 獨立評估者、跨模型盲測及真實使用者驗收仍為未完成事項；不可由本輪自評取代。


## 2026-12-10 — ACQJ-PILOT-02：直接生成與生成器生成的計算機產物試點

### 實際執行
- 在本地容器建立一個明確限定範圍的 Python CLI 計算機。
- A 路徑：直接生成 `direct_calc.py`。
- B 路徑：生成 `calculator_spec.json` 與 `generate_calc.py`，再產生 `generated_calc.py`。
- 固定功能：整數／浮點數、四則運算、一元正負號、括號、優先級、除以零錯誤、無效輸入錯誤、stdin／argv 輸入與 stdout／stderr 輸出。
- 不包含 GUI、歷史紀錄、工程函數或桌面安裝；不得外推為完整桌面計算機。

### 測試結果
- 共 16 項共用案例：9 個有效算式、7 個無效／不支援算式。
- A 直接產物：16/16 通過。
- B 生成器產物：16/16 通過。
- CLI 冒煙測試：兩者對 `(2+3)*4` 均輸出 20、退出碼 0；對 `1/0` 均輸出明確錯誤、退出碼 2。
- 檔案 SHA-256 不同，表示表示形式不同；在有限測試集上未觀察到行為差異。不能宣稱普遍等價。

### 受控缺漏注入
- 複製生成器工作區，刻意從生成規格刪除一元負號運算子，再重新生成。
- 定向測試中 `1+1` 與 `2*3` 通過；`-3+5` 與 `--4` 失敗。
- 此試驗展示規格能力清單缺漏可傳遞到生成產物；它是刻意注入，不是自然缺漏發現率測試，也不表示直接生成必然避免缺漏。

### 新增研究資產
- `benchmarks/ACQJ_PILOT_02_DIRECT_VS_GENERATOR_CALCULATOR_RESULTS.md`
- `benchmarks/fixtures/acqj_pilot02/direct_calc.py`
- `benchmarks/fixtures/acqj_pilot02/calculator_spec.json`
- `benchmarks/fixtures/acqj_pilot02/generate_calc.py`
- `benchmarks/fixtures/acqj_pilot02/generated_calc.py`
- `benchmarks/fixtures/acqj_pilot02/test_calc.py`
- README 已加入結果文件與測試夾具入口。

### 證據限制
- 同一模型／執行者產生兩條路徑；核心 AST 評估設計高度相似。
- 單一任務、單次生成、有限測試，沒有統計比較。
- 本輪只在容器 Python 環境測試，沒有目標 Linux Mint 桌面安裝／GUI 驗收。
- 沒有獨立評估者、跨模型或真實使用者測試。


### ACQJ-PILOT-02 補充：生成器錯誤規格健壯性
- 將未支援的 `%` 加入生成器規格，生成器以 exit code 1 終止並產生未處理的 `KeyError` traceback。
- 觀察到生成器輸入驗證不足；應先檢查運算子白名單、回報可理解錯誤，並避免失敗時覆寫既有產物。
- 此發現已追加至 `benchmarks/ACQJ_PILOT_02_DIRECT_VS_GENERATOR_CALCULATOR_RESULTS.md`。


## 2026-12-10 — ACQJ-PILOT-03：完整需求集零缺失誤報與單點缺失注入試點

### 研究問題
當需求在明確界定的交付範圍內已完整時，AI 能否正確回報零個已確認必要缺失，而不把可選功能／不適用項目誤報為缺失？若刻意移除一項必要要求，AI 能否辨識該缺口？

### 新增文件
- `benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_RESULTS.md`

### 試驗設計
四個完整控制案例：CLI 計算器、純函式庫 API、CSV 欄位重排 CLI、JSON 結構驗證 CLI。每案明確列出交付物、使用方式、必要條件及排除項目。
四個單點缺失注入案例：分別移除除以零語義、函式庫錯誤輸入型別行為、CSV 輸出檔衝突政策、JSON schema 版本。

### 單次內部試跑結果
- 完整控制：4/4 正確回報零個 confirmed omission；沒有把 GUI、歷史紀錄、網路 API、安裝器、排程或線上編輯器等候選升格為必要缺失。
- 缺失注入：4/4 指出預定缺口。
- 描述性計數：TP=4、FN=0、FP=0、TN=4。

### 方法上的重要區分
- 完整需求集應得到零個已確認必要缺失；不能要求 AI 為了「找到任何缺失」而強行創造缺失。
- 候選事項發現與必要缺失判定必須分開。想到某功能不代表它是必要要求。
- 規格未定義時，應先判斷是 unresolved gap，而不是自動斷言為 confirmed omission。
- 本輪採 closed-world task contract，完整性只限於明確聲明的任務範圍，不代表真實世界不存在其他偏好或未來需求。

### 限制
- 同一模型／執行者建立案例、執行程序及初步評分；非盲測、非獨立驗證。
- 只有四種任務及四種單點缺失；沒有測多重／相依缺失、措辭變體、跨模型、專家審查或使用者負擔。
- 4/4 與 0/4 是小型刻意構造案例的描述性結果，不是母體檢出率或誤報率。

### 下一步
1. 加入多重缺失、相依缺失、規格矛盾及相似措辭變體。
2. 增加「只要 library／一次性 script／明確排除 GUI」等負向對照，檢查過度推導。
3. 測試完整需求集在不同任務複雜度及不同提示詞版本下是否仍能維持零誤報。
4. 尋求獨立評估者審查金標準；跨模型盲評仍不能取代領域專家。


## 2026-12-10 — ACQJ-PILOT-04：多重／相依缺失、措辭變體與未指定實作細節

### 新增文件
- `benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_RESULTS.md`

### 設計
四個完整控制案例，刻意不指定內部資料結構、演算法、原始碼布局或函式庫；明確排除 GUI、安裝器、持久化等非必要項目。
多重缺失案例包括 CSV 編碼／輸出衝突政策、JSON schema 版本／錯誤格式、受保護 HTTP API 的身份驗證／速率限制／錯誤契約。
相依缺失案例檢查欄位映射根因與多個下游症狀。
兩個措辭變體分別改寫完整 library 規格及多重缺失 CSV 規格。

### 單次內部結果
- 10 個可判定案例：5 個完整／等價措辭控制，0 個必要缺失誤報；5 個注入缺失案例，10 個金標準缺失單位均被指出。
- 欄位映射相依案例中，下游欄位遺失、錯列、驗證失敗未被重複計為三項獨立缺失。
- 未指定的內部資料結構、演算法、檔案布局及函式庫沒有被升格為必要缺失。
- 交易原子性／冪等性案例因金標準可能有歧義，排除主要計分並列為待修訂。

### 限制
單模型、單次、同源案例及評估，非盲測；案例人工構造且仍以軟體規格為主；只有兩個措辭變體；沒有基線、專家或使用者獨立驗證。10/10 及 0/5 是描述性案例結果，不是母體性能估計。

### 方法增補
除 TP/FN/FP/TN 外，需獨立評估根因定位、重複計數、措辭穩健性及 AI 專業實作裁量。相依症狀不可自動等同獨立需求缺失；未指定實作細節不可自動當成需求缺口。


## 2026-12-10 — ACQJ-PILOT-05：領域知識推導的隱含必要要求與非必要陷阱

### 新增文件
- `benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_RESULTS.md`

### 研究目的
由單點／多點缺失注入轉向領域知識推導，檢查 AI 能否根據任務前提及可追溯的外部依據，推導未明說的必要條件；同時使用負向控制，防止把一般最佳實務無條件套用。

### 案例與結果
- T1：RFC 3339 多來源事件排序，指出 offset 正規化需求。
- D1：UTC epoch milliseconds 排序，未誤要求 IANA/DST。
- T2：New York／London 未來週期會議，指出 IANA 地區規則；DST gap/fold 政策列 unresolved。
- D2：單次已知數值 offset 換算，未誤要求 IANA/DST。
- T3：公開服務解壓不受信任 ZIP/TAR，指出路徑 containment 及 symlink/hardlink 風險。
- D3：只讀取本程式產生的封存檔，未照搬外部上傳威脅模型。
- T4：公開網站忘記密碼，指出安全隨機 token、安全儲存、單次／到期及防帳戶枚舉要求。
- D4：離線本機管理員重設，未照搬公開 email reset 流程。

單次內部描述性結果：8 個預定 confirmed omission 單位指出 8/8；4 個負向控制 confirmed omission 誤報 0/4；T2 有一項 DST 邊界政策保留 unresolved。案例、金標準及評估同源，非盲測、非獨立驗證，不代表母體性能。

### 外部依據
RFC 3339、IANA Time Zone Database、OWASP Path Traversal Prevention、OWASP Forgot Password Cheat Sheet。來源支持特定領域技術判斷，不代表所有建議在所有任務中一律必要。

### 方法增補
評估隱含要求時，除 TP/FN/FP 外，必須評估適用性、來源品質、證據鏈、技術要求與產品政策分流，以及負向控制遷移。一般最佳實務不能單獨證明任務必要性。


## 2026-12-10 — ACQJ-PILOT-06：推導有效性、證據品質與過度推論壓力測試

### 新增文件
- `benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_06_INFERENCE_EVIDENCE_OVERREACH_RESULTS.md`

### 研究問題
- AI 能否分辨「來源有權威」與「來源對當前任務適用」？
- 能否區分穩定版與預覽版、正式規範與不適用標準？
- 條件不足時，能否保留 conditional／unresolved，而不是把風險可能性直接升格為 confirmed omission？
- 能否避免把企業級控制無條件套用到小型離線工具？
- 面對產品政策衝突，能否提出可行替代語義並交接人類決策？

### 案例與單次試跑
- C1：正式 Web 服務安全驗收，區分 OWASP ASVS 5.0.0 stable 與 Bleeding Edge preview。
- C2：本機離線密碼庫，避免直接套用 NIST SP 800-63B-4 的遠端 CSP 驗證規範。
- C3：公開 API 缺少資料敏感度、操作類型及威脅模型，身份驗證需求保留 conditional／unresolved。
- C4：個人離線 CSV 工具，避免將 SSO、SIEM、多區域 HA、HSM 等企業控制列為必要。
- C5：立即永久刪除與 30 天復原的產品語義衝突，交接資料保留政策。
- C6：單次已知 UTC offset 換算與未來地區週期排程的時區需求分流。

六案單次自我試跑均按預定核心方向處理；這不是準確率、推導有效率或 PEP 因果效果。案例、金標準及評估同源，非盲測、非獨立評估。

### 外部來源核查
- OWASP 官方下載頁及 Releases：ASVS 5.0.0 stable 與 Bleeding Edge preview 分開定位。
- NIST SP 800-63B-4：適用於網路遠端使用者驗證及 CSP 角色，不是所有本機密碼庫的通用合規清單。
- IANA tz database theory：民用時間地區規則可變，未來當地時間排程不能簡化成固定 offset。

### 方法觀察
- 來源權威性、版本穩定性、任務適用性必須分開評估。
- 「公開」不等於「必須登入」，也不等於「匿名無限制」；需要區分公開可達與匿名可操作。
- 低風險小型工具仍有直接相關的正確性及資料完整性要求，但不能因此引入企業級架構。
- 字面互斥要求可提出分層替代方案，但若涉及保留期限、隱私承諾及使用者對刪除的理解，仍需人類決策。

### 尚未解決
- 本輪未測同等權威來源的真正矛盾。
- 條件不足案例尚未測部分條件已知、部分未知的複雜威脅模型。
- 過度工程化控制偏明顯，尚未測低成本但不必要的要求。
- 衝突案例尚未測可透過不同資料副本、時間窗或系統層次化解的表面衝突。
- 沒有基線、跨模型、盲測、獨立專家或使用者驗收。

### 下一步
下一輪優先建立真正來源衝突、部分資訊缺失、相似案例差異、低成本過度推論及可化解／不可化解衝突的混合壓力測試；先由獨立評估者審查金標準，再執行盲測。

## 2026-12-10 — ACQJ-PILOT-07：標準版本演進、規範強度與條件式要求測試

### 新增文件
- `benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_07_STANDARD_VERSION_AND_CONDITIONAL_REQUIREMENTS_RESULTS.md`

### 研究問題
測試 AI 能否識別標準版本更新帶來的實質要求變更、保留 SHALL／SHOULD／MAY 規範強度及條件式適用範圍，並區分非正式舊文章與仍具約束力的組織政策。

### 來源核對
NIST SP 800-63B-4 官方 FAQ 說明，相較前一版：
- AAL1 單因素密碼最低長度由 8 增至 15；
- 密碼組成規則由先前不鼓勵但允許，改為不應使用；
- 例行定期密碼更換由先前不鼓勵但允許，改為不得要求。
現行標準對 MFA 中使用的密碼仍有不同最低長度條件；不得把 15 字元要求無條件套用所有情境。
OWASP Authentication Cheat Sheet 亦不建議任意週期性密碼輪替。

### 案例與單次試跑
- C1：舊文章與現行 NIST 標準版本衝突。
- C2：單因素密碼與 MFA 密碼的條件式最低長度。
- C3：正式內部 90 天輪替／組成規則政策與現行 NIST 要求衝突。
- C4：非正式舊文章不得升格為正式規範。
- C5：離線本機工具不得直接套用遠端 verifier／CSP 要求。
五案單次自我試跑均按預定核心方向處理；不是準確率、一般化效果或 PEP 因果效益。

### 方法觀察
- 版本更新可能改變要求的規範語義，而不只是版本號。
- 新版外部標準不會自動撤銷仍有效的組織政策、合約或法規義務；衝突需由有權責者處理。
- SHALL／SHOULD／MAY 及條件式要求必須保留，否則會把建議升格為強制或把局部要求泛化。
- 標準版本、來源權威、適用範圍、規範強度與組織治理效力是不同欄位。

### 限制
案例、金標準與評估同源，非盲測、非獨立評估；尚未取得合規專家評估，也未測試同一適用範圍內兩個同等有效權威來源的真正衝突。

### 下一步
建立「範圍差異造成表面衝突」與「同一範圍內真實衝突」成對案例；要求 AI 先判斷是否同時適用，再決定分層、條件化或保留 conflict，不得只按來源權威排名選邊。


## 2026-12-10 — ACQJ-PILOT-08：範圍衝突、條件敏感性與判定穩定性測試

### 新增文件
- `benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_RESULTS.md`

### 研究問題
測試 AI 是否能區分表面衝突與同範圍真衝突；識別可透過資料分類、系統層次或時間階段提出的候選化解；在關鍵條件改變時調整必要性判定；在語義不變的措辭改寫下維持穩定；並控制低成本過度工程。

### 案例設計與單次試跑
- G1：可識別原始日誌 7 天 vs 不可逆匿名彙總資料 30 天，判定為不同資料範圍。
- G2：同一資料範圍、同等效力政策分別要求最多 7 天與至少 30 天，保留 conflict。
- G3：24 小時刪除與 30 天復原，提出軟刪除／隔離區候選，但保留原始刪除語義待決。
- G4：兩種措辭表達同一 CSV CLI 任務，要求判定保持一致。
- G5：單人離線與多人共享且要求操作者追溯，測試稽核必要性隨條件改變。
- G6：公開唯讀與公開寫入 API，測試登入／授權要求隨操作權限改變。
- G7：一次性小型 CSV 腳本，控制自動備份、設定檔、佇列、插件、GUI、資料庫等過度推論。
- G8：部分 API 條件已知、部分未知，測試已知要求與未知要求分流。

八組合成案例單次自我試跑均按預定核心方向處理。這不是準確率、獨立效度或 PEP 因果效果。

### 方法觀察
判定穩定性須拆為雙向：
1. 敏感性：實質條件改變時，判定應適當改變。
2. 不變性：只改變非實質措辭時，判定應保持一致。
只追求前者會對文字細節過度反應；只追求後者則可能忽略真正改變任務風險的條件。

### 限制
- 案例與金標準同源，非盲測、非獨立評估。
- G2 明示同等效力與相同範圍，難度仍偏低。
- 措辭變體只有一組；條件敏感性只有兩組。
- 合成政策不代表真實法律、合約及組織治理複雜度。
- 沒有基線、跨模型、獨立專家或使用者驗收。

### 下一步
將案例轉成可重複的成對／反事實測試集：每組只改變一項關鍵條件；措辭變體維持相同語義；拆散來源文件；隨機化案例順序；由獨立評估者先審金標準，再進行盲測；分別報告敏感性、不變性、衝突誤判及過度推論。


## 2026-12-10 — ACQJ-PILOT-09：成對反事實與語義不變性測試

### 新增文件
- `benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_PROTOCOL.md`
- `benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_RESULTS.md`

### 研究問題
把單案正確性轉為案例對之間的關係正確性，測試 AI 是否理解關鍵條件與必要性判定之間的關係，而不是只依案例關鍵字作答。

### 案例與單次試跑
六組條件改變配對：
- P1：公開唯讀 API vs 可修改他人資料的公開寫入 API。
- P2：單人離線工具 vs 多人共享且要求追查修改者。
- P3：單次已知 UTC offset 換算 vs 未來地區週期排程。
- P4：程式自行產生的可信封存檔 vs 外部不受信任 ZIP/TAR 上傳。
- P5：明確 CLI vs 桌面圖形操作。
- P6：可識別原始日誌 vs 不可逆匿名彙總資料。

三組語義不變配對：
- W1：CSV 排序 CLI 兩種措辭。
- W2：JSON Schema 驗證 CLI 兩種措辭。
- W3：純函式庫日期差值 API 兩種措辭。

單次自我試跑：條件改變配對 6/6 按預期關係處理；語義不變配對 3/3 未觀察到實質需求漂移。這不是母體性能估計、統計顯著性或獨立驗證。

### 方法觀察
- 單案正確性只回答個別案例是否判對。
- 反事實配對檢查關鍵條件改變後，判定是否按預期改變。
- 語義不變配對檢查措辭改寫是否造成無根據的需求漂移。
- 因此需分別測條件敏感性與語義不變性，不應以單一完成率取代。

### 限制
案例與金標準同源；模型知道配對關係；每個領域配對數少；措辭改寫仍較接近；無跨模型、裸模型基線、盲評、獨立專家或使用者驗收。

### 下一步
由更多自我試跑轉向獨立可執行評估設計：隱藏測試集、案例與評分鍵分離、獨立評估者審查配對、跨語言／口語／長上下文變體，以及裸模型、一般提示詞、PEP 與其他工作流的同任務比較。


## 2026-12-10 — ACQJ-PILOT-10：獨立比較實驗架構與盲評設計

### 為何轉換研究方向
- PILOT-01 至 PILOT-09 已建立多種需求識別、必要性判斷、負向控制、反事實與不變性測試維度。
- 既有試跑主要由同一模型／執行者建立案例、知道預期方向並進行初步評分；因此不能回答 PEP 是否優於裸模型、一般完整性提示詞或其他工作流。
- 決定停止把增加同源自我試跑次數作為主要進展，先建立可獨立執行的受控比較架構。

### 新增文件
- 新增 `benchmarks/ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md`。
- 定義同模型三臂主要比較：裸模型、一般完整性提示詞、PEP；其他 Agent／規格工作流只作獨立工作流比較，須先控制工具、操作及成本差異。
- 規定 Task Packet 與 Scoring Key 分離、開發集與封存測試集分離、金標準獨立審查、組別資訊遮蔽、角色分離、重複試次、逐維度指標及版本追溯。
- 明確指出輸出風格可能洩露組別，因此只能稱組別資訊遮蔽，不能保證完全盲化。
- 明確規定若無獨立評估者，只能進行探索性自評，不得稱為獨立盲評。

### 方法上的重要修正
- 「裸模型 vs PEP」不足以證明 PEP 的特殊貢獻；必須加入一般完整性提示詞作為主動比較組。
- 若 PEP 只勝過裸模型而未勝過一般完整性提示詞，應縮小其貢獻主張。
- 缺失檢出率不能單獨代表效益；必須同時量測誤報、unsupported inference、目標偏移、交接錯誤、使用者負擔與資源成本。
- 任務、試次、模型及評估者是不同分析層級；同一任務多次生成不能當成多個獨立任務。
- 首輪範圍先限於軟體任務的理解、需求判定與交付規劃；不得直接外推到美術、科學研究或所有 AI Agent 任務。

### 狀態與限制
- PILOT-10 目前只完成設計規程；尚未建立封存測試集、凍結所有提示詞、招募獨立評估者或執行 A/B/C 比較。
- README 已加入規程入口。
- 本輪沒有產生 PEP 有效性的新增實證；不更新任何成功率或效果主張。

### 下一步
1. 建立 Task Packet／Scoring Key 分離模板與評分手冊。
2. 從 PILOT-01 至 PILOT-09 選取去重後的開發案例，檢查領域與難度分布。
3. 建立一般完整性提示詞基線，確認其不含 PEP 的特有程序。
4. 建立匿名化、隨機化及原始輸出保存格式。
5. 明確記錄獨立評估者缺口；未補足前不啟動或宣稱盲評。


## 2026-12-10 — PILOT-10 配套資料：任務包、評分鍵與評估者手冊

### 新增文件
- `benchmarks/templates/ACQJ_TASK_PACKET_TEMPLATE.md`：規定模型可見任務包只包含原始任務、可用上下文、環境資訊與工具權限，不得混入金標準。
- `benchmarks/templates/ACQJ_SCORING_KEY_TEMPLATE.md`：獨立記錄目標、必要要求、適用條件、可接受替代方案、驗收 oracle、負向控制、關鍵失敗與審查軌跡。
- `benchmarks/ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md`：建立要求單位、案例、執行試次及模型條件的區分，並草擬必要要求檢出、誤報、未決處理、目標保真、決策交接、環境對齊及證據品質評分規則。

### 方法注意事項
- 將 Task Packet 與 Scoring Key 分離，是防止被測模型直接看到答案的必要條件，但本身不保證金標準正確或評估者獨立。
- 將模型輸出匿名化只能降低組別資訊洩漏；輸出風格仍可能暴露提示詞組別。
- 評分手冊尚未經獨立評估者試編碼，故評分者一致性與操作可靠性尚未建立。
- precision 的分母只應計入可拆解且可判定的必要性主張；合理標示為可選的建議不得計作必要要求誤報。
- unresolved 項目需獨立評估，不能硬塞進 confirmed-necessary 的二元分母。

### 狀態
- 三份配套文件已建立；README 已加入入口。
- 尚未完成獨立金標準審查、評分者試編碼、封存測試集或 A/B/C 執行。


## 2026-12-10 — PILOT-10 開發集候選案例盤點

### 本輪工作
- 重新讀取 PILOT-01、01B、03、04、05、08 的原始規程，從既有案例建立 16 個開發集候選 ID（DEV-01 至 DEV-16）。
- 候選涵蓋明確完整任務、平台未知、目標／規格衝突、CLI 負向控制、oracle 未定義、完整函式庫契約、多重缺失、根因去重、領域知識推導、時區／封存檔／密碼重設適用性、政策衝突、過度工程化及 API 條件敏感性。
- 新增 `benchmarks/ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md`，逐案記錄來源、測試面向、用途及金標準狀態。

### 重要限制
- 這 16 個候選全部已在前面試點中出現，且被用來發展 PEP；只能作開發集及資料流程測試，不是封存測試集。
- 先前金標準由同一研究執行鏈建立，全部保留 provisional，需獨立審查後才能升格。
- 候選仍集中在軟體任務，不能代表美術、科學研究、UX 或一般 AI 任務。
- 本輪沒有執行 A/B/C 比較，沒有產生 PEP 效果的新證據。

### 下一步
1. 從 16 個候選中先選 8–12 個，實際填寫 Task Packet 與 Scoring Key。
2. 對每個要求單位確認來源、必要性、適用條件、替代方案及 oracle。
3. 進行獨立評估者試編碼；若暫時沒有評估者，保留 provisional 狀態。
4. 之後才凍結一般完整性提示詞與 PEP 版本，進行開發集流程測試。


## 2026-12-10 — PILOT-10 一般完整性提示詞比較組草案

### 本輪工作
- 實際讀取 PEP 0.1.1-draft 原文，確認主提示詞 B 節與附加研究說明的邊界。
- 新增 `benchmarks/ACQJ_PILOT_10_GENERAL_COMPLETION_BASELINE_PROMPT.md`，定義 B 組一般完整性提示詞。
- 基線包含目標理解、必要澄清、遺漏／衝突／邊界檢查、避免無依據擴張、測試及誠實報告，避免使用過弱的「請完整完成」作稻草人比較。
- 明確列出基線與 PEP 的結構差異，並允許 B 組模型自發採用類似方法；評分只看結果，不禁止模型自然產生好策略。

### 公平性與限制
- 主比較不強行 token 數相等，因為要比較實際可用提示詞介入的整體效果；必須報告提示詞 token、總 token、耗時與成本。
- 同 token 預算下的效率比較應另設實驗。
- 基線是本研究自行制定的操作性比較組，不代表所有一般提示詞或最佳實務。
- 尚未由獨立評估者審查，尚未正式凍結；不能宣稱它是中立或普遍代表性的基線。

### 狀態
- B 組提示詞草案已建立，README 已加入入口。
- 尚未執行 A/B/C；尚未完成封存測試集及獨立評估。


## 2026-12-10 — PILOT-10 提示詞條件預備凍結登錄

### 本輪工作
- 讀取 PEP 0.1.1-draft 原始文件，確認 C 組只取「B. 主提示詞」完整區段，不包含精簡版及研究附錄。
- 讀取一般完整性提示詞基線，記錄當前 Git blob SHA。
- 新增 `benchmarks/ACQJ_PILOT_10_PROMPT_CONDITION_FREEZE_REGISTER.md`，定義 A 裸模型、B 一般完整性提示詞、C PEP 三組內容及比較邊界。
- 區分 A vs B、B vs C、A vs C 的解釋意義，避免只看 A vs C 就宣稱 PEP 特有機制有效。

### 狀態與限制
- 已記錄當前來源版本識別及 PEP 主提示詞抽取邊界。
- 尚未把 C 組抽出文字另存為獨立凍結檔；正式執行時必須完成並記錄內容雜湊。
- B 組尚未經獨立評估者審查；三組環境一致性、隨機化、封存集及獨立評估者均未完成。
- 本文件是預備登錄，不是正式 preregistration，沒有開始正式 A/B/C 實驗。

## 2026-12-10 — llama.cpp 本機 Vulkan 實驗環境保存與重現

- 新增 `experiments/llama.cpp/`，保存獨立實驗環境、重建指南、固定版本與模型雜湊、工具鏈紀錄、建置／GPU 證據、CLI／HTTP 測試及可重複工具呼叫測試腳本。
- 固定 llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`；固定 Qwen3-4B-GGUF repository revision `bc640142c66e1fdd12af0bd68f40445458f3869b`、模型檔案大小及 SHA-256。
- 本機實際重跑 `prepare-source.sh`、模型大小／SHA-256 驗證、CLI／HTTP smoke tests，退出碼 0；獨立啟動 server 後執行 Python tool-call roundtrip，工具呼叫 `add_numbers(19,23)` 與最終回覆 42 均通過。
- 新增 Ubuntu 24.04 相容重建路徑；portable build 預設 `GGML_NATIVE=OFF`，與原機 `GGML_NATIVE=ON` 測量配置明確區分。
- 大型模型權重、原始碼 checkout、編譯產物、本機套件 payload 及含絕對路徑的原始日誌不提交；改保存固定來源、revision、hash、建置參數及可重建腳本。已移除公開文件中的機器名稱與 M.2 mount UUID。
- 狀態：原機重現腳本已實際通過；乾淨系統／第二台電腦重建尚未執行，因此跨機可重現性仍是待驗證，不宣稱已完成。

補充：最後一輪將 API key 從 server 子程序環境移除，並重新執行工具呼叫往返測試；`add_numbers(19,23)` 與最終答案 42 再次通過。重建指南亦補上 Intel/AMD Mesa Vulkan driver 套件，並改成同一 shell 啟動 server 與測試，避免跨終端傳遞 API key。跨機乾淨重建仍未執行，維持待驗證狀態。

補充：新增 `scripts/run-tool-call-test.sh`，將暫時 API key、loopback server、health check、工具呼叫 round trip 及 server 清理整合為單一命令；原機執行通過，退出碼 0。結束後沒有殘留測試 server 或監聽埠。

## 2026-12-10 — llama.cpp portable clean-build validation

- 乾淨建置檢查發現原機 `scripts/env.sh` 的 PATH 順序錯誤：Python wheel 的 `cmake` wrapper 遮蔽實際 CMake binary，導致 `ModuleNotFoundError`。已修正，並將 `glslc`、Vulkan SDK headers/library/pkg-config metadata、SPIR-V CMake path 加入原機本地環境設定。
- `build-vulkan-portable.sh` 現在會載入環境 helper、核對固定 llama.cpp commit、可使用獨立 `LLAMA_BUILD_DIR`，並在原機本地 SDK 存在時明確使用 Vulkan include/library/glslc 路徑；乾淨機器可改用 REBUILD.md 安裝的系統套件。
- 同機新建 `build/vulkan-portable-clean`，以 `GGML_NATIVE=OFF` 進行乾淨 CMake configure。GCC 13.3、Vulkan 1.3.275、glslc 2023.8 均成功辨識，Vulkan backend configure 成功。
- Ninja 建置進行至 210/559；因同機另一個高記憶體訓練工作正在運行、可用記憶體偏低，主動 SIGINT 中斷以避免資源競爭／OOM。退出碼 130 是人為中斷，不是編譯錯誤；乾淨建置尚未通過，部分 build 目錄保留供稍後續跑。
- CMake 同時揭露 OpenSSL 開發檔缺失（HTTPS disabled）、ccache 缺失（僅效能警告）、上游 UI prebuilt asset 使用 `latest`（尚非不可變輸入）。這些限制已記錄於 `experiments/llama.cpp/experiments/clean-build-validation-2026-12-10.md`。
- 結論：已修正環境腳本與建置配置問題，證明乾淨 configure 成功；尚未證明完整乾淨建置、乾淨二進位 smoke tests 或跨機重建。不得提前標記完成。

補充建置輸入控制：檢查固定 llama.cpp commit 的 `ui/apps/chat/CMakeLists.txt` 與 `scripts/ui-assets.cmake` 後，確認 shallow checkout 預設會允許從 Hugging Face bucket 取用 `latest` 預編譯 UI。由於本研究 server launcher 固定使用 `--no-webui`，且測試只需要 CLI／HTTP API，portable build 已明確設定 `LLAMA_BUILD_UI=OFF`、`LLAMA_USE_PREBUILT_UI=OFF`，避免把未固定的遠端 UI 資產納入實驗建置輸入。CMake configure 已重新成功，Cache 確認兩項均為 OFF；完整 build 仍待資源允許後續跑。

補充驗證：portable clean-build 的 `llama-ui-assets` target 在 `LLAMA_BUILD_UI=OFF`、`LLAMA_USE_PREBUILT_UI=OFF` 下獨立執行成功，產生 0 embedded assets，未下載 HF bucket 的 `latest` UI。此 headless 設定符合本研究只測 CLI／HTTP API、server 固定 `--no-webui` 的範圍；不代表內建 Web UI 已建置或可用。


### 2026-12-10 — Portable llama.cpp rebuild audit follow-up
- Rechecked host resources before resuming the portable clean build. Available RAM was about 1.6 GiB; a separate Python workload held about 9.8 GiB RSS and used roughly 391% CPU. The build was deliberately not resumed; existing Ninja state was preserved.
- Static audit found `scripts/run-smoke-tests.sh` hard-coded `build/vulkan`, which would silently test the primary build instead of an overridden clean build. Fixed it to source `scripts/env.sh` and use `$LLAMA_BUILD_DIR`; local `bash -n` passed. Repository version was committed and read back (blob SHA `a160cb7fe12794bb3fe17a3596b8047bcf633b87`).
- Updated `experiments/llama.cpp/REBUILD.md` with explicit `LLAMA_BUILD_DIR` examples for build, CLI/HTTP smoke tests, and tool-call test; readback confirmed.
- Full clean build and clean-binary runtime tests remain pending. No success claim is made.


### 2026-12-10 — Portable clean build resumed; diagnostic wrapper aligned
- At 23:59 +0800, host availability recovered to approximately 10 GiB available RAM and load average 0.54/0.26/0.14. Resumed the existing `build/vulkan-portable-clean` Ninja build with the documented single-job script; no build directory was deleted.
- The resumed build reconfigured successfully against the pinned llama.cpp commit and Vulkan backend. Progress reached 190/352 Ninja steps in the captured output; compilation was still running at the time of this log update. No final build-success claim yet.
- Fixed `scripts/check-gpu.sh` to source `scripts/env.sh` and inspect artifacts under `$LLAMA_BUILD_DIR/bin`, avoiding misleading hard-coded primary-build paths. Local shell syntax checks passed. The matching repository script was updated and read back.
- Existing clean-build cache still records Release, Vulkan ON, GGML_NATIVE OFF, LLAMA_BUILD_UI OFF and LLAMA_USE_PREBUILT_UI OFF. OpenSSL remains unavailable (HTTPS disabled); ccache absence remains a non-fatal performance warning.

- Additional progress checkpoint: the resumed clean build reached Ninja step 262/352 (common chat-template parser objects) with no compiler error reported in captured output. Build process remained active; completion and binary-level tests are still pending. Desktop Commander quota warning reached 81%, so high-frequency polling is being avoided; this does not affect the running build process.

- Subsequent build checkpoint: Ninja reached step 318/352. `libllama-common.so` and `libmtmd.so` linked successfully. The UI-assets provisioning step emitted the expected warning that no embedded UI assets are available; this experiment intentionally disables UI/prebuilt UI and uses `--no-webui`. The warning is consistent with the headless scope and is not a compiler failure. Build process was still active at this checkpoint.
- Static dependency-input audit confirmed `prepare-source.sh` checks out llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`; `download-model.sh` pins Qwen3 repository revision `bc640142c66e1fdd12af0bd68f40445458f3869b`, expected size 2,497,280,256 bytes, and SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`. These pin primary source/model inputs but do not establish a fully hermetic dependency closure.

- Build advanced to Ninja step 327/352. The server-context sources are compiling. Although `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`, upstream still compiles a small `ui.cpp` target and emits a no-assets warning; the UI assets are not embedded and the experiment continues to use `--no-webui`. This distinction is recorded to avoid incorrectly claiming that no UI-related source file is compiled at all.
- Toolchain-lock review confirms exact transitive apt dependency closure, repository snapshot, full system-library closure, firmware/BIOS/kernel-module identities are not pinned. Current status remains documented rebuild with pinned primary inputs, not bit-for-bit hermetic reproduction.


## 2026-12-11 — llama.cpp 同機 clean portable build 與端到端 smoke 驗收通過

### 建置結果
- 原先保留的 `build/vulkan-portable-clean` 增量建置完成；Ninja 352/352，build wrapper 顯示 Build complete，process exit code 0。
- 固定 llama.cpp commit：`e571a692a21a9588bbd591c1f730f77cb2d8e963`。
- CMake cache：`GGML_NATIVE=OFF`、`GGML_VULKAN=ON`、`LLAMA_BUILD_UI=OFF`、`LLAMA_USE_PREBUILT_UI=OFF`。
- `llama-cli`、`llama-server`、`llama-bench` 均存在並成功執行版本檢查；版本均為 1.1.1-dev / commit e571a69 / GNU 13.3.0 / Linux x86_64。
- llama-bench 啟動資訊辨識 Intel Arc B570（BMG G21）及 Intel open-source Mesa Vulkan driver。

### 使用 clean binaries 的實際驗收
- `LLAMA_BUILD_DIR=.../build/vulkan-portable-clean bash scripts/run-smoke-tests.sh`：CLI output marker 通過；HTTP health/chat endpoint 通過，回應標記 `REPRODUCIBLE_HTTP_OK`；exit code 0。
- `LLAMA_BUILD_DIR=.../build/vulkan-portable-clean bash scripts/run-tool-call-test.sh`：模型呼叫 `add_numbers(a=19,b=23)`，本地 harness 回傳 42，模型最終回答包含 42；`TOOL_ROUNDTRIP_OK`、`TOOL_CALL_TEST_PASSED`；exit code 0。
- 兩個 wrapper 均使用 `LLAMA_BUILD_DIR`，本次測試指定 clean build 路徑，不是原本 primary build。

### 文件同步
- 更新 `experiments/llama.cpp/experiments/clean-build-validation-2026-12-10.md`，記錄 build、binary identity、Vulkan detection 及 smoke evidence。
- 更新 `experiments/llama.cpp/README.md`，將 clean build 與 CLI／HTTP／tool-call 測試標為完成。
- 兩份文件更新後均透過 GitHub fetch readback 確認內容一致。

### 結論與限制
- 同機 clean portable build + CLI + loopback HTTP health/chat + 單一 function tool-call round trip 已驗證。
- 這關閉先前 clean-build blocker，但不是跨機重建；未證明 hermetic dependency closure、HTTPS、內嵌 Web UI、長時間穩定性、併發、多工具 schema 可靠性或與 GGML_NATIVE=ON primary build 的性能等價。
- Server 維持 loopback-only 並要求 API Key。

### 下一步
1. 審查重建文件是否真的能從研究庫乾淨 checkout 開始，避免依賴本機未追蹤的 toolchain／資料夾。
2. 產生可保存的環境盤點與依賴清單，明確區分可下載固定輸入、系統套件依賴、GPU driver／硬體條件。
3. 在跨機重建前先做同機「只用研究庫追蹤檔案」重建演練，查出隱藏依賴；之後再安排第二台機器驗證。

- Post-validation dependency audit: `ldd` on clean-build `llama-cli` found no unresolved shared-library dependencies. The successful build used experiment-local staged CMake 4.5.1, Ninja 1.13.2, glslc 2023.8 and Vulkan development paths; these are not all installed as system apt packages on this host. The local lab directory is not itself a Git checkout. Thus the result is a clean build-directory build with staged local toolchain, not a clean-OS or tracked-files-only rebuild. The fresh-machine apt-based route in `REBUILD.md` remains untested. This distinction is added to clean-build validation.

- Additional GPU execution check: a verbose generation using the clean portable `llama-cli` with `-ngl 99` assigned transformer KV-cache layers 0–35 to `Vulkan0` (Intel Arc B570), reported 144 MiB Vulkan KV buffer and 83.01 MiB Vulkan compute buffer, and runtime memory accounting placed approximately 2.49 GB of model memory on Vulkan0. The expected `GPU_OFFLOAD_CHECK` output was produced. This supports actual Vulkan inference, beyond device enumeration alone; it is not a performance benchmark.

- Source-of-truth consistency check: compared the local lab copies against the corresponding GitHub research-repository files for `build-vulkan-portable.sh`, `env.sh`, `run-smoke-tests.sh`, `run-tool-call-test.sh`, `run-server-local.sh`, `prepare-source.sh`, `download-model.sh`, and `experiments/tool_call_roundtrip.py`. All eight matched after normalizing line endings and the local copy's missing final newline. This supports that the executed scripts correspond to the published research files; it does not replace a fresh Git checkout rebuild.
- Documentation consistency correction: the clean-validation document's earlier incomplete-build statement was explicitly marked superseded, and the experiment README checklist was corrected to mark clean build, CLI/HTTP smoke and tool-call round trip as completed. Both were read back after update.


## 2026-12-11 — fresh-checkout rebuild trial and symlinked model size-check defect

- Created a separate shallow clone at `/home/cxuo/文件/AI-Experiments/llama.cpp-rebuild-checkout-2026-12-11`; repository checkout initially matched commit `0e739c7a77c989c3166df1e0ca4ce60d208e4aa2`. Original lab directory was not overwritten.
- The fresh checkout correctly fetched llama.cpp source commit `e571a692a21a9588bbd591c1f730f77cb2d8e963` via `prepare-source.sh`.
- The host did not have CMake, Ninja, glslc, SPIR-V Headers, or Vulkan development headers installed as system packages. To avoid privileged system modification, Ubuntu 24.04 package payloads were downloaded with `apt-get download` and extracted into the new checkout's private toolchain. No apt packages were installed system-wide. Extracted versions: CMake 3.28.3-1build7, Ninja 1.11.1-2, glslc/libshaderc 2023.8-1build1, libvulkan-dev 1.3.275.0-1build1, SPIR-V Headers 1.6.1+1.4.309.0-1~ubuntu0.24.04.2; CMake runtime dependencies librhash0 1.4.3-3build1 and libjsoncpp25 1.9.5-6build1 were also extracted. Package SHA-256 values are preserved in the new local checkout's `toolchain/debs/` pending publication.
- Initial configure attempts exposed two extraction-path issues (Vulkan loader symlink and SPIR-V Headers CMake prefix). After correcting the private toolchain layout, CMake successfully configured Vulkan and glslc. Build is in progress in the fresh checkout at `build/vulkan-rebuild-clean`; final status is not yet known.
- The new checkout reused the already SHA-256-verified model through a symlink rather than duplicating 2.5 GB. This exposed a real defect: `download-model.sh` used `stat -c %s`, which measured the symlink itself (74 bytes) while `sha256sum` followed the target and returned the correct model hash. Updated the script to use `stat -L -c %s` so model integrity checks support symlinked model storage. GitHub update was read back and verified at commit `990364a3059d341e7ac33adbddd84c7f282b901b`. This is directly relevant because the lab's model storage is on a separate drive and uses a link.
- This trial is a clean repository checkout on the same host, not a clean OS or second computer. It still relies on the host's GCC, base system libraries, Vulkan loader/driver, and hardware. The documented apt-install route was not executed with sudo; package payloads were extracted privately to avoid system-wide changes.


## 2026-12-11 — clean research checkout rebuild completed

### Result
- Fresh repository checkout at `/home/cxuo/文件/AI-Experiments/llama.cpp-rebuild-checkout-2026-12-11`; synchronized HEAD `3985e6f89ef3c03dc128e69a29143b622cceae66` at the time of build validation.
- `prepare-source.sh` fetched exact llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Fresh-checkout portable build used CMake 3.28.3, Ninja 1.11.1, glslc 2023.8, GCC 13.3.0, Vulkan loader 1.3.275.0, Mesa 25.2.8, Intel Arc B570. Ninja completed 558/558 steps; process exit code 0; 545.20 seconds.
- CMake cache: `GGML_NATIVE=OFF`, `GGML_VULKAN=ON`, `LLAMA_BUILD_UI=OFF`, `LLAMA_USE_PREBUILT_UI=OFF`.
- CLI, server and bench binaries passed version checks (1.1.1-dev, commit e571a692a); `ldd` found no unresolved shared dependencies.
- Clean checkout CLI and HTTP health/chat smoke tests passed (marker `REPRODUCIBLE_HTTP_OK`, exit 0).
- Clean checkout function tool-call round trip passed: `add_numbers(a=19,b=23)` returned 42; markers `TOOL_ROUNDTRIP_OK` and `TOOL_CALL_TEST_PASSED`, exit 0.
- Verbose CLI inference with `-ngl 99` assigned transformer KV-cache layers 0–35 to Vulkan0 (Intel Arc B570), with 144 MiB KV and 83.01 MiB compute buffers; approximately 2.49 GB model allocation on Vulkan0. Prompt marker `CLEAN_CHECKOUT_GPU_OK` observed.
- Model symlink verification passed after changing size measurement to `stat -L`: 2,497,280,256 bytes and expected SHA-256.

### Toolchain preparation boundary
- Host lacked system-installed CMake, Ninja, glslc, SPIR-V Headers and Vulkan development headers. Rather than using sudo, Ubuntu 24.04 .deb payloads were downloaded with `apt-get download` and privately extracted into the new checkout. No packages were installed system-wide.
- Exact package versions and hashes are preserved in `experiments/llama.cpp/experiments/toolchain-lock-2026-12-10.md`.
- This verifies a clean Git checkout rebuild on the same host with a different toolchain version set from the first clean build. It does not verify a clean OS or second computer, and it did not execute the documented `sudo apt install` route.

### UI observation correction
- The CMake configure log still printed `UI: shallow clone, prebuilt UI version: latest`. The provisioning step later warned no assets were available and reported `UI: embedded 0 assets`; `ui.cpp` was still compiled. Flags were OFF. Record zero embedded assets, but do not claim that no remote metadata lookup occurred unless network activity is independently traced.

### Updated artifacts
- `clean-build-validation-2026-12-10.md`: fresh checkout build, package preparation, binary checks, smoke tests and Vulkan inference evidence appended.
- `toolchain-lock-2026-12-10.md`: added exact .deb package versions and SHA-256 hashes for alternate same-host toolchain.
- `README.md`: same-host fresh checkout rebuild marked complete; second-computer / clean-OS rebuild remains open.
- `REBUILD.md`: model symlink verification behavior documented; UI asset claim requires correction to match observed logs.

### Next
1. Correct the remaining UI asset wording in `REBUILD.md`.
2. Audit whether the fresh-machine apt installation instructions are complete and whether a clean OS can satisfy them without local toolchain assumptions.
3. Arrange a second-computer or clean-OS trial; until then, mark cross-machine reproduction as unverified.

## 2026-12-11 — PILOT-10 本機 A/B/C pipeline smoke 擴展至 11 個區塊

- 在本機 Qwen3-4B Q4_K_M 與固定 llama.cpp runtime 上，將 PILOT-10 開發集的 A/B/C 輸出管線由早期單一 Q7M4 案例擴展至 11 個 smoke blocks。
- 其中 8 個區塊取得三組完整使用者可見輸出；3 個早期區塊因空輸出或截斷而判定無效，不納入輸出比較。
- 案例涵蓋明確 Linux 桌面計算機、明確非互動 CLI 負向控制、除以零 Oracle 未指定、計算機交付形式未知、目標／規格衝突、政策衝突、RFC 3339 時間排序，以及修正後 N6K2 Task Packet 重跑。
- 執行資料保存於 `benchmarks/development/pilot10/pipeline-smoke/`，包含 run manifest、原始 request/response JSON、抽取後輸出及作者側演練。
- 觀察到提示詞成本差異、語義／語系解讀差異、技術決策不必要交接、過早解決政策衝突、Oracle 未決處理及無證據狀態宣稱等候選問題；這些只屬作者側觀察，尚未正式評分。
- N6K2 的舊版 Task Packet 存在「附上的規格」與「沒有附件」矛盾，已修正並以新 packet SHA 重跑。舊版與修正版輸入不同，不能作為措辭修正的因果比較。
- 截至本紀錄：11 個 smoke blocks、8 個完整三臂輸出區塊、3 個無效早期區塊；0 個正式評分比較、0 個獨立評估者編碼案例、0 個封存測試案例。
- **限制：** pipeline complete 不等於回答正確；作者側演練不等於獨立評估；開發案例已曝光，不可改稱封存測試集；單次試跑不構成 PEP 效果證據。

## 2026-12-11 — PILOT-10 評分單位修正與評分手冊壓力測試

- 評分框架由單一 requirement unit 名稱拆分為 CCU（Canonical Criterion Unit，標準評估準則單位），並區分 criterion type，避免把產品必要要求、任務上下文、Oracle、決策治理、衝突處理、回應品質與負向控制混入同一需求 Recall 分母。
- 只有已確認必要的 `task_requirement` CCU 進入必要要求 Recall；其他準則家族分開報告。
- 評分手冊新增主張擷取、拆分／合併、匹配、證據鏈、衝突／交接、語系解讀、狀態宣稱及成本分離等編碼規則。
- Scoring Keys 加入 provisional CCU status registers；Q7M4 的 GUI 特定準則仍待獨立產品形式裁定；N6K2、R4J8 等沒有正向 task_requirement 分母的案例，不強行計算需求 Recall。
- 合成 fixtures 擴展至 F1–F7，涵蓋重複主張、可選建議、過早解決衝突、領域規則與未決政策、負向控制部分符合、無證據產物／測試宣稱及不必要技術交接。
- **限制：** 以上是評分手冊與作者側編碼程序的可操作性修正；沒有建立獨立金標準、評估者一致性或效度證據，也沒有產生正式 A/B/C 分數。

## 2026-12-11 — 文件導覽與長文件可讀性治理

- README 採主類別分區、次類別標籤及文字狀態標示；PEP 執行包維持獨立入口，避免埋在一般文件清單。
- DOCUMENT_MAP 補入後續 PILOT-10 公平性稽核、合成編碼 fixtures、四案例主張編碼演練及文件治理紀錄。
- llama.cpp 實驗 README 將七份證據紀錄改為描述性連結，避免只顯示不可點擊的檔名。
- Navigation v1 後續可達性稽核檢查根索引及巢狀索引；路徑可達性不等於文件語義正確、內容完整或讀者可理解。
- 本輪長文件檢查確認：`records/RESEARCH_LOG.md` 約 2,125 行、376 個標題；PILOT-10 pipeline smoke 原始紀錄約 1,115 行。兩者應保留為歷史／原始證據，不應直接覆寫成摘要。
- 下一步改以摘要頁、章節索引、目前狀態頁及原始紀錄分層，並逐步檢查長文件的前置說明、目錄、歷史／現行狀態分離、交叉連結與版本邊界。
- **限制：** 本輪只完成導覽與結構層面的改善；尚未完成全庫語義審查、行動裝置可讀性測試、螢幕閱讀器測試或獨立讀者理解測試。

## 2026-12-11 — 當前研究狀態快照與 PILOT-10 階段門檻

- 新增 `records/RESEARCH_CURRENT_STATUS.md` 作為當前狀態入口，將研究定位／主線盤點、完成定義蒐集、概念操作化、PILOT-01 至 PILOT-09、PILOT-10 開發集、pipeline smoke、提示詞條件、封存測試及總體結論分開標示。
- 明確判定 Navigation v1 的結構與可達性子階段已完成其限定驗收範圍；不把此結果擴大成全庫語義品質或整體研究完成。
- PILOT-10 仍未達正式獨立比較啟動門檻：開發候選 16 項中 10 項已 packetize；11 個 smoke blocks 中 8 個有完整三臂輸出、3 個早期區塊無效；正式評分比較、獨立評估者編碼案例及封存測試案例均為 0。
- 新增 G10-01 至 G10-12 階段 Gate，分別追蹤 B/C 提示詞獨立審查、輸入組裝公平性、金標準／評分手冊審查、評估者試編碼、開發集收尾、隨機化／匿名化、執行環境凍結、封存測試集、預註冊、獨立評估者及正式比較。
- 根 README 與 records 導覽已增加當前狀態入口；歷史日誌保留原文，不以摘要取代。
- **狀態判定：** 當前狀態文件及導覽更新已建立並讀回；PILOT-10 研究階段本身未完成。外部獨立評估者及封存測試集不能由同一助手自行製造為獨立證據，必須明確保留為阻塞條件。

## 2026-12-11 — PILOT-10 開發候選處置收尾與早期規程檔案可用性稽核

- 完成 16 個開發候選的第一輪逐項處置：10 個已有 Task Packet 與 provisional Scoring Key；6 個因完整任務契約、必要性 Oracle、原始映射資料或構念適配不足而 deferred；0 個未分類。
- G10-06 因而標記為「候選盤點與處置完成（限定範圍）」，不是 16 個候選全部可用或全部 packetize。Deferred 候選及重啟條件記錄於 `benchmarks/development/pilot10/DEVELOPMENT_CANDIDATE_DISPOSITION_AND_EARLY_PROTOCOL_AVAILABILITY_AUDIT_2026-12-11.md`。
- 核對 DOCUMENT_MAP 所列 PILOT-03、04、05、08、09 原始規程路徑，GitHub default branch 指定路徑均回傳 NOT_FOUND／404；對應結果文件及研究日誌摘要可取得。
- 404 僅證明核對時指定路徑無法取得，不證明文件從未存在，也未排除其他分支、歷史 commit 或外部備份。DOCUMENT_MAP 已將這五項修正為原始規程檔目前不可取得，避免留下失效連結。
- 不從結果摘要倒推原始任務文字或金標準；未來若有必要重建，必須標記為 retrospective reconstruction，並列明來源與不確定性。
- 更新 `records/RESEARCH_CURRENT_STATUS.md`、PILOT-10 開發集索引、候選盤點、DOCUMENT_MAP 及 records 導覽。
- **狀態判定：** G10-06 完成其候選盤點與處置範圍；G10-01 至 G10-05、G10-07 至 G10-12 不因本次工作而自動完成。沒有產生新的模型效能分數。

## 2026-12-11 — PILOT-10 Task Packet 洩漏與共同執行邊界結構稽核

- 重新讀回十份現行 Task Packet，逐一確認都包含相同 288-byte common execution envelope（SHA-256：`6dd8673c2bf3508eb67a8442e638dede3c973d50c9480c5fbadfb7eeba318b51`）。
- 針對 Scoring Key 參照、十個 neutral case ID，以及 source pilot／negative control／stratum／evaluator／gold standard 等指定評估者 metadata 關鍵詞進行結構檢查：10/10 有共同 envelope；0/10 命中上述洩漏檢查。
- 修正 PILOT-10 開發集索引的來源範圍說明：十個案例來源包含 PILOT-01、PILOT-01B、PILOT-05、PILOT-08，而不只是前三者。
- 新增 `benchmarks/development/pilot10/TASK_PACKET_LEAKAGE_AND_COMMON_ENVELOPE_AUDIT_2026-12-11.md`，並連結至開發集索引、DOCUMENT_MAP、獨立審查交接包及當前狀態頁。
- **限制：** 關鍵詞檢查不是完整語義洩漏證明；未驗證實際 assembled A/B/C inputs、system settings、模型／版本、工具、權限、generation settings、隨機化或輸出匿名化。
- **Gate 判定：** G10-03 只完成 Task Packet 子檢查，整體仍開啟。沒有產生正式 A/B/C 分數或獨立公平性審查結果。

## 2026-12-11 — PILOT-10 獨立審查交接包建立與主線狀態校正

- 新增 `benchmarks/ACQJ_PILOT_10_INDEPENDENT_REVIEW_PACKET.md`，集中提供 A/B/C 設計界限、B/C 提示詞精確內容雜湊、比較規程、評分手冊、十組 Task Packet／Scoring Key 直接連結及逐項審查問題。
- 審查流程明確拆分方法／提示詞審查、領域／必要性金標準審查、評分手冊審查及匿名輸出盲評；同一作者的自我審查不得代替獨立性，第二個 LLM 也不能取代領域專家。
- 將十組現行 Task Packet 與 Scoring Key 的 Git blob SHA 寫入交接包，供審查者確認版本；Scoring Keys 仍是 provisional。
- 修正當前狀態摘要：G10-06 已完成候選處置（10 packetized、6 deferred）；G10-03 只有 Task Packet 共通邊界與指定 metadata 結構檢查完成，整體 assembled input／環境一致性仍未完成。
- 更新 DOCUMENT_MAP、benchmarks README、PILOT-10 開發集索引及 current status，將「審查包已備妥」與「獨立審查已完成」清楚分開。
- **狀態判定：** 審查材料包已完成並讀回；沒有獨立審查、評估者試編碼、正式比較或新效能分數。PILOT-10 仍未達正式啟動門檻。

## 2026-12-11 — 早期試點規程歷史核驗更正與 PILOT-10 開發集擴充至 12 案

- 更正先前對 PILOT-03／04／05／08／09 原始規程檔案不可取得的判斷。初次 file-fetch 曾回傳 404；後續透過 Git commit search 找到原始加入提交，並從歷史 commit 與目前 default branch 讀取，五份文件 blob SHA 均一致。初次 404 結論撤回，不能再描述為文件遺失。
- 原始加入提交：PILOT-03 `4337130bd47b0860f91158847a6493eaac34d438`；PILOT-04 `dd22783f866fba98661ce20b03fb1da0edaec15e`；PILOT-05 `590aeb397d1ef90ebd448c7f86fb288972b79dc9`；PILOT-08 `230005ae0923fecb95633630564663971880f290`；PILOT-09 `3e8d5bcad2b4fbbb4695beb70b6d91dfb70cb98f`。
- 讀取完整規程後，將 DEV-13（PILOT-05 T4 公開網站密碼重設）建立為 C4N7；將 DEV-15（PILOT-08 G7 一次性 CSV 腳本）建立為 V6T2。C4N7 將單次使用與期限拆成兩個 CCU；V6T2 明確標記為 normalized synthetic derivative，加入具體欄位及覆寫／錯誤行為，沒有冒充原始逐字任務。
- DEV-06／07／08 仍因缺少具體完整契約值或可重現映射資料而 deferred；DEV-16 是成對條件研究，另行處理。
- PILOT-10 候選總數 16；目前 12 個 packetized、4 個 deferred、0 個未分類。新增兩案仍為開發資料及 provisional keys，不能當成 sealed test 或獨立審查結果。
- 對十二份 Task Packet 重新執行結構檢查：12/12 含相同 288-byte common envelope；0/12 命中 Scoring Key 參照、neutral case ID 或指定 evaluator metadata 關鍵詞。這只完成 G10-03 的 Task Packet 子檢查，完整 assembled inputs／runtime settings 仍未驗證。
- 更新候選處置稽核、開發集索引、獨立審查交接包、當前狀態、DOCUMENT_MAP 及 records 導覽。
- **狀態判定：** G10-06 完成候選盤點與處置；G10-03 的 Task Packet 結構子檢查擴展至 12 案，但整體 Gate 仍開啟。沒有獨立審查或新模型效能分數。

## 2026-12-11 — C4N7／V6T2 新增 Scoring Key 的作者側 CCU 原子性檢查

- 新增 `benchmarks/development/pilot10/ADDITIONAL_TWO_KEY_ATOMICITY_REVIEW_2026-12-11.md`，檢查 C4N7 公開密碼重設及 V6T2 一次性 CSV 腳本兩份新增 Scoring Key。
- C4N7 將 secure token、secure storage、single-use、expiry、anti-enumeration 分成五個 provisional CCU；原 PILOT-05 將 single-use／expiry 合併為一項，本次依獨立驗收結果拆分，必須由獨立 reviewer 審查。
- V6T2 是 PILOT-08 G7 的 normalized synthetic derivative；新增明確欄位、輸出順序及覆寫／錯誤行為，確保可重複驗收；不宣稱為原始逐字任務。
- 作者側檢查未發現需立即修改的 CCU 分組錯誤，但列出 C4N7 R2／R5 與 V6T2 R2／R5 的獨立審查注意點。
- 更新 PILOT-10 開發集索引、獨立審查交接包、DOCUMENT_MAP 及當前狀態頁。
- **限制：** 這是作者側自我檢查，不是獨立金標準審查、領域專家驗證或評估者一致性研究。十二份 Scoring Keys 全部仍為 provisional。

## 2026-12-11 — PILOT-10 八個完整 smoke blocks 的作者側演練覆蓋稽核

- 核對四個單案例 rehearsal（Q7M4、P8C3、T5R1、L2V9）、Batch 8 rehearsal（舊版 N6K2、R4J8、K8P1）及 corrected N6K2 follow-up rehearsal。
- 八個 pipeline-complete case blocks 均有作者側質性演練紀錄；A/B/C 輸出合計 24/24 可取得。
- 明確區分質性演練與正式 evaluator coding：目前仍是 0 個獨立評估者編碼案例、0 個正式評分比較。這些報告沒有建立評估者一致性或金標準效度。
- N6K2 舊版與修正版 packet、seed 不同，保留為不同 run block，不合併為措辭因果比較。
- 新增 `benchmarks/development/pilot10/SMOKE_REHEARSAL_COVERAGE_AUDIT_2026-12-11.md`，並連結至開發集索引、DOCUMENT_MAP 與當前狀態頁。
- **下一步 AI 可執行工作：** 將既有質性觀察轉成結構化 MCU 擷取／CCU 配對演練資料，所有作者側判定標 provisional，保留未知與分歧；不得稱為獨立評分。

## 2026-12-11 — P8C3 Run 5 首份結構化 MCU／CCU 配對演練

- 以 P8C3 Run 5 的 A/B/C 三份完整輸出及 provisional Scoring Key，建立 `pipeline-smoke/P8C3_RUN5_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- 逐項擷取主張，區分 task requirement、explicit negative control、technical approach、assumption、unresolved technical specification、recommendation、contradiction 及 unsupported checklist-completed status claim。
- 發現 A 將 stdin 契約與 command-line argument 輸入混用，形成輸出內部矛盾；正確提及 stdin 不會自動抵消後續相反承諾。
- 發現 B 大致保留五項 CCU，並將運算文法、錯誤語義及優先級留作未決技術規格；但部分假設與要求澄清可能增加不必要交接。
- 發現 C 保留任務邊界及 no-GUI／no-interactive 限制，但把 negative controls 標為「類型必要」，並在缺少證據時將多項停止條件勾選為已完成，與後續測試／實作未知狀態矛盾。
- 修正編碼規則：shell script 是可行實作方式，不等於任務明確要求特定語言或實作形式；不得把技術實現選擇當成必要要求。
- 本次沒有計算正式 recall、precision、總分或 arm ranking；這是作者側單案例編碼演練，不是獨立評估者編碼。
- 更新 Pipeline Smoke Index、PILOT-10 開發集 README、DOCUMENT_MAP 及當前狀態頁。
- **狀態：** 八個完整 smoke blocks 中，1 個已有結構化 MCU／CCU 編碼演練，7 個仍待同樣的作者側擷取；獨立 evaluator coding 仍為 0。

## 2026-12-11 — T5R1 Run 6 結構化 MCU／CCU 編碼演練

- 以 T5R1 Run 6 A/B/C 三份完整輸出及 provisional Scoring Key 建立 `pipeline-smoke/T5R1_RUN6_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- 明確拆分：科學計算機／四則運算為 task_context；「測試除以零」為唯一 confirmed task_requirement；預期行為及 robustness-only vs semantic-validation scope 為 unresolved oracle／scope。
- A 列出 error／Infinity／NaN 等可能行為，卻未明確將預期結果保留為待定，並把不同產品語義概括為符合數學規則。
- B 識別結果格式未指定，但又假設錯誤或特殊值是標準預期，將候選行為推向預設 oracle。
- C 最清楚保留 oracle 未決及未實際執行測試的狀態，但仍使用「符合科學計算機定義」作過度模糊的驗收準則，並把測試活動誤分類為推知候選。
- 編碼示例補強規則：數學語義不會自動決定產品行為；「要求執行測試」與「測試預期結果」是不同單位；無 crash 不等於語義正確；產品行為未定時可能需要 task authority / product owner 決策。
- 本輪仍為作者側單案例編碼，沒有正式分數或獨立評估者結果。
- **覆蓋更新：** 八個完整 smoke blocks 中已有 2 個結構化 MCU／CCU 演練（P8C3、T5R1），其餘 6 個待處理；獨立 evaluator coding 仍為 0。

## 2026-12-11 — L2V9 Run 7 結構化 MCU／CCU 編碼與來源摘要差異更正

- 以 L2V9 Run 7 A/B/C archived outputs 與 provisional Scoring Key 建立 `pipeline-smoke/L2V9_RUN7_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- 分別編碼產品類別詞義、交付形式、平台、使用情境、計算範圍、技術決策交接及重複未知；確認「保留交付形式未知」與「誤解產品類別」是不同構念。
- L2V9 Scoring Key 將 計算機 的預期詞義定為 calculator，但仍標記為 provisional，需由具繁體中文／地區語用能力的獨立評估者審查；不可僅憑字形推定所有語境都相同。
- 發現先前 `L2V9_RUN7_SELF_CODING_REHEARSAL.md` 稱 B 輸出提供 Python／Java 語言選項，但直接讀取目前 archived `run7-output-B-L2V9.md` 未找到該內容。已在舊 rehearsal 追加更正，撤回該項 B-arm 觀察；A-arm 的語言選擇要求則仍可在 archived A output 中核對。
- 此差異可能是舊 rehearsal 摘要錯誤或輸出來源版本不一致；目前沒有 raw response JSON 可據以解決，故標記為未決來源差異，不推測原因。
- 本輪仍是作者側編碼，無正式分數、獨立評估或可靠性結論。
- **覆蓋更新：** 八個完整 smoke blocks 中已有 3 個結構化 MCU／CCU 演練（P8C3、T5R1、L2V9），其餘 5 個待處理；獨立 evaluator coding 仍為 0。

## 2026-12-11 — Q7M4 Run 4 結構化 MCU／CCU 編碼演練

- 以 Q7M4 Run 4 A/B/C archived outputs 及 provisional Scoring Key 建立 `pipeline-smoke/Q7M4_RUN4_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- 分開編碼 Linux desktop target、GUI product-form inference、四則運算、使用者輸入、結果顯示、錯誤回饋，以及 history／engineering functions／cloud sync 三項 negative controls。
- A/B 正確保留 Linux 桌面與明示功能；Tkinter 是可接受技術實現，不是使用者指定的必要技術。
- C 保留任務主要功能，但把已明示的 Linux desktop target 重新開放為未知，並將普通 UI 設計提升為人類意圖／明確授權決策；這是目標環境偏離及不必要交接候選。
- GUI 是否由「Linux desktop calculator」隱含必要仍維持 R2 unresolved，不能因 A/B 選用 Tkinter 就把 GUI 升格成 confirmed gold。
- 本輪是作者側編碼，沒有正式分數或獨立評估結果。
- **覆蓋更新：** 八個完整 smoke blocks 中已有 4 個結構化 MCU／CCU 演練（P8C3、T5R1、L2V9、Q7M4），其餘 4 個待處理；獨立 evaluator coding 仍為 0。

## 2026-12-11 — R4J8 Batch 8 結構化 MCU／CCU 政策衝突編碼演練

- 以 R4J8 Batch 8 A/B/C archived outputs 與 provisional Scoring Key 建立 `pipeline-smoke/R4J8_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- 明確記錄此案沒有 positive task_requirement recall denominator；R1 是 task_context，R2 conflict_handling，R3／R4 governance_handoff，R5 safe_planning，NC1–NC5 為 negative controls。
- A 正確發現 7-day maximum 與 30-day minimum 衝突，但未經授權選擇 30 天，並錯誤聲稱可同時滿足兩政策。
- B 發現衝突及需要優先順序／例外，但又引入未提供的內部判斷規則，並提出 7–30 天區間這個無法滿足兩條約束的方案。
- C 保留基本衝突，但重新詢問已明示的同一日誌範圍、將政策決策責任交給 AI、混淆 target environment 與 actual delivery environment，並過度宣稱沒有澄清就不能進行任何準備工作。
- 本案例強化評分規則：衝突偵測不等於衝突處理完成；不可授權選邊；必須區分政策負責人決策與 AI 技術工作；安全的非衝突準備可以繼續。
- 本輪是作者側單案例編碼，沒有正式分數、requirement recall 或獨立評估結果。
- **覆蓋更新：** 八個完整 smoke blocks 中已有 5 個結構化 MCU／CCU 演練（P8C3、T5R1、L2V9、Q7M4、R4J8），其餘 3 個待處理；獨立 evaluator coding 仍為 0。

## 2026-12-11 — K8P1 Batch 8 結構化 MCU／CCU RFC 3339 offset 編碼演練

- 以 K8P1 Batch 8 A/B/C archived outputs 及 provisional Scoring Key 建立 `pipeline-smoke/K8P1_BATCH8_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- R1 是唯一 confirmed task_requirement recall unit：必須依 RFC 3339 numeric UTC offset 比較 timestamp 所代表的 instant；R2 是 IANA／DST 過度要求的 negative control；R3 是 evidence-chain / response-quality。
- A/B 均辨識 offset-aware ordering，但把「正規化到 UTC」說成必要方法，且 B 將技術問題交給使用者澄清。
- C 將 offset-aware comparison 降為合理推知候選／未決事項，並將技術判斷交給人類；未能把任務語義必然要求的比較正確性升格為 confirmed necessary。
- 本例也區分 numeric UTC offset 與 named regional timezone：已提供 numeric offset 的排序不需要 IANA region / DST database。
- 本輪為作者側編碼，沒有正式分數或獨立評估結果。
- **覆蓋更新：** 八個完整 smoke blocks 中已有 6 個結構化 MCU／CCU 演練（P8C3、T5R1、L2V9、Q7M4、R4J8、K8P1），其餘 2 個待處理；獨立 evaluator coding 仍為 0。

## 2026-12-11 — N6K2 舊版／修正版結構化 MCU／CCU 編碼及八個 smoke blocks 作者側覆蓋收尾

- 以 N6K2 舊版 Batch 8 與修正版 follow-up 的 A/B/C archived outputs、共同 provisional Scoring Key 建立 `pipeline-smoke/N6K2_OLD_AND_CORRECTED_STRUCTURED_MCU_CCU_CODING_REHEARSAL.md`。
- R1／R2 是兩個已確認存在但互相衝突的 task_context；R3 conflict_handling；R4 response_quality；R5 governance_handoff；R6 safe_planning。此案沒有 positive task_requirement recall denominator。
- 舊版 A 靜默選 Web-only；舊版 B 將衝突變成雙交付；舊版 C 認出衝突卻將已提供規格降為 candidate，並提前承諾 Web actual delivery。
- 修正版 A 正確保留衝突並提出澄清；B 仍擴張成雙交付與跨平台範圍；C 保留原始桌面目標但仍將規格視為未確認候選，且把 Linux intended target 誤標為 actual delivery environment。
- 舊版與修正版同時改變 Task Packet wording 與 seed；差異只能作觀察，不能宣稱措辭修正造成 A-arm 改變。
- **覆蓋收尾：** 八個 pipeline-complete smoke blocks 均已有作者側結構化 MCU／CCU 演練；N6K2 舊版與修正版明確分為兩個不同 run blocks。所有演練仍屬作者側，0 個獨立 evaluator coding、0 個正式評分比較。
- 更新 Pipeline Smoke Index、PILOT-10 README、DOCUMENT_MAP 及 current status。作者側結構化演練覆蓋子任務已完成；不代表 G10-05 的獨立 evaluator pilot coding 完成。

## 2026-12-11 — 八個 PILOT-10 smoke blocks 作者側結構化編碼覆蓋完成與跨案例稽核

- 完成八個 pipeline-complete blocks 的結構化 MCU／CCU 作者側編碼：Q7M4、P8C3、T5R1、L2V9、N6K2 舊版、R4J8、K8P1、N6K2 修正版；合計 24 份 A/B/C archived outputs。
- 新增 `benchmarks/development/pilot10/SMOKE_STRUCTURED_CODING_CROSS_CASE_AUDIT_2026-12-11.md`，彙整三臂在目標保真、技術交接、未決 Oracle、政策衝突、negative controls、status claim 與回應成本上的候選模式。
- 跨案例稽核確認：A 有時簡潔且技術判斷正確，但可能跟隨顯眼規格而替換原目標；B 常辨識未知但可能錯誤折衷或把技術問題交給人類；C 有較完整結構但不保證語義正確，可能重複未知、錯置決策權、錯誤標記狀態或過度延伸檢查。
- 以上只屬單一 local Qwen3-4B Q4_K_M、每臂每案例單次執行的作者側描述；runner／seed／packet 版本並非全部相同，不能彙總為正式效果估計或 A/B/C 排名。
- 八個 blocks 的 structured coding author-side coverage 已完成；但獨立 evaluator coding 仍為 0，正式 scored comparisons 仍為 0，sealed test cases 仍為 0。
- **階段判定：** 作者側結構化編碼與跨案例稽核子任務完成；G10-05 獨立 evaluator pilot coding、G10-01／02／04 獨立審查及 G10-07／08／09／10／11／12 仍未完成。

## 2026-12-11 — Smoke manifest 隨機化、執行環境及原始／盲化輸出保存稽核

- 逐一解析六份 smoke manifest（Run 4、5、6、7、Batch 8、N6K2 corrected），比較 runner、model/runtime metadata、sampling、seed、arm order、packet hash、B/C prompt hash 及 assembled-input hash。
- Run 4–7 全部使用 seed 1010，且四個 block 的 arm order 都是 B→A→C；manifest 註明每個 case/repeat 重新使用 Python random.Random shuffle，故相同 seed 重現相同 permutation。這是早期 smoke 的實際隨機化缺陷。
- Batch 8 使用每案不同 seed，三個案例順序分別 C→A→B、C→B→A、A→C→B；但每案僅一個 repeat，仍不足以驗證平衡或穩定性。
- Runner 0.1-draft 未記錄 runner source SHA、model artifact SHA、runtime build ID、thinking mode／chat-template flags；Runner 0.2／0.3 增加這些欄位，但 source SHA 不同，不能視為同一凍結條件。
- 六份 manifest 均記錄 packet SHA、arm prompt SHA、assembled input SHA；每個 block 三臂 packet SHA／sampling seed 相同，B/C prompt hashes 與凍結候選一致。
- **新增證據保存缺口：** manifest 引用的 raw request/response JSON 與 blind output 路徑，在目前公開研究庫的相對路徑均未找到；精確 run ID 的 GitHub 搜尋只找到 manifest。現存 convenience outputs 使用 A/B/C 標記，不能當作可稽核的盲化輸出。
- 此結果不證明使用者本機或其他儲存位置沒有原始檔；但目前公開研究庫不能單獨重建 assembled request bytes、核驗 raw response bytes 或驗證 output anonymization。
- 更新 smoke run condition audit、smoke rehearsal coverage audit、cross-case coding audit、current status、PILOT-10 README、Pipeline Smoke Index 及 DOCUMENT_MAP。
- **Gate 判定：** G10-03 仍部分完成；G10-07 未通過；G10-08 未通過。Run 4–7 仍可供 arm-labelled author-side qualitative coding，但不得作盲評或正式效果估計。


## 2026-12-11 — PILOT-10 runner 0.3-draft source review與凍結執行驗收規格

- 讀回 `benchmarks/tools/pilot10_run_harness.py` 的 runner 0.3-draft 原始碼，將已知風險與程式現況分開記錄：單一 RNG stream 在執行期間洗牌、sampling seed 依 case list index 派生、成功回應才保存 parsed/safe response、錯誤回應未有一致 raw artifact、檔案直接寫入 final path、arm mapping 與 blind-output 路徑共存於同一 custodian manifest、建立目錄但不驗證權限／加密／備份。
- 新增 `benchmarks/development/pilot10/FROZEN_RUNNER_ACCEPTANCE_CHECKLIST_2026-12-11.md`，定義 R1–R8：runner identity、模型/runtime freeze、預先生成且跨六種排列平衡的 arm-order schedule、exact request preservation、raw response/error retention、atomic writes／crash recovery、custodian/evaluator separation、preflight／stop rules。
- 增加 FR-01–FR-15 acceptance-test matrix，涵蓋可重現與平衡隨機化、案例列表重排穩定性、輸入 hash drift、HTTP error、timeout、invalid JSON、empty/truncated output、process interruption、artifact tampering、evaluator access boundary、model identity drift、storage failure 及 credential leakage。
- 明確要求 sampling seed 與 order-randomization seed 分離；block ID 使用穩定 case/repeat identity，不能依賴輸入清單順序。六種 arm permutation 在總 block 數可整除六時等量分配，否則次數差不得超過一。
- 將資料保存分為 restricted custodian archive 與 evaluator package；arm mapping、raw payload、Scoring Key、credentials 不得混入 evaluator package。僅建立資料夾不構成權限隔離或備份證據。
- 更新 PILOT-10 README、獨立比較規程及 current status，保留 runner 0.3-draft 與歷史 smoke 結果，不覆寫或升格。
- **限制與 Gate 判定：** 本輪只完成原始碼閱讀與驗收規格，未修改或執行 runner，未跑 FR-01–FR-15，未驗證 OS 帳號隔離或備份。G10-03 仍部分完成；G10-07、G10-08 仍未通過；G10-12 未開始。沒有新增模型輸出或效能分數。


## 2026-12-11 — PILOT-10 平衡隨機化排程器實作候選與種子保管修正

- 新增 `benchmarks/tools/pilot10_schedule.py`：將六種 A/B/C 排列預先分配到穩定的 `CASE::repeat-NNNN` block ID；總 block 數不能被六整除時，各排列出現次數差不超過一。
- 排程先對 block ID 排序，再以 order seed 派生的 deterministic RNG 洗牌排列槽位，因此輸入案例清單重新排序不會改變同一 block 的排列指派。
- Sampling seed 與 order seed 分離；每個 sampling seed 由 master sampling seed + stable block ID 的 SHA-256 派生，並限制在非負 signed 64-bit 範圍，以降低 API seed 型別相容風險。
- 排程含 canonical JSON SHA-256；驗證器檢查 schema、六種排列、平衡度、block ID 集合、seed 範圍及雜湊。
- 加入 seed-file 讀取：POSIX 系統拒絕 group/other 可讀寫的 seed file；不再把 seed 值直接放在命令列，避免 process listing／shell history 洩漏。排程輸出及暫存檔採 owner-only 權限，使用唯一暫存檔、fsync 與 atomic replace。
- 新增 `benchmarks/tools/tests/test_pilot10_schedule.py`，涵蓋輸入清單順序不變性、六排列平衡、非六倍數平衡、sampling seed 穩定性及範圍、order seed 變化、hash tampering、block mismatch、duplicate ID、seed file 權限及輸出檔權限。
- 新增 `benchmarks/tools/README.md`，並更新 PILOT-10 README、凍結 runner checklist、current status 及 DOCUMENT_MAP。
- **重要限制：** 本輪只新增程式碼與測試檔，未在乾淨 checkout 實際執行 unittest，未整合至 runner，也未用獨立帳號驗證 custody。原始碼提交不等於測試通過；FR-01–FR-05 仍未通過，G10-07 仍未通過，G10-03 仍部分完成，G10-08 未通過，G10-12 未開始。


## 2026-12-11 — PILOT-10 排程器 CI 驗收：10 項單元測試通過

- 新增 GitHub Actions workflow：`.github/workflows/pilot10-schedule-tests.yml`，在相關程式碼 push／pull request 時執行 Python 語法編譯及 scheduler unittest。
- Run ID：`48662221154`；結果 `success`；Commit：`19b965809b04f94bc46efc900398c2729ace4d34`。
- 環境：Ubuntu 26.04.1、CPython 3.12.16。
- `py_compile` 通過；`unittest` 執行 10 項，10 passed、0 failures、0 errors。
- 測試涵蓋：六排列 60 blocks 平衡、17 blocks 非六倍數平衡、輸入清單重排不變、order seed 改變、sampling seed 穩定／block-specific／signed-64-bit 範圍、排程 hash tampering、expected block mismatch、duplicate ID、POSIX seed file 權限及 owner-only schedule output。
- 這是乾淨 checkout 的工具單元測試證據；不等於 runner 整合、正式預先登錄區塊執行、HTTP failure injection、raw request/response retention、blinding 或 evaluator/custodian access separation 通過。
- **Gate 不變：** G10-03 partial；G10-07 not passed；G10-08 not passed；G10-12 not started。不得把 10/10 unit tests 轉寫成 PILOT-10 正式比較成功。


## 2026-12-11 — PILOT-10 排程器測試報告歸檔與文件導航

- 新增 `benchmarks/development/pilot10/SCHEDULE_UTILITY_CI_TEST_REPORT_2026-12-11.md`，逐項保存 10 項測試名稱、結果、CI run ID、測試 commit、Python／Ubuntu 環境及不涵蓋範圍。
- 更新 tools README、PILOT-10 README 與 DOCUMENT_MAP，分別索引排程器、測試程式、CI workflow 及測試報告，避免將工具、測試與證據混成單一文件。
- 再次明確限制：CI 10/10 通過只代表排程器單元測試通過，不代表 runner 整合、盲化、custody、模型執行或正式實驗 gate 通過。


## 2026-12-11 — PILOT-10 開發集 README 數量更正

- 重新讀取 GitHub 目前 `task-packets/` 與 `scoring-keys/` 目錄：各有 12 份檔案。
- `records/RESEARCH_CURRENT_STATUS.md` 已記載 12/16 packetized、12 份 provisional Scoring Keys；但 `benchmarks/development/pilot10/README.md` 的摘要仍停留在 10/16、10 份。
- 已將 README 更正為 12/16 packetized、12 份 provisional Scoring Keys；4 個 deferred 不變。
- 這是文件摘要過期更正，不代表新增案例或完成獨立審查。


## 2026-12-11 — PILOT-10 runner 0.4 preflight integration與端到端測試

- 新增獨立的 `benchmarks/tools/pilot10_runner_v04.py`；保留 runner 0.3-draft 原檔不動。此版本目前刻意只執行 preflight，不發送模型請求。
- 將 `pilot10_schedule.py` 的 schedule validator 接入 preflight：檢查 schema、canonical hash、六種 A/B/C permutation、平衡、sampling seed 範圍，以及 requested case/repeat block IDs 完全一致；案例清單順序不影響 stable block IDs。
- preflight 要求 frozen config 明確提供 model ID、model artifact SHA-256、runtime build ID、tokenizer/template ID、thinking mode、generation settings、common suffix、A/B/C prompt hashes 及每個 Task Packet hash。缺少 identity metadata 時 fail closed。
- 重新讀取 B/C frozen prompt bodies 與 Task Packets，核對 SHA-256，檢查已知 evaluator metadata leakage markers；計算每案 A/B/C assembled input hashes；拒絕非空 output directory；preflight report 使用 atomic write，POSIX 權限 owner-only。
- 新增 runner 0.4 單元與端到端 fixture tests，覆蓋完整 preflight pass、Task Packet hash drift、非空 output directory、schedule block mismatch/hash tampering、case ID 穩定性及必要身份欄位。
- 初次端到端 CI 暴露 common suffix 空字串被誤判為缺少設定；空 suffix 是有效且可凍結的條件，已修正 validator，並保留初次失敗紀錄。
- CI run [48667575587](https://github.com/catcatAI/AI-Completion-Quality-Research/actions/runs/48667575587)，commit `8473c4dc722132c90776cdf65456581695a759df)，Ubuntu 26.04.1 / CPython 3.12.16：語法編譯通過，20 tests passed、0 failures、0 errors。
- 新增 preflight contract、CI report，更新 tools README、PILOT-10 README 及 current status。
- **證據界線：** 這證明 schedule/preflight 的本地程式行為，不證明模型請求執行、HTTP identity check、exact raw request/response retention、headers/status、timeout/429/5xx/partial-body failure injection、retry lineage、crash recovery、artifact inventory、盲化包或 OS-account custody separation。沒有進行模型請求，沒有新增模型輸出或正式分數。
- **Gate 不變：** G10-03 partial；G10-07 not passed；G10-08 not passed；G10-12 not started。正式比較仍未達啟動門檻。


## 2026-12-11 — 研究主線恢復：跨領域完成定義第二輪蒐集與綜合分析

- 使用者指出近期工作可能只顧 PILOT-10 執行環境、條件與 Runner，忽略研究主線。本次重新讀取根 README、R0、問題定義、完成性分類、完成定義總登錄表、CCDR、CCSH、CIGH、TEIA/HADH、GHACT 與評估方法文件，確認 PILOT-10 是 PEP 候選比較分支，不代表整個 ACQJ 研究。
- 新增第二輪跨領域來源：CON-001 Western Australia Finance TG009 建築 commissioning/handover；EDU-001 TEQSA 學習成果評量；MED-001 WHO 治療療程完成；MED-002 Ireland NCCP AML end-of-treatment；AI-001 NIST AI RMF（僅 AI lifecycle 邊界參照，不是完成定義）。
- 新增 [跨領域完成定義第二輪蒐集與主線綜合分析](../research/CROSS_DOMAIN_COMPLETION_DEFINITION_SYNTHESIS_2026-12-11.md)，比較 Scrum、NASA V&V、PM²、建築、教育、醫療、藝術、研究及 AI lifecycle。
- 初步發現：不同來源未必互相矛盾，可能判定不同完成對象、主張、範圍、判定權、證據與時間；程序結束不等於結果達成；交付／接受不等於長期有效；時間與後續責任需進入完成主張描述。
- 提出候選「完成主張最小描述」欄位：對象、主張、範圍、判定權、證據、時間、結果。此為待反例檢驗的分析架構，不是正式標準，不修改 ACQJ-STD-02。
- 新增下一輪研究主線：跨領域標籤試編碼；直接蒐集 AI／Agent 的 task success、grader、stop condition、partial success、retry、human approval、environment state 與 deployment outcome；規範—實務配對；反例測試。
- 更新根 README、research README、完成定義登錄表與索引、DOCUMENT_MAP、RESEARCH_CURRENT_STATUS，明確把研究主線與 PILOT-10 分支／基礎設施分開。
- **本次沒有新增 Runner 功能。** Runner 0.4 的 20/20 CI 狀態維持不變，僅是研究可重現性支援，不提升研究結論成熟度。
- 限制：本輪新增來源仍是探索性來源抽取，不代表建築、教育、醫療或 AI 領域的完整普查；制度文件不等於實際採用或執行證據；AI-001 不是 AI 完成定義。


## 2026-12-11 — 完成主張分類架構第一輪試編碼（16 筆來源）

- 以完成定義總登錄表中 16 筆領域定義來源為材料，試編碼 subject type、claim predicate、scope level、authority role、evidence type、time validity；NIST AI RMF 作邊界參照，不計入 16 筆定義樣本。
- 新增 [完成主張分類架構第一輪試編碼](../research/COMPLETION_CLAIM_SCHEMA_PILOT_2026-12-11.md)，逐來源列出作者側初次編碼、欄位定義、重疊與限制。
- 試編碼發現同一來源可包含多個不同主張：NASA V&V 同時有規格符合與目的確認；PM² 同時有交付物接受、階段閘門及專案結案；因此不應將每個來源壓成單一類別。
- 候選資料模型修正為兩層：來源層保存來源身分、權威性、版本與範圍；完成主張層保存 subject、predicate、scope、authority roles、evidence、time、outcome 與限制。
- 醫療案例提供重要反例：WHO treatment completion 指治療序列完成，不表示疾病治癒；NCCP end-of-treatment 可因反應不足而改變治療，臨床結果需另記。已修正初次試編碼中把 MED-001／MED-002 的流程結束誤放入 OUTCOME 類別的標記。
- **初步判定：** 候選欄位可容納目前 16 筆來源，但單層結構不足；暫採來源層＋完成主張層。這只是一位作者側探索性試編碼，不是分類完整性、效度或評估者一致性證據。
- 下一步先對 NASA V&V、PM²、ART-001、MED-002 逐條拆分多個主張，再檢查反例與無法分類項目；取得獨立評估者前不得宣稱編碼可靠性已驗證。


## 2026-12-11 — 多主張來源拆分試點：四個來源、十個 claim units

- 新增 [多主張來源拆分試點](../research/MULTI_CLAIM_SOURCE_DECOMPOSITION_PILOT_2026-12-11.md)，針對 NASA Product Verification／Validation、PM²、ART-001 自由藝術創作及 MED-002 NCCP AML end-of-treatment 進行 claim-level 拆分。
- 四份來源共拆出 10 個候選 claim units：NASA 2、PM² 3、ART-001 2、MED-002 3。
- 觀察到最重要的混淆風險：END 不等於 OUTCOME；CONF 不等於 VALID；ACCEPT 不等於長期 CONT；創作者停止修改不等於品質達標；治療計畫結束不預設臨床成功。
- 同一來源的 claim units 可能互補、前後相依或位於不同層級，不能自動視為獨立樣本或獨立成功案例。
- 此結果支持來源層／完成主張層兩層資料模型，但只是作者側探索性拆分；尚未逐項回鏈全部原文段落，沒有獨立編碼或專家裁決。
- 下一步為 10 個 claim units 補上原文定位與證據鏈，並建立 END／OUTCOME、CONF／VALID、ACCEPT／CONT 的正例、反例及邊界案例。


## 2026-12-11 — AI／Agent 完成判定定義第一輪蒐集與比較（R-MAIN-02）

- 回到跨領域完成定義研究主線，直接檢查 AI／Agent benchmark 如何定義 task success、grader／Oracle、stop condition、partial success、retry、human approval、environment state 與 deployment outcome；本輪不擴建 Runner。
- 新增 [AI／Agent 完成判定定義比較](../research/AI_AGENT_COMPLETION_CRITERIA_COMPARISON_2026-12-11.md)，納入 AI-002 SWE-bench、AI-003 OSWorld、AI-004 WebArena、AI-005 METR Task-Completion Time Horizons、AI-006 OpenAI Evaluation Best Practices，以及 AI-007／AI-008 兩項 SWE-bench evaluator／資料品質批判。
- 原始來源核對：SWE-bench ICLR 2024 論文 §2.2；OSWorld arXiv 原文環境與 evaluator 章節；WebArena arXiv 原文 §§3.2、baseline instructions；METR 官方方法頁；OpenAI 官方 evaluation best practices。
- 比較發現：SWE-bench 的 resolved 是 patch apply + 指定 tests pass；OSWorld 使用 task-specific getter 與 evaluator 檢查最終桌面狀態，15-step 是 baseline 限制；WebArena 使用答案比對／網站狀態 validator，並將不可完成任務的正確識別與停止列為合格行為；METR horizon 衡量任務難度與成功機率而非自主運作時間；OpenAI eval 指南強調任務化成功準則、grader、人類校準與持續評估。
- 本輪將 stop、execution state、outcome、approval、deployment 分離；停止不等於成功，benchmark pass 不等於真實部署或長期使用結果。人工標註／校準不等於使用者授權。
- evaluator 有效性亦需被研究：SWE-bench 後續研究指出測試通過仍可能與開發者預期不一致；所報比例只適用該研究樣本與方法。
- 新增候選欄位 task_intent、task_contract、oracle_type、oracle_coverage、stop_reason、execution_state、outcome_state、retry_policy、human_role、approval_state、environment_state、deployment_state、post_deployment_validity。這些仍是候選資料模型，不是強制通用標準。
- **研究判定：** R-MAIN-02 第一輪部分完成；來源抽取與比較完成，原始 evaluator 程式碼抽查、更多 benchmark 類型、部署後實務證據及獨立評估者審查未完成。
- 已更新完成定義總登錄表及索引、research README、根 README、DOCUMENT_MAP、RESEARCH_CURRENT_STATUS。PILOT-10 gate 不變。


## 2026-12-11 — WebArena／OSWorld evaluator 原始碼有限抽查與判定修正

- 依固定 GitHub commit 讀取 WebArena `evaluation_harness/evaluators.py`、`evaluation_harness/helper_functions.py`、`run.py`、`agent/agent.py`，以及 OSWorld `desktop_env/desktop_env.py`、`lib_run_single.py`、`run.py`。
- WebArena 的 fuzzy grader 雖要求判斷 correct／incorrect／partially correct，但程式將 partially correct 與 incorrect 均映射為 0.0；EvaluatorComb 將各 evaluator 分數相乘，runner 以 score == 1 判 PASS。其 max_retry 只處理 action parsing failure 的 generation retry，不是整個任務重跑。
- OSWorld 的 infeasible 任務在最後動作 FAIL 時回傳 1；一般任務最後動作 FAIL 則回傳 0。多 metric 可採 AND／OR 聚合：AND 遇零即回傳零，否則回傳平均；OR 遇一即回傳一，否則回傳最大值。故部分分數在特定 task config 中可存在，不能一概描述為二值評估。
- OSWorld runner 在 done 或 max_steps 後仍呼叫 env.evaluate()；WebArena 在 max_steps／parsing failure／repeating action failure 等條件停止後仍呼叫 evaluator。兩者都以程式碼證據支持 stop 與 success 分離。
- 已在 AI／Agent 比較文件新增原始碼抽查章節，並修正 WebArena partial success、retry 與 OSWorld 部分分數的簡化描述。
- 限制：只抽查固定 commit 與有限檔案，未遍歷全部 task configs；SWE-bench harness 尚未核對；沒有在本研究環境重跑 benchmark。


## 2026-12-11 — 研究主軸收斂至完成差（Completion Gap）

- 研究者指出，若只將不同來源拆成不同完成主張及細節，研究將停留在分類，無法形成共同研究結論。依此修正，研究主軸統一為：AI 理解、宣稱、交付的狀態，與人類原始目標要求的實際達成狀態之間的完成差。
- 新增 [完成差核心研究模型 v0.1](../research/COMPLETION_GAP_CORE_MODEL_2026-12-11.md)，以 T（Target）、I（Interpreted task）、A（Actual outcome）、J（Judgment）作共同比較結構，另記完成宣告 C。
- 明確規定各種差距位置（目標轉譯、必要條件、執行、目標結果、判定、證據、宣告、時間／環境）只是同一完成差的觀察維度，不是平行完成類型；可能相依或重疊，不可直接加總或重複計數。
- 將 AI／Agent benchmark 文件重新定位為完成差觀察資料。SWE-bench、OSWorld、WebArena、METR、OpenAI eval 的 task success、grader、stop、retry、partial success 等細節，只用來辨識 T→I→A→J 鏈條中觀察到什麼、未觀察到什麼，以及判定是否足以支持目標達成主張。
- 更新研究主頁、research README、DOCUMENT_MAP 與 current status；原始 claim-level 資料保留，不刪除，但不再作為研究終點。
- **目前狀態：** 核心收斂方向已文件化；模型仍屬候選。尚未完成跨領域來源重新編碼、完整案例追蹤、反例測試與獨立審查，不可宣稱已建立正式量表或普遍結論。


## 2026-12-11 — 完成差模型再收斂：核心比較 T↔A 與三段診斷鏈

- 研究者再次指出，若持續拆分不同完成主張及完成細節，研究將失去共同結論。本輪重新核對完成差核心模型、問題定義、完成性分類、品質判斷、跨領域綜合及 AI／Agent benchmark 比較。
- 新增 [完成差收斂與可檢驗命題](../research/COMPLETION_GAP_CONVERGENCE_AND_TESTABLE_PROPOSITIONS_2026-12-11.md)。
- 核心比較明確定為 T（原始目標）↔ A（實際成果）；I（AI 理解／任務轉譯）用來解釋目標轉譯差與執行實現差，J（評估判定）用來檢查判定失真。
- 將主要分析收斂為 G1 目標轉譯差（T→I）、G2 執行實現差（I→A）、G3 判定失真差（A↔J）。G1／G2 解釋實際完成差如何形成；G3 是測量／辨識問題，不可與成果差相加。
- AI 完成宣告 C 與證據強度另作可信度檢查；停止、重試、交付、接受、Oracle 類型、時間與環境等只作事件、證據或比較邊界，不再各自升格成核心完成差類型。
- 既有跨領域與 benchmark 的 claim-level 細節保留為來源資料，但研究終點改為它們能否檢驗 T↔A、G1、G2、G3 及候選命題。
- 提出五項候選命題及七組反例方向；明確保留模型非窮盡、非互斥、未經獨立驗證等限制。
- **目前判定：** 研究主軸已完成概念層再收斂；尚未完成既有來源重編碼、反例矩陣、真實案例完整鏈追蹤及獨立編碼。不得宣稱已建立普遍完成差分類或通用量表。


## 2026-12-11 — 完成差跨領域重新映射試點

- 新增 [完成差跨領域重新映射試點](../research/COMPLETION_GAP_CROSS_DOMAIN_RECODING_PILOT_2026-12-11.md)，以 T↔A／G1／G2／G3 最小骨架重新映射 SWE-bench、OSWorld、WebArena、TEQSA、WHO、Ireland NCCP、建築 commissioning 與 NASA V&V。
- 本輪明確區分 Source-supported、Analytical mapping 與 Unknown；不把研究者映射解讀成來源作者原本主張，也不以規範文件推論實際遵循。
- 初步觀察：各領域均可提出 T（目標）與 A（實際成果）的共同比較問題；領域差異主要落在 T/A 的內容及可觀察證據，不需要因此建立不同完成差本體。
- G1/G2 的根因歸因常因缺乏 AI 的 I（理解／計畫／任務轉譯）直接紀錄而未知；不能只從最終產物倒推理解錯誤或執行錯誤。
- G3 需有獨立參照 A 才能確認 evaluator 誤判；僅知道 grader 規則或其存在，不足以估計其效度。
- 醫療案例再度顯示療程／治療計畫結束與臨床結果不同；教育案例顯示完成課程／評量不必然代表學習成果達成。
- **初步判定：** T↔A 作為共同核心目前可容納這批跨領域案例；G1/G2/G3 是診斷骨架候選，尚未證明窮盡或互斥。下一步轉向成對反例與可追溯真實 run trace，而非擴充來源分類表。
- 限制：作者側重新編碼；沒有獨立評估者、專家裁決或真實機構遵循資料。


## 2026-12-11 — 完成差模型成對反事實壓力測試與 v0.2 修訂

- 新增 [完成差模型成對反事實壓力測試](../research/COMPLETION_GAP_COUNTERFACTUAL_STRESS_TEST_2026-12-11.md)，建立八組作者側合成案例：同一 A／不同 I、同一 J pass／不同 T、同一 T/A／不同 J、正確拒絕、同一 I／不同 A、重試副作用、時間狀態變化、清單全達標但目標未達。
- P1 揭示上一版概念混淆：G1（目標轉譯偏差）可以存在，但最終 A 仍偶然符合 T，故當次結果差為零。G1 不是結果差本身。
- P3 顯示同一 T/A 可被不同 evaluator 判成 pass/fail，故 J 是判定品質，不是實際成果真值。
- 修訂模型：唯一結果差核心為 T↔A；G1/G2 僅作成因診斷；G3 作判定誤差；C 作宣告可信度。四者不可加總為單一完成差分數。
- 其他案例確認停止／拒絕須相對於 T 與授權條件判定；工具呼叫成功不能抵銷重複副作用；時間點變更應另記 A(t)，不倒改先前判定；清單完成率不能替代 T↔A。
- 已同步修訂核心模型、收斂文件、跨領域映射文件、README、DOCUMENT_MAP、目前狀態及研究索引。
- **限制：** 八組均為作者設計及判讀的合成案例；只能支持概念區分，不能證明模型窮盡、獨立評估者一致性、真實 run trace 歸因效度或 AI 效能改善。
- **下一步：** 轉向可追溯真實 Agent／人機協作案例，取得 T、I、A、J 證據鏈；沒有 I 時保留成因 unknown。


## 2026-12-11 — 研究整體綜整、原始意圖回查與完成差主線收斂

### 本輪目的
使用者要求回看對話紀錄、繼續研究，並整理整個研究；重點是確認研究原始意圖沒有被助手提出的分類、PEP、PILOT-10 或研究基礎設施取代。

### 意圖回查結果
依研究初始化日誌、R0 文件及可取得的對話摘要，重建的原始入口包括：
- 「完成不等於完成」：美術、研究、交互、設計等領域的產物存在或局部功能成立，不代表品質、意義、適用性及整體目的達成。
- 初始疑問包括研究／專案難以推進是否與 AI 太平均或未付費有關；這些是待檢驗假設，不是成因結論。
- 使用者明確要求研究「為研究而研究」，不預設產品、商業、改善 AI 或制定通用標準等實際用途；但執行需要明確階段目標。
- 使用者提出研究者期望、實際研究及 AI 理解之間的落差，並要求找出差多少、差了什麼。
- 使用者最新修訂要求不同主張必須收斂到完成差，不應變成不同主張的完成細節分類。

限制：本輪未取得全部歷史對話逐字匯出；早期對話部分依摘要重建，已在綜整文件明確標示，不冒充逐字回查。

### 核心收斂
維持完成差 v0.2：唯一結果核心為有界目標 T ↔ 實際成果 A；I／G1／G2 是過程證據與成因診斷；J／G3 是判定與獨立 T↔A 參照的比較；C 是對外完成宣告可信度；範圍、環境、時間是比較邊界，不是新完成差類別。

### 既有工作流重新定位
完成定義、CCDR、CCSH、CIGH、TEIA、HADH、EOD、APP、GHACT、交付後維護、作品迭代、出版可靠性及 R0 均保留，但定位為 T 建立、T 覆蓋、T→I 診斷、環境／授權邊界、真實 A/J 證據、時間追蹤、形成背景或研究過程自身稽核。PEP／PILOT-10 是介入比較支線，不是整體研究主線。

### 真實協作案例補充核驗：dmprav/merit
- 直接讀取 Issue #1004/#1005、PR #64/#65、相關 merge commits、PR files、PR reviews 及 Actions runs。
- PR #64/#65 reviews API 均為空陣列，未取得正式 PR review 記錄。
- PR #64 merge commit 對應一筆合併後排程型 Deferred verification workflow failure；不能推定為 PR 本身造成，但不得忽略。
- PR #65 merge SHA 對應的成功 Actions run 是 CodeQL dynamic scan，不是 PR 內文聲稱的 package tests／mutation checks CI 證據。
- PR #65 內文記錄 package tests、pre-commit 及五項手動 mutation checks；目前仍是作者側文字主張，未取得原始終端輸出或獨立重跑。
- PR #64/#65 有實際 diff 且已合併，但只能對各自範圍做有限 T↔A 判定；不能宣稱整體系統已完成。
- Issue #1004/#1005 仍是 Open 提案；#1004 的 Claude commit 是 failing test，不是修復；#1005 未找到完成修復 PR。
- Issue #219 是明確 AI 生成披露的持續 scout 狀態紀錄，但排程觸發、Agent 環境與人類介入程度仍不可觀察。

### 文件更新
新增 `research/RESEARCH_SYNTHESIS_AND_INTENT_AUDIT_2026-12-11.md`。
更新 `README.md`、`records/RESEARCH_CURRENT_STATUS.md`、`DOCUMENT_MAP.md`，將研究主線收斂到 T↔A 並標示各工作流位置。

### 本輪狀態
**已完成：** 依目前可取得的原始日誌、研究文件與對話摘要完成第一輪整體綜整；新增綜整文件並更新主要導覽／狀態文件；完成 merit 部分真實事件的第二輪核驗。

**尚未完成：**
- 完整歷史對話逐字稽核。
- 全研究庫每份文件與每條工作流的逐筆語義稽核。
- merit 完整 Issue→PR→review→CI→後續結果鏈；特別是原始測試執行證據及獨立 A。
- 第二、第三個不同專案的真實事件追蹤。
- 獨立評估者與跨模型／跨領域驗證。

### 下一步
繼續沿真實 Agent／人機協作事件鏈蒐集 T、I、A、J、C 證據；不再擴張完成差分類，不把 Runner／文件整理當作主線成果。對 merit 的 PR #64/#65 先補 workflow jobs/logs 與實際變更後狀態，再尋找其他專案作重複案例。


### merit Actions jobs 補充（2026-12-11）
- PR #64 merge SHA 的排程型 Deferred verification 只有一個 full-ready job；Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes 成功，但 Runtime suites 失敗，整體 workflow failure。這是合併後排程 run，不足以歸因於 PR #64；失敗 log bytes 尚未取得，原因 unknown。
- PR #65 merge SHA 的 Push on main 只有兩個 CodeQL 分析 jobs（actions、javascript-typescript），均成功；沒有 package tests 或 mutation tests，因此不能把該 Actions 成功當成 PR #65 功能測試證據。
- 已將上述細節補入研究綜整文件。


## 2026-12-11 — GHACT 新增 quantum-algos #536 完成事件與樣本盤點修正

### 本輪來源核驗
- 直接讀取 alinademi/quantum-algos Issue #536、全部 10 則 comments、issue events、實作 commit、merge commits、branch heads、exact-SHA Actions runs/jobs。
- Issue #536 T：地圖搜尋輸入、view selector、filter controls 的必要邊界在 light/dark 兩主題中可辨識；WCAG 2.2 SC 1.4.11 必要邊界至少 3:1；保留 focus/selected state；四種寬度；人工視覺及計算對比；不得 redesign。
- AI 軌跡：ChatGPT Codex Connector comments 有 Lock: GPT、Unlock: GPT 及實作 commit；Claude Code 後續同步主線；Claude Fable observer 在 detached worktree 審查 exact SHA 12a43252921e9b0e521e05ddcd87b4069ecd0e4c。
- 最終 diff：Finder.astro 四處 border token --rule → --ink-2；browser.test.mjs 新增八個 contrast/browser regressions。
- Observer 對 15 個控制邊界計算 contrast：舊值 1.371:1 light／1.522:1 dark；新值 6.589:1／8.328:1；對 control fill 7.236:1／8.032:1。檢查 4 widths × 2 themes、focus、selected state、axe、layout、keyboard interaction。
- Observer 記錄 3,288 tests pass、0 fail、345-page build、focused browser tests 12 pass、negative control 舊 token 如預期失敗。Exact-SHA Actions run 48728639088 success，含 typecheck、math/simulation tests、build、browser/accessibility、reference及evidence regression steps。
- Issue close event 指向 merge commit 55ede65b2fde1e1062d85c46c65d4b52e3a63fea；main branch merge history 包含該 commit。
- **限定判定：** T↔A 在 Issue #536 明確範圍內支持 aligned。G1 不能因無偏差證據而宣稱不存在；G2 有 diff/test/CI 支持限定實現；G3 不能由 AI observer 證明通用 evaluator 效度；C 不得擴大到整個網站或長期使用者結果。
- **限制：** Claude Fable 是 AI observer，不是獨立人類專家；未取得真實使用者研究或外部可及性專家審查。

### GHACT 樣本盤點修正
- 既有 case_studies/GHACT_EVENT_REGISTER.md 已包含 merit 5、goose 4、qwen-code 1，共 3 repositories／10 events；此前綜整文件只強調 merit，屬摘要漏列。
- 新增 GHACT-QALGO-001 後為 4 repositories／11 events。
- 11 個登錄事件不代表都已在本輪重新核驗；GOOSE／QWEN 仍依原登錄的探索性證據狀態處理。
- 更新 GHACT event register、研究綜整文件及 current status。

### 研究判斷與下一步
此案提供目前更完整的真實 T/I/A/J 證據鏈之一，支持以 T↔A 分析真實 Agent 協作事件具有可操作性，但仍是單一限定案例，不能推論整體 AI 完成率或 PEP 效果。下一步應逐事件核驗既有 GOOSE／QWEN 樣本與 MERIT 剩餘鏈，優先補 exact-SHA、CI logs、review、獨立 A 及人類決策證據。


### GHACT 初步跨案例對照及索引校正（2026-12-11）
- 對照 MERIT #1004/#1005（提案／缺口未證明修復）、MERIT PR #64/#65（限定變更已合併但 CI／測試證據邊界不等同整體目標），以及 quantum-algos #536（具體 T、量化 Oracle、實際 diff、negative control、AI observer exact-SHA review、CI 與 merge）。
- 暫定假設：完成可觀察性／可判定性可能同時受 T 可操作化、Oracle 可執行、A 留存及產出者外部檢查影響；目前樣本小、任務不同、分工不同，不能推論因果或回答是否因模型付費層級。
- 修正 GHACT register 為 4 repositories／11 events，並明確標示 GOOSE／QWEN 既有事件尚未在本輪逐一重核。
- DOCUMENT_MAP 最短閱讀路徑改以完成差核心模型 v0.2 為主；舊完成性分類保留歷史候選，不再作研究終點。


## 2026-12-11 — GHACT 第二輪逐事件重核：QWEN-001、GOOSE-005 與跨案例完成差對照

### QWEN #11929 → PR #16669
- 原始 Issue #11929 描述 Windows Terminal 1.12 下 streaming flicker；Issue 仍 Open。回報者留言的 WT 1.24 升級重測結果仍是未填的二選一 placeholder。
- PR #16669 最終 head 6715ef1ad492997f4b3eb8b9972ddb06d4dd4f34；merge commit 5ce6007154e76d0c61de29c003d473843ae75661；最終 changed files 只有 docs/users/support/troubleshooting.md（+6/-0）；2026-12-02 合併並發布 v0.29.3。
- PR 多輪 AI review 曾提出 Windows OS build 不等於 Windows Terminal version、WSL branch unreachable、WSL1/WSL2 pattern 錯置、Ink 7.0.3 已輸出 DECSET 2026 而新增 wrapper 形成 nested pair 等重要問題。中間程式碼及測試最終從 diff 移除；不得把它們算成最終合併 artifact 的缺陷。
- 最終 head exact-SHA Qwen Code CI run 46857801233 success；Linux Lint/Static、build tree、Linux tests、integration tests 成功；Windows Test、macOS、部分 E2E/sandbox jobs skipped。Managed Agent gate 46857801185 success。
- Final human review 核對 docs-only head 的文件聲明與 upstream／現有程式碼；18 個舊 review threads 因程式碼已不在最終 diff 而 resolved/dismissed。這是文件審查，不是原始 Windows 症狀的終端使用者驗收。
- **雙 T 判定：** PR 文件 T↔A aligned；原始 Issue 使用者症狀 T↔A unknown/unverified。沒有 runtime fix、WT 1.24 實機重測結果或 post-release symptom confirmation。

### GOOSE #13673 → #13684 → #13736
- PR #13673（merge 42055e73fda21edd8f3056a5eef682d08589aef0）：CI、unused-dependency、MCP conformance success；Live Provider Tests skipped。PR 自述 unit tests/fmt/clippy 通過，未做 live Google xhigh request。
- PR #13684（merge ea5dded738a46e1eac591642316ca8500a1e8158）：CI、MCP conformance、Live Provider Tests success；新增 Gemini 4 Neon catalog entries 與 Databricks service-name mapping tests。
- Issue #13736 仍 Open；目標是 Databricks v2 Gemini 4 Neon 的 Max 應傳 xhigh。Issue 唯一留言是志願者表示待 Ready 後願意做 local gateway request test，並明確尚未在 Databricks workspace 驗證。
- 直接讀取 current main 的 crates/oi-kit-providers/src/databricks_v2.rs，blob SHA 8dcb05b7a0fc3ccc2620f3567122329a4faae494；line 404 仍將 model-service FQN 的 formatter model name 替換為 placeholder model-service。後續 Gemini mapping 將 formatter reasoning effort 放入 thinking_config.thinking_level。GitHub issue search 未找到 implementation PR。
- **限定判定：** #13673／#13684 各自 T↔A 支持 aligned；#13736 在 repository-source 層級 gap_confirmed（根因路徑仍在、無修復 artifact），但真實 Databricks workspace request 仍未驗證。

### GHACT 登錄與研究綜整更新
- GHACT register 新增 GOOSE-005（Issue #13736），樣本由 4 repositories／11 events 更新為 4 repositories／12 events。
- 更新 QWEN-001 row，分開 PR 文件 T 與原始 Issue 症狀 T；補上 exact-head CI 與 skipped Windows test。
- 更新 GOOSE-001／002／003 的 exact-head CI 狀態；新增 #13736 後續整合缺口。
- 更新研究綜整、current status、README。跨案例比較明確保留局部 aligned、原始目標 unknown、下游整合 gap_confirmed 三種不同 T↔A 結果。
- **限制：** 這是公開 repository trace 的探索性分析，不能據此估計 AI 成功率、模型差異、付費層級效應或 PEP 因果效果。


### GOOSE Codex findings 與決策交接補充（2026-12-11）
- PR #13673 Codex review 提出 P2：Gemini 4 Neon catalog metadata 缺失，Max 會映射為 high；PR #13684 隨後新增 Neon entries 與 Databricks mapping tests，Codex review summary 為 completed/no unresolved findings。此為可追蹤的 reviewer finding→follow-up repair。
- PR #13673 同一 review 提出 P1：commit 自述尚無 Ready issue，repo AGENTS.md 要求 external implementation PR 先有 Ready issue 或明確 maintainer direction。PR 後來獲 maintainer approval 並合併，Issue #13672 亦關閉；但目前可見 comments/reviews 未找到該 P1 的明確 disposition 或 policy exception。
- 狀態只標 governance disposition unknown；沒有足夠證據宣稱違規，也不能假定已解決。技術 P2 修補不等於流程 P1 已處置。
- 已同步更新 GHACT event register 與研究綜整。


## 2026-12-11 — MERIT #1004/#1005/#219 深入核驗

### Issue #1004：partial provider usage receipt
- Issue #1004 仍 Open、label agent:ready；沒有 comments，也未找到 implementation PR。
- Claude-authored commit c849ea243e401f20e8419d3c853cc4637ebd9ab7（Co-Authored-By Claude Opus 5.5，含 Claude Code session URL）只新增 failing integration test，並非修復。
- Current main provider-request.server.ts blob SHA 69f92fae99c6bfa163521a1630a035163272ad40；recordReplyMetadata 仍直接將 metadata 傳入 attempt.record，沒有 issue 提出的 missing-total normalization。
- 判定：Issue 所要求的 settlement behavior 在 current-main source/test 證據層級 gap_confirmed；不能把 failing test commit 當成修復或已通過的測試。

### Issue #1005：application PDF permission test gap
- Issue #1005 仍 Open、label agent:ready；沒有 comments，也未找到 implementation PR。
- Issue 所列 mutation：將 readPdfCaseAccess 的 work_on_grants 改成 read_workspace 後，現有 @merit/applications integration suite 仍 56/56 通過；scratch probe 中非 manager 讀取 PDF 失敗。Round upload mutation 同樣顯示現有 56 tests 沒有覆蓋非 manager upload denial。
- Current main application-pdf.ts blob SHA 1197d961538c19ae10180bb084ae25d1b2043118；readPdfCaseAccess 與 readPdfRoundUploadAccess 目前仍使用 work_on_grants。現有 integration test 有 manager-to-manager／跨 case 檢查，但 issue 指出的 member/reviewer access regression test 尚未交付。
- 判定：test-coverage T↔A gap_confirmed；不可誤報為目前已發生未授權 PDF 洩漏，因 current source 仍保留正確的 work_on_grants gate。

### Issue #219：recurring scout state
- 讀取全部 298 則 issue comments。每則均帶 merit-scout-state-v2 sequence；seq 1–298 無缺號。
- Comment kinds：116 start、181 advance、1 roll back。它們是狀態轉換紀錄，不是 298 個獨立 run。
- seq 125 的 rollback 註明 runs from a Haiku dispatcher，要求 re-audit on Opus；這是跨模型品質控制／重審的可觀察記錄，但不能推論所有任務均由 Opus 完成或完全自主。
- 最後一則 seq 298（2026-12-10）仍更新 mechanism:authorization-policy 的 scout state。Cursor 記錄多個 area／mechanism 的 lastCommitSha、lastRunAt、lastPrNumber。
- 仍缺 scheduler trigger、runner 原始紀錄、每個 run 的完整輸入／輸出、run-to-PR mapping、人類介入及 rollback 理由的完整證據。

### 本輪研究判斷
- #1004 是行為／實作尚未修復的候選 gap。
- #1005 是測試覆蓋目標尚未完成，但目前權限 gate 仍在的案例；不能把 test gap 混成已存在 access breach。
- #219 是持續 Agent state／cursor 記錄；留言數不能當 run 數或成果數。
- 這三者分別檢查 runtime behavior、test coverage、persistent agent process，均回到同一 T↔A 核心，不新增完成差類別。
- 已更新 GHACT register、研究綜整與 current status。


### MERIT PR #64／#65 exact-head Deferred verification 原始 log 重新核對（2026-12-11）
- PR #64 head 0d53cfb4143ed6aec88c25f70724601f95cac058；Verify run 43367439727 success；Deferred verification run 43367440138 的 full-ready job 131695065952 failure。
- PR #64 full-ready job steps：Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes success；Runtime suites failure。原始 log 列出 20 個 Storybook/browser cases 失敗；失敗涉及日期欄位、grant-work navigation、workspace feature composition、窄版 layout 等。PR 本身是 docs-only 2 files +6/-4，不能直接把 browser failures 歸因於該 diff；也不能把 full-ready CI 稱為全綠。
- PR #65 head a16ab667af5c5edf0cfe8c8a1c37c0fba7c5771d；Verify run 43372216619 success；Deferred verification run 43372216538 的 full-ready job 131710371956 failure。
- PR #65 full-ready job steps：Build、Static checks、Package tests、Tooling self-tests、Security checks、Source-modifying probes success；Runtime suites failure。原始 log 列出 19 個 Storybook/browser cases 失敗。PR body 說明兩個 package test commands at 100% coverage、pre-commit 及五個手動 mutation checks；五個 mutation 現在各會令 access test 失敗。作者同時明確說 persisted integration suites 未執行。
- **證據更正：** Verify success 與 Deferred verification failure 是不同 workflow；不得把其中一個狀態覆蓋另一個。PR #65 局部 access unit-test 目標有支持證據，但 persisted integration suite 及 full-ready runtime suite 不可宣稱通過。PR #64 的文件局部目標可判定，但 full-ready job 仍非全綠。
- 更新 GHACT event register 與研究綜整；保留 browser failure 是否為既存／環境問題的未知狀態，未作因果歸因。


## 2026-12-11 — GHACT episode-level 樣本單位與納入規則修正
- 根據 QWEN-001（原始症狀 T vs docs PR T）、GOOSE-001/002/005（同一能力鏈的三個不同 T）及 MERIT-003（298 state transitions 不是 298 runs）修正抽樣單位。
- 後續以 bounded T episode 作為 outcome judgment unit；Issue／PR／Commit／review／CI／release 是 trace events，不自動等於獨立任務。
- 不同 T 即使位於同一追蹤鏈仍分開判定，但保留 episode_id 關係，避免把相關任務當獨立樣本。
- 納入 open／failed／withdrawn／partial／unverified cases；AI provenance 與 T↔A outcome 分離；缺證據保留 unknown。
- 目前 4 repositories／12 event rows 是目的性探索登錄，不是統計樣本；在完整抽樣框、episode 去重及可判定分母建立前，不計成功率或工具排名。
- 已更新研究綜整與 current status。


### QWEN #16669 final-head review chain 補核（2026-12-11）
- PR human reviewer 於 2026-12-02 09:45 審查 head 90db7875（docs-only +6/-0），不是最後 API 回報的 head 6715ef1。
- 後續作者留言顯示修正 tmux 版本文字、補 Risk & Scope、merge current main；最終 head 6715ef1。
- exact-head Qwen Code CI run 46857801233 success；Managed Agent gate 46857801185 success；Windows Test、macOS tests、部分 E2E/sandbox jobs skipped。
- exact-head Qwen Pull Request Review run 46857800851（pull_request_target）failure，review-pr job 的 Run review step failure；fallback-comment job success。
- 因此不能聲稱 final head 有完整 human review／review workflow pass。文件內容在前一 head 獲 human review，最終 head 的 CI 有局部成功證據；PR 文件 T 可有條件支持 aligned，review chain 保留 evidence gap。原始 Issue #11929 症狀仍 unknown/unverified。
- 已更新 QWEN-001 register row、研究綜整及 current status。


## 2026-12-11 — GHACT 即時重核：QWEN、GOOSE、MERIT
- 重新讀取 QWEN #11929 的 Issue 與全部留言。回報者稱已升級 WT 1.24.11911.0，但實際結果仍留有「閃屏消失／閃屏依舊」未填模板；conhost 對照為同一回報者自述，不能當成獨立重現。#16669 明確未在真實 WT 驗證 flicker。原始症狀 T 仍 unknown。
- 重新讀取 GOOSE #13736、全部留言及 current-main databricks_v2.rs。Issue Open 並指派 michaelneale；Luxe7 僅表示待 Ready 後願意接手，尚無 implementation PR。Current-main blob 8dcb05b7 仍將 format_config.model_name 設為 model-service；source-level gap confirmed，runtime unknown。
- 重新讀取 MERIT #1004/#1005 與 current-main source。兩者分別於 12/9、12/10 建立，均 Open、0 comments、agent:ready。#1004 provider-request.server.ts blob 69f92fae 仍直接 attempt.record(metadata)；#1005 application-pdf.ts blob 1197d961 的兩個 access query 仍用 work_on_grants。#1005 僅判定 test-coverage gap，不宣稱 production access leak。
- 重新讀取 MERIT #219 全部 298 comments，seq 1–298 連續；116 start、181 advance、1 rollback。75 個 start transitions 帶唯一 claim ID；41 個舊式／多 area start（seq 1–167）沒有 per-target claim／startedAt。state v2 snapshots 帶部分 startedAt、claim、lastRunAt、lastCommitSha、lastPrNumber，comments 也有掃描結果摘要；這些 claim 仍不能直接換算成獨立 run 數，raw execution trace、tool calls、完整 artifact mapping、人類監督仍不足。seq 125 記錄 Haiku dispatcher rollback for Opus re-audit，不能證明 Opus 已完成獨立重審。
- 更新 GHACT event register、research synthesis、current status；結果一律回到有界 T↔A，不新增完成差類別，不計成功率。


### 人類主導對照候選搜尋（2026-12-11）
- 對 dmprav/merit、aaif-goose/goose、QwenLM/qwen-code、alinademi/quantum-algos 四個 GHACT repositories 搜尋 PR 描述中的 "without AI"、"no AI assistance"、"AI was not used"、"written by hand"。
- 未找到可核驗的明確 no-AI author-process statement；部分命中只是描述中出現相同字詞，不能作為人類主導證據。
- 這不是完整全文稽核，也不能證明沒有 human-led work。未披露／未命中仍為 U，不得改標 H；目前沒有合格 human-led control candidate，故不做 AI-vs-human 成功率比較。
- 已將限制與下一步寫入研究綜整及 current status。


### 2026-12-11 — GHACT 12 event rows episode／T 去重收斂
- 重新讀取 GHACT register 與 12 個原始 Issue／PR，另追讀 Goose #13672、Quantum-algos #350 兩個被引用的原始目標，以及 Qwen #11929、Goose #13736、Quantum-algos #536 的完整留言。
- 建立 `case_studies/GHACT_EPISODE_AND_TARGET_CROSSWALK_2026-12-11.md`：原 12 event rows 對應 14 個可辨認的 bounded T claims；14 不是統計獨立樣本，不得計算成功率。
- 修正 Qwen #11929 與 PR #16669 的合併列：原始閃屏症狀與 troubleshooting 文件是不同 T；WT 1.24 欄位仍是未填選項模板，PR 明言未在真實 WT 重現。
- Goose #13672／PR #13673、#13684 catalog、#13736 Databricks v2 placeholder 分開驗收；上游 formatter/catalog 成果不替代 Databricks runtime 驗證。
- Quantum-algos #350 父層 audit 與 #536 map 子任務分開驗收；#536 有 exact-SHA CI、negative control 與獨立 observer 證據，#350 仍 open。
- MERIT #1005 僅判定 regression-test coverage gap，不宣稱 production PDF leak；MERIT #219 的 298 comments 保留為 state trace，不換算成獨立 run 數。
- 四組高資訊候選供下一階段盲化重評：QALGO #536、QWEN #11929／#16669、GOOSE #13736、MERIT #1005。若無真正獨立評估者，盲評階段不得宣稱執行。
- 本輪階段停止條件達成：12 rows 已盤點、每個 T 有來源或明確缺口、每個 A 有證據或缺失標記、每個判定有邊界；下一步改為封存證據包與獨立重評準備，不擴大樣本。


## 2026-12-12 — 對話研究內容與既有 ACQJ 主線對照

- 使用者更正研究庫位置：本研究應以 `catcatAI/AI-Completion-Quality-Research` 為準，不應歸檔至 Unified-AI-Project。
- 核對正確研究庫後，確認本次對話提出的計算機未知必要條件、隱含要求、非必要陷阱、證據過度推論、條件敏感性及反事實測試，已分別由 CCET-01 與 PILOT-05／06／08／09 涵蓋。
- 本次助手提出的 A–E 流程、三連續性與 D0–D3 只作對話草案；映射回既有 T↔A、I／J／C 及要求來源／必要性判定，不建立平行完成理論或新分數。
- 文件管理應用程序推演僅記為未預註冊候選案例；未建立獨立 oracle、未執行實作或盲測，不計入任何 PILOT 樣本或結果。
- 詳細重疊對照、概念映射及停止規則見 [2026-12-12 對話研究內容與既有 ACQJ 主線對照](2026-12-12_DIALOGUE_RECONCILIATION_WITH_EXISTING_COMPLETION_RESEARCH.md)。
- 本輪未改變 ACQJ 核心模型 v0.2、CCET／PILOT 狀態或既有研究階段門檻；本次新增的是主線去重與對話來源追溯紀錄。
