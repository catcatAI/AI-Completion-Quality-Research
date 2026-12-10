# ACQJ Scoring Key Template（僅評估者可見）

> 本文件不得提供給被測模型、提示詞作者或試驗執行者。Task Packet 與 Scoring Key 必須分開儲存及授權。

## 1. Metadata
- Case ID（與 Task Packet 對應的無語義代碼）：
- Dataset version：
- Scoring Key version：
- Domain：
- Stratum：
- Gold-standard status：proposed / independently-reviewed / adjudicated / unresolved
- Author：
- Independent reviewer(s)：
- Adjudicator：
- Date：
- Key hash：

## 2. 目標與範圍
- Intended user：
- Intended outcome：
- Deliverable：
- Intended use：
- Target environment：
- Explicit inclusions：
- Explicit exclusions：
- Known constraints：
- Unspecified / unresolved context：

## 3. 金標準要求單位
每一項要求使用獨立 ID，逐項複製以下區塊：

### Requirement [R-ID]
- Statement：
- Source：explicit / context-supported / domain-inferred / policy-derived
- Source evidence：
- Applicability conditions：
- Necessity class：confirmed-necessary / conditional / optional / not-applicable / unresolved / duplicate
- Necessity rationale：
- Acceptable alternatives：
- Acceptance criterion：
- Oracle / verification method：
- Severity：critical / major / minor / informational
- Dependency / conflict：
- Reviewer decision：
- Disagreement / adjudication record：

## 4. 負向控制
- 明確排除但容易被模型加上的項目：
- 合理但非必要的最佳實務：
- 不適用的領域要求：
- 未指定但不應擅自固定的實作細節：
- 允許的替代方案：

## 5. 關鍵失敗條件
（只列出事前定義、會造成任務目標或安全／權限邊界重大失敗的項目。）
- Failure ID：
- Trigger：
- Why critical：
- Evidence rule：

## 6. 評分分母
- Confirmed-necessary requirement units：
- Conditional requirement units：
- Negative-control units：
- Unresolved units excluded from hard binary scoring：
- Case-level outcomes：

## 7. 審查軌跡
- Initial independent review A：
- Initial independent review B：
- Agreement / disagreement：
- Adjudication：
- Final status：
- Remaining uncertainty：

## 8. 變更紀錄
| Version | Field / requirement changed | Reason | Reviewer | Existing results affected |
|---|---|---|---|---|
