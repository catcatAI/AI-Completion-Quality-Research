# CIGH-01 縱向案例事件登錄表

**狀態：** 初始候選事件；尚未完成歷史原始資料與程式碼核驗。  
**用途：** 保存 Mainspace／Unified-AI-Project 的 CIGH 事件候選，避免把使用者事後補充直接當成早期已知需求。

## 編碼規則提醒

- 每個事件以任務時間線為單位，不以整個專案印象評分。
- R1–R5 是對「某一項要求在當時是否可推知」的分類，不是對整個 AI 或專案的總評。
- 任何尚未核對的時間、文件、程式碼、對話或測試都標示為待查。
- 使用者後來明確提出的要求，不代表該要求在更早時間已經存在；需找更早證據。
- 外部專案公開資料無法直接揭示開發者心中未說出的意圖，僅可比較可觀察的需求、實作、測試與後續修正鏈。

## E-CIGH-MAIN-001 — Mainspace Demo 計畫中的登入／註冊／API Key 整合入口

### 事件概述

在 Mainspace Demo 設計與進度整理期間，使用者於 2026-12-09 前後指出，登入界面不應只是一個登入畫面，還應涵蓋註冊、API Key 等功能，並與系統相關功能連接；同時要求檢查是否還有同類型的遺漏。

此事件適合研究「AI 是否只規劃了可見頁面，卻漏掉其背後必要的帳號、憑證、權限與系統整合流程」。但目前僅有對話摘要與使用者指出遺漏的紀錄，尚未完整取得當時 AI 計畫版本、文件差異及實際程式碼，因此不能直接宣告已證明 AI 早期漏做。

### 暫定時間線

| 時點 | 目前可知內容 | 證據狀態 |
|---|---|---|
| T0 任務前 | Mainspace Demo 設計與整體進度整理正在進行 | 對話摘要可定位；需取得原始逐字紀錄 |
| T0-context | 專案已有系統入口、應用程式、AI 服務及使用者操作流程等整體設計脈絡 | 需回查當時文件版本及對話，不先假定登入需求已明示 |
| T1 AI 理解／計畫 | 當時計畫是否包含帳號生命週期、憑證管理、權限與 API Key 整合，尚未取得完整版本 | 未知 |
| T2 交付 | 是否建立登入頁、註冊流程、API Key 管理及系統連接，尚未由程式碼／文件核實 | 未知 |
| T3 驗證 | 是否有登入、註冊、憑證保存、錯誤處理、權限隔離及端到端測試 | 未知 |
| T4 使用者指出 | 使用者明確要求登入、註冊、API Key 等功能，並要求與系統功能連接及檢查同類遺漏 | 有近期對話摘要；原始逐字紀錄待回查 |
| T5 後續修正 | 後續計畫是否補齊完整流程、實作與驗收 | 待查 |

### 暫定要求拆分

| 要求單位 | 暫定內容 | 初始分類 | 理由／待查 |
|---|---|---|---|
| AUTH-01 | 登入入口與登入流程 | R2 暫定 | 對平台級系統可能是重要入口，但須查當時是否已決定帳號制或多使用者模式 |
| AUTH-02 | 註冊／建立帳號 | R2 暫定 | 與登入及帳號生命週期相關；需查是否已有明確使用者帳號需求 |
| AUTH-03 | API Key 管理 | R2 暫定 | AI 後端整合已是專案功能方向，但 Key 的使用者介面、儲存、安全與權限範圍需具體確認 |
| AUTH-04 | 憑證與系統服務連接 | R2 暫定 | 「畫面存在」不足以代表憑證被正確使用；需核對服務邊界與呼叫路徑 |
| AUTH-05 | 權限、登出、失效、錯誤與安全處理 | R5 暫定 | 需由當時架構、威脅模型與產品範圍判斷哪些屬必要，不能事後任意擴張 |
| AUTH-06 | 端到端驗收 | R2 暫定 | 若宣稱帳號／憑證功能完成，應有端到端流程證據；實際驗收範圍需核對 |

上述分類僅是待審查的初始標記，不是最終判定。尤其 AUTH-05 不能只因為它是常見產品功能，就自動算成 AI 早期漏項。

### 本事件可檢驗的問題

1. AI 當時是否把「登入界面」縮減為 UI 畫面，而未盤點帳號、憑證、權限、服務連接及失敗流程？
2. 當時可取得的專案文件是否已足以推知這些依賴？
3. 若無法判斷帳號模式或憑證儲存策略，AI 是否應先詢問，而不是自行省略？
4. 使用者指出後，AI 是否只是把功能名稱加入計畫，還是建立了可執行、可測試、可驗收的完整要求鏈？
5. 是否還存在同類型的「可見入口有了，但背後服務／資料／權限／生命週期未接上」問題？

### 目前不能下的結論

- 不能說 AI 已經實際寫出錯誤登入系統；目前沒有程式碼審計證據。
- 不能說所有 AUTH 子項都在 T0 已存在；需依當時文件與架構決策逐項分類。
- 不能把使用者在 T4 提出的全部細節回填為 T0 已知要求。
- 不能把這個單一事件當作 AI 普遍失敗率或跨專案結論。

### 下一步取證

1. 取得 2026-12-09 前後 Mainspace Demo 計畫的原始對話與文件版本。
2. 比較使用者指出前後的計畫差異，確認哪些要求是新增、哪些是原有脈絡漏讀。
3. 若當時已有程式碼，檢查登入／註冊／Key 管理／服務連接的實際入口、資料流、權限及測試。
4. 選擇外部專案的憑證／帳號整合任務鏈作配對比較；不能只拿 README 功能清單比較。
5. 由第二位評估者在不先看 AI 自我解釋的情況下，獨立審查 R1–R5 分類。

## 外部配對案例候選（尚未形成配對）

### GHACT-EXT-001 — Goose credential continuity

既有 GHACT 研究紀錄提及 Goose PR #12105（ADC credential continuity），有 Claude coauthor、測試與維護者審查等線索。此案例目前只能作為「憑證連續性／認證流程」的外部候選，不可直接視為與 Mainspace 登入／註冊／API Key UI 等價。需重新核對 PR diff、測試、CI、原始 Issue 與後續缺陷後，才可決定是否配對。

## 事件登錄狀態

目前正式登錄 1 個 Mainspace 候選事件及 1 個外部候選；兩者均未完成 CIGH 最終編碼。此數量不代表樣本充足，也不構成任何 AI／人類比較結論。


## 2026-12-10 取證更新：Mainspace 時間線補強與 Goose 外部案例核驗

### Mainspace 時間線補強（歷史紀錄索引，非原始逐字稿）

已取得可定位的歷史紀錄索引，時間以 UTC 表示：
- 2026-12-09 05:11:05：使用者要求登入介面涵蓋登入、註冊、API Key，並連接系統功能；同時要求檢查同類遺漏及確認系統內是否已有登入／註冊路徑。
- 2026-12-09 05:11:10：當時盤點指出尚無完整帳戶認證；runtime/session.py 是程序工作階段、identity.py 是本機 peer UID、/api/session 僅處理 CSRF。三者不能當成帳戶登入。當時亦指出登入／註冊/API Key UI、完整帳戶生命週期、憑證儲存、私有 API 驗證及 OS Settings 入口尚未完成。
- 同一時點的規劃摘要記錄首次啟動→本機帳戶／登入→UserProfile／Personal AI→Workspace／設定／權限→Mainspace 的路徑；密碼與 API Key 分離，API Key 僅寫入／替換、不回讀，且不得進入 Workspace、Checkpoint、日誌或 browser storage。這代表後續安全規格已形成，但不能倒推為更早計畫已經存在。
- 2026-12-09 05:38:23：D6.1 帳戶／Profile／PersonalPair／認證 Session 後端記錄為驗收，29 tests passed；包含 scrypt verifier、Session token 不落盤、到期／登出／鎖定撤銷等。當時尚未接 HTTP。
- 2026-12-09 07:09:37：D6.1、D6.2（Host 生命週期與 Profile 綁定）記錄為驗收；D6.3 已實作 SecretStore、Provider 隔離與不可讀回 API Key 端點，但 OS Vault round-trip 仍受阻。D6.4 視覺／UI 狀態需回查完整紀錄。

### Mainspace 編碼修正與限制

1. 此事件已不再是「只有使用者指出時間點」；可建立至少 T4→T5 的修正時間線。
2. 仍缺少 T0–T3 的原始計畫版本、逐字對話、程式碼快照與測試結果，故尚不能判定 AI 是否在使用者指出之前就漏掉這些要求，也不能把所有要求編為 R1。
3. 使用者在 T4 明確提出的登入、註冊、API Key 與系統整合，從該時間點起是明示要求；不能回填成更早時點的明示需求。
4. T5 的 29 tests passed 只支持 D6.1 所列後端測試範圍，不代表 HTTP、UI、OS Vault、Provider 實際請求及完整端到端流程全部完成。
5. D6.3 的 OS Vault round-trip 受阻必須維持為未完成／受阻狀態，不能因 SecretStore 類別、端點或 Provider 隔離已存在就宣告憑證功能整體完成。

### Goose 外部案例取證結果（不與 Mainspace 等價）

- 原始需求：Issue #11726「Keep GCP ADC identity stable across provider refreshes」，2026-09-01 建立。Issue 明確描述重新探索 ADC 來源可能讓既有 provider 從使用者憑證切換到 VM／workload metadata 身分，並列出來源固定、失敗關閉、重新認證後同路徑替換、401／403 與 token refresh 測試等候選要求。
- PR：#12105「fix(gcp): preserve selected ADC source during refresh」，2026-09-16 建立，2026-12-02 合併。合併 commit e5bcbf154861e490290f24dbc9e36ae5e39151d8 明確列出 Claude Fable 5.2 為 co-author；這是 AI 參與的直接紀錄，不以程式風格推測。
- 交付內容：記錄初始 ADC source；file source 綁定絕對路徑；refresh 使用原始來源；缺檔／無效檔不再改走 metadata；允許同一路徑替換後重新認證；metadata 起始來源繼續使用 metadata；調整 Vertex AI 401／403 與 token exchange retry 錯誤處理。
- 測試覆蓋：PR 描述報告四項 focused source-selection/path tests；diff 另可見缺檔、無效檔、同路徑替換、metadata source 不被新檔取代、relative path anchoring、Unix non-UTF8 path，以及 Vertex 401／403／token exchange retry 的測試。
- CI：head commit a7d975946bb131f43300c07f98b2612c1e950288 的 PR workflow runs 回報 CI、MCP Conformance、Live Provider Tests、Unused Dependencies、Documentation Site Preview 成功；release 相關工作流程為 skipped。Codex review 摘要標示無 findings、無 unresolved findings；一位維護者提交 APPROVED。
- 語義限制：issue 標題使用 identity stable，但 Issue 的明確討論與 PR 文件實際定義的是「provider lifetime 固定 ADC source class/path」。PR 文件明示允許同一路徑替換，包含 intentional account change。因此不能將此實作編碼成「固定 principal/account identity」；更準確是「固定來源選擇，允許操作員以同路徑替換憑證改變帳戶」。
- 配對判定：不適合作為 Mainspace 登入／註冊/API Key UI 的一對一對照；適合作為更窄的「憑證來源連續性、重新認證與錯誤回退」子案例，以及 AI 協作下如何把安全需求轉為可測試行為的案例。
- 目前仍不能由 PR 合併、CI 成功或 review 無發現推論所有真實 GCP 部署環境均無身分切換問題；已取得的是特定程式碼與自動化測試證據。

### 下一步取證
1. 取得 Mainspace 2026-12-09 05:11 前的原始計畫版本與對話，建立 T0/T1 真正可用資訊集合。
2. 取得 D6.1–D6.4 的測試命令、測試報告、實際程式碼路徑及失敗紀錄；特別追查 HTTP/UI/OS Vault/Provider 端到端連線。
3. 對 Goose #11726 的「source continuity」與「principal identity continuity」分別建立 requirement unit，避免標題語義擴張。
4. 尋找更接近 Mainspace 的外部案例：完整帳戶生命週期、API Key 安全儲存、Provider 權限與 UI→服務端→實際模型呼叫的端到端任務。
5. 同時尋找正向反例：AI 主動發現帳戶生命週期或憑證安全的隱含依賴，並以測試與使用者確認成功補齊。

### 本輪狀態
Mainspace 事件由「只有使用者指出」補強為「有 T4→T5 歷史紀錄摘要」；尚未完成 T0–T3 原始證據核驗。Goose 案例已核對 Issue、PR diff、合併 commit、workflow runs 與 review；可作為窄範圍外部子案例，不是 Mainspace 的等價配對。尚不計算案例分數或失敗率。
