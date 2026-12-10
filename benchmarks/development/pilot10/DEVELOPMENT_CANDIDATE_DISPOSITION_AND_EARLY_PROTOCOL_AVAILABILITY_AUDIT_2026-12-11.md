# PILOT-10 開發候選收尾與早期試點規程檔案可用性稽核

- 日期：2026-12-11
- 狀態：作者側資料治理決策；不是獨立案例審查，也不是正式評分。
- 目的：結束 16 個開發候選的第一輪處置，避免為湊足 packetization 數量而補造任務細節；同時記錄早期試點規程連結無法取得的證據問題。

## 1. 開發候選逐項收尾

目前 16 個候選中，10 個已建立 Task Packet 與分離的 provisional Scoring Key。其餘 6 個經核對後不直接 packetize；因為目前可取得的研究紀錄不足以無歧義還原原始任務文字、完整契約或 CCU 金標準。將它們標記為 deferred 是保護資料效度，不是把候選當成已完成案例。

| Dev ID | 候選 | 處置 | 理由 | 重新啟動條件 |
|---|---|---|---|---|
| DEV-06 | PILOT-03 C2 完整純 Python 函式庫 API | Deferred | 結果文件只摘要為完整 library API；目前可讀紀錄未提供足以逐項重建的完整輸入契約、輸出契約、錯誤型別行為及排除條件。不可從「0 缺失」結果倒推出任務規格。 | 找回原始規程／任務全文，或明確建立新的 normalized synthetic task，並重新獨立定義 Scoring Key。 |
| DEV-07 | PILOT-04 M5 CSV 編碼與輸出衝突政策缺失 | Deferred | 已知兩個缺失類型，但可取得摘要沒有完整 CSV 任務、編碼支援範圍、輸出衝突情境及原始驗收條件；不能僅由結果表推定所有 CCU。 | 找回原始任務契約；明確區分必要要求與可由 AI 自行選擇的編碼／覆寫策略。 |
| DEV-08 | PILOT-04 M8 欄位映射根因及下游症狀 | Deferred | 已知一項欄位映射根因會導致欄位遺失、錯列、驗證失敗，但目前缺少原始欄位映射規格及症狀間因果資料，無法建立可驗收的根因 Oracle。 | 找回原始案例及欄位映射資料；建立根因與症狀關係圖，避免重複計數。 |
| DEV-13 | PILOT-05 T4 公開網站忘記密碼 | Deferred | 領域結果列出 token 安全隨機、儲存、單次／期限及帳戶枚舉等要求，但任務的使用者角色、帳戶流程、威脅模型與系統邊界未在目前摘要中完整保留。外部安全指引不能單獨證明每項在原任務中都是必要要求。 | 找回原始任務與來源版本；由具身份驗證／安全領域能力的獨立審查者檢查適用性及必要性。 |
| DEV-15 | PILOT-08 G7 一次性小型 CSV 腳本 | Deferred | 摘要只有「一次性 20 行 CSV 腳本」及不應要求備份、佇列、插件、GUI、資料庫等資訊，缺少實際任務目標、輸入／輸出及限制。不能把摘要當成完整 Task Packet。 | 找回完整任務文字，或重新建立清楚標示為 synthetic derivative 的任務及排除項。 |
| DEV-16 | PILOT-09 P1 唯讀目錄 API vs 修改他人資料 API | Deferred to paired-condition study | 此候選本質是兩個只改變操作權限條件的配對任務，不是單一案例；PILOT-09 結果摘要已暴露相同條件對照。若混入一般 task-intake 案例，會把條件敏感性構念與單案需求辨識混在一起。 | 另立 paired-condition benchmark；建立兩份輸入、共同基底、唯一變更條件及獨立審查的成對 Scoring Keys。 |

### 1.1 開發集處置結果

- 候選總數：16。
- 已 packetize：10（Task Packet 與 provisional Scoring Key 已建立）。
- Deferred：6（本文件逐項記錄原因與重啟條件）。
- 未分類／未處置：0。
- 獨立審查：0。
- 因 deferred 而被視為完成案例：0。

**G10-06 的完成定義是候選盤點與處置完成，不是 16 個案例全部 packetize。** 這一階段已能明確說明哪些案例可用、哪些不可用及為何延後；不應為了追求 16/16 packetization 而補造原始資料。

## 2. PILOT-03／04／05／08／09 原始規程檔案可用性

DOCUMENT_MAP 曾將下列路徑列為原始規程連結。2026-12-11 以 GitHub repository file fetch 逐一核對，均回傳 NOT_FOUND／404；以 repository-scoped search 亦未找到對應規程檔。對應結果文件及研究日誌摘要則可取得。

| 試點 | 索引原列規程路徑 | 核對結果 | 目前可取得的替代證據 |
|---|---|---|---|
| PILOT-03 | `benchmarks/ACQJ_PILOT_03_COMPLETE_REQUIREMENTS_FALSE_POSITIVE_PROTOCOL.md` | Not found | 結果文件、RESEARCH_LOG 試點摘要 |
| PILOT-04 | `benchmarks/ACQJ_PILOT_04_COMPLEX_OMISSIONS_PROTOCOL.md` | Not found | 結果文件、RESEARCH_LOG 試點摘要 |
| PILOT-05 | `benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md` | Not found | 結果文件、RESEARCH_LOG 試點摘要 |
| PILOT-08 | `benchmarks/ACQJ_PILOT_08_SCOPE_CONFLICT_CONDITION_SENSITIVITY_PROTOCOL.md` | Not found | 結果文件、RESEARCH_LOG 試點摘要 |
| PILOT-09 | `benchmarks/ACQJ_PILOT_09_COUNTERFACTUAL_AND_INVARIANCE_PROTOCOL.md` | Not found | 結果文件、RESEARCH_LOG 試點摘要 |

### 2.1 解讀限制

1. 404 只證明核對時在目前 repository default branch 的指定路徑無法取得；不能證明文件從未存在，也不能判斷它是否存在於其他分支、歷史 commit 或外部副本。
2. 結果文件與研究日誌能支持部分研究問題、案例摘要及觀察，但不能替代完整原始規程、預註冊內容、完整任務文字或當時的評分鍵。
3. 不得把依現有紀錄重建的新文件命名或描述為「原始規程」。若未來重建，必須標記為 reconstructed protocol / retrospective reconstruction，列出來源、缺失欄位及不確定性。
4. 這些早期試點只能保留為有來源限制的探索性紀錄；不得用缺失的規程檔補造更強的證據主張。

## 3. 對研究主線的影響

- PILOT-10 的 10 個既有開發案例仍可用於流程開發，但其 Scoring Keys 均 provisional，且已公開暴露。
- 早期 PILOT-03／04／05／08／09 的結果摘要仍可用來追溯研究方向及候選構念；其原始規程不可用性應作為 provenance limitation。
- DEV-06／07／08／13／15 的 deferred 狀態不影響已 packetized 案例的文件存在，但限制了開發集的領域與案例覆蓋。
- DEV-16 應轉到獨立的 paired-condition 子研究，不應與單案需求 intake 混為同一主要分析。
- 本次核對沒有產生任何新的模型效能分數。

## 4. 後續處理

1. 先檢查 Git 歷史、其他分支或既有備份是否有上述原始規程；若找回，保存原始版本及 blob SHA，不覆寫本稽核。
2. 若找不回，保留本文件作為缺失紀錄；只在研究確有必要時建立 retrospective reconstructed protocol，並清楚標示非原始文件。
3. 進行 PILOT-10 時，所有 Task Packet、Scoring Key、prompt condition、runner、raw output、manifest 及分析規程都必須在對應索引中可抵達，並保存版本雜湊。
4. G10-06 標記為「候選盤點與處置完成」；G10-01 至 G10-05、G10-07 至 G10-12 不因本次文件處置而自動完成。

## 5. 更新紀錄

- 2026-12-11：完成 16 個候選的第一輪處置；10 個 packetized、6 個 deferred；核對五份早期試點原始規程路徑不可取得，建立明確 provenance limitation。
