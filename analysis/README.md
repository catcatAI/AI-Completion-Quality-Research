# ComplexBench 結構依賴稽核：重現程序

## 目的

以可重跑程式重新檢查 ComplexBench 英文資料集的任務數、評分問題數、依賴引用、自我依賴及傳遞依賴閉包。這是資料結構稽核，不是模型表現測試，也不直接評估任務難度。

## 固定來源

- Repository: https://github.com/thu-coai/ComplexBench
- File: `data/data_final.json`
- Expected Git blob SHA: `fc1ffa9a4affcfa67603a003c75ba77e2ac6a404`
- Reported source size: 6,743,190 bytes
- The script can verify the Git blob SHA before reporting results.

取得資料：

```bash
mkdir -p data
curl -L https://raw.githubusercontent.com/thu-coai/ComplexBench/main/data/data_final.json \
  -o data/data_final.json
```

## 執行環境

- Node.js 18+
- 不需要第三方套件

執行：

```bash
node analysis/complexbench_dep_audit.mjs data/data_final.json \
  --expected-blob-sha fc1ffa9a4affcfa67603a003c75ba77e2ac6a404 \
  > complexbench_audit_report.json
```

若來源 blob SHA 不符，程式會停止並回報 mismatch，不會把不同版本的資料靜默混用。

## 稽核定義

- **depRefs：** 所有 scoring question 的 dep 陣列元素總數。
- **selfLoops：** 某 scoring question 將自身 point_id 列為依賴。
- **invalidRefs：** dep 指向非整數、負值或超出該 task scoring question 範圍。
- **transitiveMissingEdges：** 依 dep 圖向上遍歷得到的祖先中，未直接列於該題 dep 清單的數量。遍歷時忽略 self-loop；self-loop 另行報告。
- **closureAnomalyNodes：** 至少存在一條缺漏祖先或多餘 declared edge 的 scoring question 節點。

此程式只檢查結構上的閉包一致性。它不能判定每條依賴在語義上是否合理，也不能自動判斷 self-loop 原本應該替換成哪條邊。這些仍需回到原始指令、論文定義與人工覆核。

## 本次獨立重算結果

以指定 Git blob SHA 的官方英文資料檔在執行環境中重新解析，結果如下：

| 項目 | 結果 |
|---|---:|
| Tasks | 1,150 |
| Scoring questions | 5,297 |
| Dep references | 2,915 |
| Questions with at least one dep | 2,129 |
| Rule = null | 4,362 |
| Invalid references | 0 |
| Self-loops | 4 |
| Missing transitive ancestor references | 1 |
| Closure anomaly nodes | 1 |

Self-loop：
- Task 182, point 3
- Task 412, points 4 and 5
- Task 686, point 1

唯一傳遞祖先缺漏：
- Task 69, point 1 declares dep [4]
- Task 69, point 4 declares dep [0]
- Therefore point 1's ancestor set includes [4, 0], but its declared dep list omits 0.

上述重算與研究紀錄中先前記載的 1,150 tasks、5,297 questions、2,915 dep refs、4 self-loops 及 1 個傳遞祖先缺漏一致。這次是助手在工具執行環境中對官方資料快照重新解析；尚未由使用者本機執行此腳本，也尚未由第二位研究者獨立重跑。

## 限制

1. 結構閉包檢查不等於語義正確性檢查。
2. dep 欄位的完整性判定依賴論文對 Dep(q) 的定義；不能只憑程式結果推斷資料標註錯誤。
3. 4 條 self-loop 是異常標註候選，需逐題人工確認真正前置條件。
4. 論文報告 5,306 scoring questions，而此英文資料快照解析為 5,297；差 9 題的原因仍未查明。
5. 此報告不包含任何模型輸出或完成率估計。

## 後續驗收

- [ ] 研究者在本機依指令執行，保存完整 JSON 報告。
- [ ] 核對輸出 Git blob SHA 與本文件固定版本。
- [ ] 第二位研究者獨立執行並比較結果。
- [ ] 對 Task 69 與 4 條 self-loop 原始任務進行語義覆核。
- [ ] 查明論文 5,306 與資料快照 5,297 的差異來源。


## 追加核對：論文 5,306 與資料快照 5,297 的差異

論文 Table 2／正文報告 1,150 instructions、5,306 scoring questions；官方英文資料快照 `data/data_final.json` 依 `scoring_questions` 實際計數為 5,297，差 9 題。不能直接歸因於英文翻譯遺失。

以論文 Table 2 的八類別任務數及每任務平均 #Ques（兩位小數）計算加權總數：

```text
475×4.09 + 70×4.83 + 170×6.24 + 80×2.91
+ 224×4.40 + 46×5.76 + 30×4.37 + 55×6.18
= 5,296.01
```

若八個類別平均值均為四捨五入至小數點後兩位，單純由四捨五入造成的總數最大偏差小於 `0.005 × 1,150 = 5.75`，因此這些類別平均值所容許的總數上限小於 5,301.76；無法解釋正文的 5,306。另一方面，正文整體平均 #Ques = 4.61，因只保留兩位小數，單獨看仍可能對應 5,297 或 5,306，不能用整體平均解決差異。

**目前判讀：** 英文資料快照的 5,297 與類別平均值加權結果 5,296.01 接近；論文正文 5,306 與類別平均值的算術關係不一致。這是可確認的報告／資料統計差異，但尚不能確定哪一項是作者原始統計錯誤、版本差異或其他原因。需取得作者原始標註資料、資料生成版本或作者澄清，才能定案。


## 補充結構檢查：欄位型別、point_id 對應與循環（獨立解析）

另以工具執行環境對同一官方英文資料快照進行一次補充解析，檢查 1,150 個任務內的所有 scoring question：
- 缺少／非陣列／null 的 `dep` 欄位：0。
- 非整數、超出範圍、重複或與陣列索引不一致的 `point_id`：0。
- 排除已另行記錄的 self-loop 後，多節點依賴循環任務：0。

這項補充解析確認目前資料快照符合稽核程式所採用的陣列索引假設，且沒有發現其他循環結構。**它是獨立的一次性解析，尚未整合進 `complexbench_dep_audit.mjs` 的輸出，也尚未由使用者本機或第二研究者重跑。** 因此不能宣稱重現程式本身已檢查或輸出上述欄位。
