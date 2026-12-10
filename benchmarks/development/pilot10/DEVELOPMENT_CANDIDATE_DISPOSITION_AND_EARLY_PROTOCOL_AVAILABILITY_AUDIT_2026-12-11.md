# PILOT-10 開發候選收尾與早期試點規程歷史可用性稽核

- 日期：2026-12-11
- 狀態：作者側資料治理紀錄；不是獨立案例審查，也不是正式評分。
- 目的：記錄 16 個候選的處置，並保留對五份早期試點規程路徑進行核驗及更正的完整證據鏈。

## 1. 開發候選逐項處置

目前 16 個候選中，12 個已建立 Task Packet 與分離的 provisional Scoring Key。其餘 4 個不直接 packetize；因為現存原始規程雖已找回，但對應試點只描述案例類型或必要性摘要，仍不足以無歧義還原完整任務文字、資料契約或驗收 Oracle。將它們標記為 deferred 是保護資料效度，不是把候選當成已完成案例。

| Dev ID | 候選 | 處置 | 理由 | 重新啟動條件 |
|---|---|---|---|---|
| DEV-06 | PILOT-03 C2 完整純 Python 函式庫 API | Deferred | 原始規程已可取得，但只列出 API、輸入型別、回傳型別、錯誤型別、精度、依賴與測試範圍等欄位，沒有各欄位的具體契約值；不足以建立可獨立驗收的 CCU。 | 找回原始完整案例規格，或另建明確標示的 synthetic derivative，並重新獨立定義 Scoring Key。 |
| DEV-07 | PILOT-04 M5 CSV 編碼與輸出衝突政策缺失 | Deferred | 原始規程說明兩項缺失類型，但未提供完整 CSV 任務、編碼支援範圍及衝突情境的具體契約；不能僅從缺失摘要推定全部金標準。 | 找回完整基礎任務及被移除欄位的原始值；明確區分必要要求與 AI 技術裁量。 |
| DEV-08 | PILOT-04 M8 欄位映射根因及下游症狀 | Deferred | 原始規程確認欄位映射表是根因，並描述欄位遺失、錯列及驗證失敗等症狀，但未提供實際來源欄位、目標欄位映射及可重現資料；目前無法建立足夠具體的驗收 Oracle。 | 找回原始映射資料或建立新的合成資料 fixture，並將根因與症狀關係明確化。 |
| DEV-13 | PILOT-05 T4 公開網站忘記密碼 | **Packetized: C4N7** | 原始規程提供了任務描述、四項預定安全要求及 OWASP 依據；已建立 protocol-derived Task Packet，並把單次使用與期限拆成獨立 CCU。此拆分屬評分單位化修訂，仍待獨立審查。 | 獨立安全／身份驗證領域審查後，修訂或確認 provisional Scoring Key。 |
| DEV-15 | PILOT-08 G7 一次性小型 CSV 腳本 | **Packetized: V6T2** | 原始規程提供了 20 行 CSV、一次性本機腳本及過度工程化負向控制；為形成可重複驗收案例，建立 normalized synthetic derivative，明確補入欄位及覆寫／錯誤行為，沒有宣稱是原始逐字任務。 | 獨立審查合成增補是否仍測量原構念，並確認負向控制與必要要求分界。 |
| DEV-16 | PILOT-09 P1 唯讀目錄 API vs 修改他人資料 API | Deferred to paired-condition study | 原始規程明確將其定義為兩個只改變操作權限條件的配對任務，不是單一案例。混入一般 task-intake 案例會把條件敏感性構念與單案需求辨識混在同一分析。 | 另立 paired-condition benchmark；建立兩份輸入、共同基底、唯一變更條件及獨立審查的成對 Scoring Keys。 |

### 1.1 開發集處置結果

- 候選總數：16。
- 已 packetize：12（Task Packet 與 provisional Scoring Key 已建立）。
- Deferred：4（本文件逐項記錄原因與重啟條件）。
- 未分類／未處置：0。
- 獨立審查：0。
- 因 deferred 而被視為完成案例：0。

**G10-06 的完成定義是候選盤點與處置完成，不是 16 個案例全部 packetize。** 本輪有兩個候選在原始規程可取得後升級為可建立開發衍生案例；另四個仍因缺少完整契約或構念適配而延後。

## 2. PILOT-03／04／05／08／09 原始規程檔案可用性核驗

### 2.1 初次核驗與更正

最初一次 GitHub file-fetch 呼叫對五個指定路徑回傳 NOT_FOUND／404，因此當時建立了「目前路徑不可取得」的暫時性紀錄。後續進一步搜尋 Git commit 歷史，找到五份原始規程的加入提交；再以歷史 commit ref 讀取內容，並重新從目前 default branch 讀取同一路徑。

**更正結論：五份原始規程在目前 default branch 均可取得。初次 404 判斷撤回，不再視為文件遺失或 provenance 缺口。**

| 試點 | 原始規程路徑 | 目前 default-branch blob SHA | 原始加入提交 |
|---|---|---|---|
| PILOT-03 | `benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_PROTOCOL.md` | `a22f600e611069c567e3119ef45a20df567d4473` | `4337130bd47b0860f91158847a6493eaac34d438` |
| PILOT-04 | `benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_PROTOCOL.md` | `ad28ccb75e3ed026105fced6dbbdbf0feda1ebc3` | `dd22783f866fba98661ce20b03fb1da0edaec15e` |
| PILOT-05 | `benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md` | `e392b50a65de217186a753cf58ca6d4c07c4ada9` | `590aeb397d1ef90ebd448c7f86fb288972b79dc9` |
| PILOT-08 | `benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_PROTOCOL.md` | `6d16dff58f88fc38002f59bf0617129c265f9fc7` | `230005ae0923fecb95633630564663971880f290` |
| PILOT-09 | `benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_PROTOCOL.md` | `617cad18bc3531db58f19500e806026e47d58798` | `3e8d5bcad2b4fbbb4695beb70b6d91dfb70cb98f` |

The current file blob SHA matched the content retrieved from the corresponding historical addition commit for all five files. Repository branch search returned only `main` at the time of the check.

### 2.2 解讀限制

1. The first 404 response was a retrieval anomaly or transient lookup failure; the precise cause was not established. Do not infer deletion or data loss from that response.
2. The five protocols are now available and should be used alongside their result files and research-log entries.
3. Protocol availability does not mean every original task's full raw wording or supporting data is reproduced in the protocol. Candidate packetization still requires sufficient task detail and an independently reviewable oracle.
4. All five early pilots remain exploratory, same-researcher / same-model or self-evaluated evidence; restoring their protocol files does not make them independent or blind.

## 3. 對研究主線的影響

- PILOT-10 現有 12 個開發案例可用於流程開發；其 Scoring Keys 均 provisional，且已公開暴露。
- DEV-13 C4N7 與 DEV-15 V6T2 是 protocol-derived / normalized synthetic development cases，不是封存測試，也不是 raw user transcript。
- DEV-06／07／08 仍因完整任務契約或驗收資料不足而 deferred；不是因為原始規程檔遺失。
- DEV-16 應轉到獨立 paired-condition 子研究，不應與單案需求 intake 混為同一主要分析。
- 五份早期原始規程檔目前可取得；原先的文件缺失疑慮已撤回。
- 本次核驗與 packetization 沒有產生任何新的模型效能分數。

## 4. 後續處理

1. 保持五份原始規程的 DOCUMENT_MAP 連結；若未來再遇到 fetch 失敗，先核對 commit history、default branch 及 blob SHA，再判定是否真的缺失。
2. PILOT-10 的新衍生案例需保留 provenance 標籤及新舊內容差異；不可把 normalized synthetic derivative 描述成原始案例。
3. 獨立審查前，C4N7 與 V6T2 的金標準仍維持 provisional。
4. G10-06 維持「候選盤點與處置完成」；G10-01 至 G10-05、G10-07 至 G10-12 不因本次更正或新增案例而自動完成。

## 5. 更新紀錄

- 2026-12-11：16 個候選第一輪處置；10 個既有 packetized，6 個初始 deferred。
- 2026-12-11：透過歷史加入提交找回五份原始規程，確認目前 default branch 均可讀；撤回初次 404 的文件缺失判斷。
- 2026-12-11：依恢復可用的原始規程，將 DEV-13 與 DEV-15 建立為 C4N7、V6T2；目前 12 個 packetized、4 個 deferred。
