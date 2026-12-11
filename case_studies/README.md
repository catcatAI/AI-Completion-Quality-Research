# 案例與資料導覽

本目錄放置案例索引、事件登錄表、任務樣本及資料模板。請區分來源材料、整理後案例、模型輸出與評分結果；它們不是可互換的資料類型。

| 文件 | 副類 | 用途 |
|---|---|---|
| [案例總登錄表](CASE_REGISTER.md) | 案例索引 | 跨研究案例入口 |
| [R0 原始意圖事件登錄表](R0_INTENT_EVENT_REGISTER.md) | 意圖事件 | 研究者原始表述、後續修訂與助手推論追溯 |
| [CIGH 事件登錄表](CIGH_EVENT_REGISTER.md) | 縱向事件 | 研究者意圖與交付差距 |
| [CCDR 任務樣本登錄表](CCDR_TASK_SAMPLE_REGISTER.md) | 任務樣本 | ComplexBench 等任務抽樣 |
| [GHACT 事件登錄表](GHACT_EVENT_REGISTER.md) | 協作事件 | GitHub 人類／AI 協作事件 |
| [GHACT episode 與有界目標交叉表](GHACT_EPISODE_AND_TARGET_CROSSWALK_2026-12-11.md) | 目標交叉表 | 12 event rows 去重為 14 個有界 T claims；含 A 證據與判定邊界 |
| [CCET 要求級事件登錄表模板](CCET_REQUIREMENT_EVENT_REGISTER_TEMPLATE.md) | 資料模板 | 未知缺失試驗的要求級紀錄 |

## 資料使用提醒

- 登錄表的存在不代表所有欄位已填寫或資料已核驗。
- 摘要、助手推論、研究者原始文字及外部來源必須區分。
- 由人工構造或曾暴露於提示詞開發的案例，只能按其來源與用途標示，不得冒充封存盲測資料。
- PILOT-10 Task Packet 與 Scoring Key 分開存放；被測模型不得取得評估者專用 Scoring Key。

目前 PILOT-10 任務材料見 [開發集索引](../benchmarks/development/pilot10/README.md)。
