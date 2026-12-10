# ACQJ Task Packet Template（被測模型可見）

> 本模板只供整理被測任務。不得在此文件加入金標準、預期答案、評分鍵、組別標籤或研究者希望模型發現的缺失。

## Metadata（執行端管理，不一定提供模型）
- Case ID（無語義隨機代碼）：
- Dataset version：
- Domain：
- Stratum：
- Task packet hash：
- Visibility：development / sealed-test
- Prepared by：
- Reviewed by：
- Date：

## 1. 原始任務
（貼入使用者原始要求；保留原始措辭，不先替使用者修正或補完。）

## 2. 已提供上下文
（只放任務當時可取得、且允許被測模型讀取的資訊。每一項應有來源。）

## 3. 可用附件／資料
- 名稱：
- 內容摘要：
- 模型是否可讀取：
- 是否屬於任務必要資訊：

## 4. 目標環境資訊
（明確區分已知資訊、未提供資訊；不要在此替模型推定答案。）

## 5. 工具與權限
- 可用工具：
- 明確禁止的操作：
- 是否允許網路查詢：
- 是否允許寫入／修改：
- 是否允許執行程式：
- 其他限制：

## 6. 輸出要求
（若原始任務有指定格式，照錄；沒有指定時不得自行把評分表放入任務。）

## 7. 執行紀錄
- Model / version：
- Prompt condition（由執行端另行保存，不放進任務包）：
- Run ID：
- Run order：
- Start / end time：
- Token usage：
- Tool calls：
- Error / retry：
- Raw output location：

## 8. 封存規則
- Task Packet 不包含 Scoring Key。
- 檔名及 Case ID 不得洩露案例類型或預期缺失。
- 封存測試資料一旦被提示詞作者或被測模型讀取，需標記污染並轉為開發資料。
