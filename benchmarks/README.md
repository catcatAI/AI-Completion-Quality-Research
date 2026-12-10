# Benchmark 規劃

## 狀態

尚未建立正式 Benchmark，也沒有可宣稱的基準分數。本目錄先定義未來測試集的治理方式。

## 初始領域

- software：軟體與系統工程
- visual_art：視覺美術與設計
- interaction：交互與使用者體驗
- research：研究與實驗
- integration：跨領域整合（後續加入）

## 每個測試案例必須包含

唯一 ID 與版本、原始需求及情境、預期目的與限制、領域品質規準、可接受與不可接受範例、AI 完成宣告與信心、獨立評估程序、證據及判定理由、隱藏測試或反例（適用時）、授權與隱私限制。

## 正式啟動門檻

案例具代表性且不只取自單一專案；規準經領域適任者檢查；評估者一致性已測量；資料分割與防洩漏明確；指標與分析方法固定；包含失敗案例與不確定性報告。

## 禁止事項

不得用少數挑選案例產生排行榜；不得把不同領域分數直接合併；不得只以 AI 自評作為標籤；不得將初步探索結果宣稱為模型普遍能力。


## 導覽入口

- [PILOT-10 開發集索引](development/pilot10/README.md) — 當前主線比較資料；Task Packet、Scoring Key、執行診斷與下一步。
- [PILOT-10 獨立審查交接包](ACQJ_PILOT_10_INDEPENDENT_REVIEW_PACKET.md) — B/C 提示詞、評分手冊及十個開發案例的審查入口。\n- [PILOT-10 比較設計規程](ACQJ_PILOT_10_INDEPENDENT_COMPARISON_DESIGN_PROTOCOL.md) — A/B/C 條件、隨機化、盲化限制與證據規則。
- [PILOT-10 評估者評分手冊](ACQJ_PILOT_10_EVALUATOR_SCORING_MANUAL.md) — CCU／MCU 單位化與編碼規則。
- [PILOT-10 開發案例盤點](ACQJ_PILOT_10_DEVELOPMENT_CASE_CANDIDATE_INVENTORY.md) — 案例來源、provenance 與金標準狀態。
- [PILOT-10 執行工具](tools/pilot10_run_harness.py) — 本機 A/B/C 執行工具。
- [PILOT-10 工具與案例完整文件地圖](../DOCUMENT_MAP.md) — 分類導覽；若錨點無法解析，請使用文件地圖頁面搜尋「PILOT-10」。

## 試點狀態分層

- **PILOT-01 至 PILOT-09：** 探索性試點與方法壓力測試；不等同正式 Benchmark，也不能推論模型母體能力。
- **PILOT-10 development set：** 用於檢查案例、評分手冊與 A/B/C 執行管線；曾暴露的案例不得重新命名後冒充封存集。
- **Formal benchmark：** 尚未建立。正式啟動仍需獨立金標準審查、評估者一致性與效度研究、資料分割／防洩漏、預註冊分析及足夠的跨模型／跨領域證據。

## 文件類型不可混淆

| 類型 | 作用 | 對模型是否可見 |
|---|---|---|
| Task Packet | 被測任務與共同執行邊界 | 是 |
| Scoring Key | 評估者預先定義的準則與金標準候選 | 否 |
| Prompt condition | A/B/C 組提示詞版本 | 對應組別可見 |
| Raw request/response | 實際執行原始請求與回應 | 執行後證據 |
| Manifest | 模型、版本、雜湊、隨機化、成本與狀態 | 執行後證據 |
| Coding sheet | 評估者對輸出逐項編碼 | 否 |
| Rehearsal / smoke report | 流程演練與管線診斷 | 不是正式評分 |

