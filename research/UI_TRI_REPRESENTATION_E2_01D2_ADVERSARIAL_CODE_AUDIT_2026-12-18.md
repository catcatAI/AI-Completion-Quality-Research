# E2-01d-2：TSR-F0 Parser／Renderer 對抗性程式碼審查

日期：2026-12-18  
類型：作者側第二輪靜態審查＋隔離重現  
狀態：Exploratory；發現多項需修正問題，尚未修補

## 1. 審查範圍與證據邊界

檢查來源：
- `experiments/tsr-grid-parser-pilot/tsr_grid.py`
- `experiments/tsr-grid-parser-pilot/test_tsr_grid.py`
- `experiments/tsr-grid-parser-pilot/README.md`
- `research/UI_TRI_REPRESENTATION_E2_01D_MINIMAL_PARSER_IMPLEMENTATION_2026-12-18.md`

本輪從 GitHub 讀取上述版本，將 Parser／Renderer 原始碼與 12 項測試複製到隔離 Python 執行環境。原有測試重跑結果為 **12/12 passed**；另執行針對性反例。這不是本機 repo 執行、不是第三方獨立審查，也不是跨模型盲測。OpenCode Bridge 的另一個唯讀審查 Session 確認預期本機路徑 `/home/cxuo/文件/GitHub/AI-Completion-Quality-Research` 不存在，因此沒有本機檔案或 Git 狀態可供核對。

證據分類：
- **隔離執行重現**：從遠端來源複製程式碼後，在臨時 Python 執行環境實際執行。
- **靜態程式碼判讀**：依程式流程推導，尚未逐項執行。
- **未驗證**：需要額外環境、資源上限或獨立評估才能判斷。

## 2. 已確認問題

### F01 — Renderer 可輸出 Parser 不接受的標籤字元

嚴重度：P1（格式正確性）

最小反例：
```python
rows = render(12, 5, [Rect(1, 1, 10, 3, "lower")])
parse("TSR-F0 width=12 height=5\\n" + "\\n".join(rows))
```

實際結果：Renderer 接受並輸出小寫字母；Parser 隨後以 unsupported character 拒絕。對 `A!B`、Unicode、含換行標籤及含框線符號的標籤，也觀察到 Parser 拒絕或將輸出拆成錯誤列／誤判為框線。

預期：Renderer 應拒絕不符合 TSR-F0 標籤語法的輸入，或明確定義並實作一致的正規化；任何成功輸出都應可被 Parser 接受。

修正方向：在 Renderer 入口驗證標籤型別、允許字元及單行限制；對標籤中的空格採明確編碼規則，並以 `parse(render(...))` 性質測試驗證。

證據：隔離執行重現。

### F02 — Parser 將多行標籤靜默壓成單行

嚴重度：P1（資訊完整性）

最小反例：在同一矩形內放置兩行文字 `FIRST` 與 `SECOND`。Parser 接受輸入並回傳 `label="FIRST SECOND"`。

實際結果：原始列分布／換行資訊消失，沒有錯誤或警告。

預期：若 TSR-F0 不支援多行標籤，應明確拒絕；若支援，資料結構應保留行邊界，不應壓成單一字串。

修正方向：先在格式契約中決定單行或多行語義。最小版本建議拒絕多個非空標籤列；若未來需要多行，改用明確的行陣列欄位。

證據：隔離執行重現。

### F03 — Renderer 允許巢狀矩形，但 Parser 明確拒絕

嚴重度：P1（Parser／Renderer 契約不一致）

最小反例：
```python
rows = render(16, 8, [
    Rect(1, 1, 14, 6, "OUTER"),
    Rect(4, 3, 8, 3, "INNER"),
])
parse("TSR-F0 width=16 height=8\\n" + "\\n".join(rows))
```

實際結果：Renderer 能生成巢狀框線；Parser 以 nested or overlapping 拒絕。現有巢狀框負向測試正是利用 Renderer 產生此輸入，故該測試可測到 Parser 的拒絕路徑，但同時暴露 Renderer 本身能輸出不符合格式契約的內容。

預期：Renderer 應拒絕巢狀／相交／重疊矩形，除非格式契約正式支援它們且 Parser 同步支援。

修正方向：Renderer 先做矩形幾何關係驗證，再配置格位；補上「Renderer 成功輸出必能被 Parser 接受」的往返測試。

證據：隔離執行重現。

### F04 — Renderer 未限制畫布最大尺寸

嚴重度：P2（資源耗盡風險）

程式在檢查矩形前，直接配置 `height × width` 的二維字元陣列。寬高只檢查大於零，沒有最大值或總格數上限。

預期：對超過規格上限的畫布，在配置記憶體前拒絕。

修正方向：在 TSR-F0 規約中明定最大寬、高與總格數，並在建立二維陣列前檢查乘積上限。不要用實際觸發 OOM 的方式測試；以邊界值與 mock／預檢測試驗證。

證據：靜態程式碼判讀；本輪沒有實際配置超大陣列。

### F05 — 空格與標籤空白的往返語義不完整

嚴重度：P2（資料正規化／可逆性）

Renderer 將標籤空格轉成底線；Parser 會把底線原樣保留，不會還原成空格。例：`HELLO WORLD` 經 Renderer 後再 Parser，得到 `HELLO_WORLD`。

README 已提到 underscore 是標籤空格標記，因此這不一定是程式錯誤，但目前沒有明確說明底線字元本身如何表示，也沒有宣稱或測試標籤往返保真。

修正方向：在格式契約中決定底線是「空格替代符」還是字面字元。若兩者都需要，必須有跳脫規則；否則將其標示為不可逆正規化，測試不得把它算作完整標籤往返。

證據：隔離執行重現。

## 3. 現有測試與文件稽核

1. 從遠端原始碼複製的 12 個測試方法，在隔離環境重跑 **12/12 passed**。
2. 負向測試多數使用 `assertRaisesRegex` 鎖定具體錯誤訊息，比只檢查「有例外」更可靠。
3. `test_reject_nested_frame` 以 Renderer 生成巢狀案例，雖可測 Parser 拒絕，但也應另設 Parser 專用原始字串 fixture，避免 Renderer 的行為與 Parser 的被測輸入來源耦合。
4. README 的 Evidence status 仍寫 10/10；E2-01d 報告頂部狀態也寫 10 項，正文則寫 12/12，並在修正紀錄中仍保留 10/10。這是文件版本漂移，應統一為 12 項測試、12/12 通過，並保留歷史勘誤說明。
5. 本輪只重跑了現有 12 項測試及針對性反例；沒有做隨機模糊測試、完整邊界矩陣、效能基準或第三方審查。

## 4. 尚待檢查的風險

- 多候選右下角與特殊交叉排列是否一律拒絕。
- 邊框相接、共角、共邊及緊鄰矩形的所有排列。
- 解析器對多個相互獨立矩形的順序與歧義處理。
- 非整數／錯誤型別的 Rect 欄位是否會造成未受控例外。
- 標頭極端數值、超長輸入及大量矩形的時間／記憶體行為。
- Renderer 在所有合法輸入下是否滿足輸出可被 Parser 接受。
- 空標籤、單字元標籤、標籤位於不同列、連續空格與底線字元的精確語義。

這些項目尚未全部執行，不能當作已發現的缺陷。

## 5. 本輪結論

目前可以確認：TSR-F0 的 12 項原有單元測試可在隔離環境重現通過；但 Parser／Renderer 契約仍存在可重現的不一致與靜默資訊損失。**因此不應把 E2-01d 標記為格式實作完成或往返保真已成立。**

建議下一步順序：

1. 先凍結標籤語義、單行限制、矩形相交規則與畫布上限。
2. 修正 F01–F04，並明確處理 F05 的可逆性聲明。
3. 新增 Parser 原始字串 fixtures、Renderer→Parser 性質測試及錯誤原因斷言。
4. 再做完整邊界測試與隨機／模糊測試。
5. 最後交由未參與實作的人或不同模型做真正獨立審查；本文件不取代該步驟。

