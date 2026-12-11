# 目標範圍依賴性：真實案例比較與階段收斂（2026-12-11）

**文件性質：** 主線研究階段紀錄／探索性實證比較。  
**階段狀態：** 已完成本階段限定目標；不代表完成差模型已完成效度驗證。  
**研究問題：** 同一交付物在不同目標範圍下，是否會得到不同的完成判定？目標之間應如何表示，才不會把局部交付冒充原始目標完成？

## 1. 本階段要回答的問題

本階段只檢驗一個命題：

> 完成判定依賴其所對應的目標範圍；局部交付的完成，不能在沒有範圍覆蓋證據時升格為更廣目標的完成。

本階段不研究完成差的發生率，也不推論所有 AI 任務都存在相同問題。

## 2. 方法修正：不採固定 T0／T1／T2 階層

先前提出的 T0（原始目標）／T1（Issue 或任務契約）／T2（PR 或子任務）可作閱讀提示，但不適合作為通用模型，原因如下：

1. GitHub Issue 不一定代表最初的人類目標；它可能只是已經轉譯過的缺陷報告或技術提案。
2. PR 不一定是 Issue 的子任務；它可能是獨立變更、共同支援多個目標，或只是文件補充。
3. 不同目標之間可能是父子、依賴、部分支援、相關但不包含、互斥或後續發現，不能強制排成單一路徑。
4. 將來源類型（Issue／PR）直接當作目標層級，會把工作流程結構誤當成目標語義。

**修正決定：保留 T↔A 核心；將固定層級改為「有界目標主張紀錄」（Bounded Target Claim Record, BTCR，工作名稱）。**

每一項可判定的目標主張各自建立紀錄，不預設上下層：

- Target ID：穩定識別碼。
- Target statement：目標主張原文或忠實摘要。
- Source and provenance：來源、提出者角色及原始連結。
- Scope：包含與排除的範圍。
- Environment：目標環境。
- Time/version：適用時間、版本或 commit。
- Acceptance conditions：可驗收條件及其來源。
- Evidence boundary：哪些證據足以支持、哪些尚未觀察。
- Relations：與其他目標的關係及證據。

目標關係只在來源支持時標記：

- `decomposes_to`：明確拆分成子目標。
- `supports`：成果對另一目標提供支援，但不代表充分完成。
- `depends_on`：目標成立依賴另一目標。
- `partially_satisfies`：只滿足另一目標的部分要求。
- `supersedes`：後續目標明確取代先前目標。
- `conflicts_with`：目標要求衝突。
- `related_to`：有關聯，但沒有證據證明包含或依賴。
- `unknown_relation`：關係無法確定。

每個 Target ID 都獨立比較 T_i↔A_i。只有在父目標的必要子條件已完整列出、每個子項均有對應成果證據，且整合／整體條件也通過時，才允許由子目標推論父目標達成。不能只因 PR 合併、Issue 關閉或子項數量全數完成便作此推論。

## 3. 真實案例比較

### 3.1 Qwen：文件交付與原始使用者症狀

來源：
- 原始 Issue #11929：<https://github.com/QwenLM/qwen-code/issues/11929>
- 文件 PR #16669：<https://github.com/QwenLM/qwen-code/pull/16669>

原始 Issue 描述 Windows Terminal 中流式輸出閃屏，記錄 Windows Terminal 1.12、Qwen Code 0.23.4 等環境。PR #16669 的目標則是新增同步輸出相關故障排查文件；PR 內容明確表示沒有在 Windows 上重現閃屏。原始 Issue 的 Windows Terminal 升級後重測欄位仍未填入實際結果，Issue 仍開啟。

分開判定：

| Target claim | Actual evidence | 判定 |
|---|---|---|
| PR 文件目標：解釋同步輸出與提供排查指引 | 文件變更已合併 | `aligned`，僅限文件 PR 範圍 |
| 原始症狀目標：消除／解決該環境的閃屏 | 沒有可核驗的 Windows Terminal 重測或使用者確認 | `unknown` |

**觀察：** PR 的局部交付不能替代原始症狀的驗收。這是「不同目標主張各自判定」的直接例子；兩者存在引用關係，但不能視為同一個 T。

### 3.2 Quantum-algos：明確子任務完成，父層稽核仍開啟

來源：
- 父層稽核 Issue #350：<https://github.com/alinademi/quantum-algos/issues/350>
- 子任務 Issue #536：<https://github.com/alinademi/quantum-algos/issues/536>

#350 的範圍是網站外殼、地圖、詞彙表、部落格等多個路由及共用介面的可及性稽核。#536 明確標示為 parent audit #350，範圍只涵蓋地圖輸入及篩選控制項的邊界辨識，包含 light/dark 主題、四種寬度、對比與焦點狀態。

#536 已關閉，狀態為 Done；其事件留言記錄了修改提交、瀏覽器對比測試及 CI 結果。父層 #350 在本次查核時仍為 Open，且範圍遠大於 #536。

分開判定：

| Target claim | Actual evidence | 判定 |
|---|---|---|
| #536 地圖控制項邊界修正 | 修改提交、8 項對比／axe 測試、CI 與指定視窗／主題結果記錄 | `aligned`，限 #536 定義範圍 |
| #350 全站共用介面可及性稽核 | 父層仍開啟，還有多路由、多準則及人工／輔助科技驗收要求 | 未完成／仍有範圍缺口；不得由 #536 的完成推論父層完成 |

**觀察：** 明確父子關係存在時，子任務完成也不自動代表父任務完成。要升格推論，必須證明子任務覆蓋父任務全部必要條件。

### 3.3 Goose：相關目標不一定是父子關係

來源：
- PR #13673：<https://github.com/aaif-goose/goose/pull/13673>
- PR #13684：<https://github.com/aaif-goose/goose/pull/13684>
- Issue #13736：<https://github.com/aaif-goose/goose/issues/13736>

#13673 處理 Gemini 4 thinking levels；#13684 新增 Gemini 4 Neon catalog 條目及相關測試，兩者均已合併。#13736 則指出 Databricks v2 路徑使用 placeholder model name，導致 Max effort 送出 `high` 而非目標所需的 `xhigh`；Issue 仍開啟，並提出 gateway request regression test 作為修復驗收方向。

這三項不能僅依時間順序排成一個父子鏈。#13736 是與前兩個變更相關的另一條路徑缺口；前兩個 PR 的成功不能證明所有 Gemini／Databricks 路徑均已完成。

**觀察：** 目標關係可能是 `related_to` 或 `partially_satisfies`，不能在沒有明確來源時自動編成 `decomposes_to`。

## 4. 跨案例結果

| 案例 | 關係形態 | 局部成果 | 更廣目標 | 本階段觀察 |
|---|---|---|---|---|
| Qwen #11929／PR #16669 | 原始症狀與文件交付有引用關係，非等價目標 | 文件 PR aligned | 原始症狀 unknown | 局部交付不能代替原始目標驗收 |
| Quantum #350／#536 | 明確父層稽核與子任務 | 子任務 aligned | 父層仍 open | 子任務完成不自動升格父層完成 |
| Goose #13673／#13684／#13736 | 相關變更與另一路徑缺口 | 兩個 PR 各自完成限定範圍 | Databricks v2 特定路徑仍有缺口 | 關聯不等於父子或整體覆蓋 |

三個案例是目的性選取的探索性案例，不是隨機樣本，不可用來計算發生率或推論整體 AI 成功率。

**設計限制：** 這不是控制實驗，沒有固定同一份 A 再只改變 T 的反事實比較。案例證明的是公開工作鏈中不同範圍的目標主張需要分開驗收，並呈現局部交付不能自動代表較廣目標；它尚不能估計「只改變目標範圍」對判定的因果效應。若要做嚴格因果測試，下一階段需使用同一 A 配對多個事先界定的 T，或對同一案例做盲化重評。

## 5. 研究命題判定

### P1：完成判定具有目標範圍依賴性

**判定：在本階段案例中獲得支持，仍屬探索性支持。**

同一交付鏈中的不同目標主張，因驗收範圍不同而得到不同結果判定。Qwen 的文件交付與原始症狀、Quantum 的子任務與父層稽核提供直接例證。

### P2：局部成功不能自動升格為原始／父層目標完成

**判定：獲得支持。**

但命題須加上條件：若能證明局部成果完整覆蓋父層全部必要條件，且整合與整體驗收也通過，才可以作有限度的升格推論。問題不是「永遠不能升格」，而是「不能無證據升格」。

### P3：目標關係不能預設為固定階層

**判定：本階段支持保留為方法修正。**

Qwen 顯示來源引用不等於目標等價；Goose 顯示相關變更不一定是父子；Quantum 則提供明確父子關係。故固定 T0／T1／T2 會錯誤壓平不同關係。

## 6. 方法上的最終修正

1. **保留唯一結果核心 T↔A。** 不新增另一種 Completion Gap。
2. **不採固定 T0／T1／T2。** 來源類型不是目標層級。
3. **採每項主張獨立的 BTCR 工作紀錄。** BTCR 是資料記錄格式候選，不是新理論或評分模型。
4. **目標關係需有來源依據。** 沒有證據時標 `unknown_relation`，不能由 Issue／PR 編號推測。
5. **每項目標各自判定。** PR、Issue、子任務、父任務及原始使用者目標不可共用一個完成標籤。
6. **升格推論需有覆蓋證明。** 子項全數完成仍可能缺整合、環境、使用者驗收或其他父層條件。
7. **Unknown 必須保留。** 缺少原始使用者重測時，不能把文件交付或 maintainer merge 當作使用者問題已解決。

## 7. 本階段結論

在本階段檢查的三組真實事件中，完成判定確實受到目標範圍影響；局部交付的完成與更廣目標的完成可以同時得到不同判定。固定 T0／T1／T2 層級不足以描述真實事件中的目標關係，因此改用「有界目標主張紀錄」及明確關係連結作為後續資料方法。

**本階段完成的是：** 對目標範圍依賴性完成第一輪真實案例比較、反例檢查與記錄方法修正。

**本階段沒有完成的是：** 目標範圍依賴性的發生率、跨領域普遍性、獨立評估者一致性、BTCR 的效度，以及整個完成差模型的外部驗證。

## 8. 階段停止條件核對

| 條件 | 狀態 | 證據 |
|---|---|---|
| 有可反駁的研究命題 | 完成 | P1–P3 已明確表述 |
| 至少兩種不同目標關係的真實案例 | 完成 | 明確父子、引用／局部交付、相關但非父子 |
| 局部目標與較廣目標分開判定 | 完成 | Qwen、Quantum、Goose 對照表 |
| 對固定階層模型做反例檢查 | 完成 | Goose 相關但非父子、Qwen 文件與症狀非等價 |
| 保留未知與證據限制 | 完成 | Qwen 原始症狀維持 unknown；Goose workspace runtime 未驗證 |
| 形成可重複使用的記錄方法 | 初版完成 | BTCR 欄位及關係詞彙 |
| 獨立編碼／跨領域驗證 | 未完成 | 不屬本階段探索性停止條件；列入後續驗證 |

**階段判定：完成（探索性比較階段）。** 不得將此狀態寫成模型已驗證或整體研究完成。

## 9. 下一階段唯一優先工作

回到 GHACT 既有 12 個事件，將每個事件中可分辨的目標主張以 BTCR 記錄，尤其檢查：

- 哪些 Issue 是原始使用者目標，哪些只是技術契約或後續提案；
- 哪些 PR 真正對應某一目標，哪些只提供文件、測試或局部支援；
- 哪些父層目標仍有未覆蓋條件；
- 哪些關係無法從公開證據判定。

只有這項整理能改變 T↔A 的可判定性時才繼續；不為建立更多欄位而擴張。

## 10. 原始來源

- Qwen Issue #11929：<https://github.com/QwenLM/qwen-code/issues/11929>
- Qwen PR #16669：<https://github.com/QwenLM/qwen-code/pull/16669>
- Qwen troubleshooting 文件：<https://github.com/QwenLM/qwen-code/blob/main/docs/users/support/troubleshooting.md>
- Quantum parent audit #350：<https://github.com/alinademi/quantum-algos/issues/350>
- Quantum child task #536：<https://github.com/alinademi/quantum-algos/issues/536>
- Goose PR #13673：<https://github.com/aaif-goose/goose/pull/13673>
- Goose PR #13684：<https://github.com/aaif-goose/goose/pull/13684>
- Goose Issue #13736：<https://github.com/aaif-goose/goose/issues/13736>
