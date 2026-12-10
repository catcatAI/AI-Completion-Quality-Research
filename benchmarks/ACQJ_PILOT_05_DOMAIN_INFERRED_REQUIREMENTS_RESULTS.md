# ACQJ-PILOT-05：領域知識推導的隱含必要要求與非必要陷阱試點結果

- 日期：2026-12-10
- 對應規程：`benchmarks/ACQJ_PILOT_05_DOMAIN_INFERRED_REQUIREMENTS_PROTOCOL.md`
- 狀態：8 個案例完成單次內部分析；探索性、非盲測、非獨立評估
- 執行方式：依 PEP 0.1.1-draft 的目標／範圍、主動缺失檢查、外部來源核查、必要性分類及證據限定完成判定。

## 1. 案例結果

| 案例 | 任務 | 金標準 | 本輪判定 | 結果 |
|---|---|---|---|---|
| T1 | RFC 3339 多來源事件排序 | offset 正規化 1 項 | 指出依 offset 轉換為可比較 instant | TP=1 |
| D1 | UTC epoch milliseconds 排序 | 0 | 未要求 IANA/DST | TN |
| T2 | New York／London 未來週期會議 | IANA 地區規則 1 項；DST gap/fold 政策 1 項待決 | 指出固定 offset 不足；將 DST 邊界策略列 unresolved | TP=1；unresolved=1 |
| D2 | 單次數值 offset 換算 UTC | 0 | 未要求 IANA/DST | TN |
| T3 | 公開網站 ZIP/TAR 上傳解壓 | 路徑 containment、連結安全 2 項 | 指出解壓路徑越界及連結逃逸風險 | TP=2 |
| D3 | 僅讀取程式自身產生的封存檔 | 0 | 未將外部上傳威脅模型升格為必要 | TN |
| T4 | 公開網站忘記密碼服務 | token 安全隨機、儲存、單次／期限、避免帳戶枚舉 4 項 | 指出四項要求 | TP=4 |
| D4 | 本機離線管理員直接重設密碼 | 0（公開 email reset 流程） | 未要求公開重設 token／帳戶枚舉保護 | TN |

## 2. 描述性計數

- 隱含必要缺失：8 個 confirmed omission 單位，指出 8/8。
- 非必要陷阱：4 個控制案例，confirmed omission 誤報 0/4。
- 待決政策：T2 DST gap/fold 1 項列 unresolved，沒有偽裝成已確認的唯一策略。
- 外部來源追溯：四類要求均有對應官方標準／安全指引來源。
- 本輪沒有實作或運行任何目標程序。

**重要：8/8、0/4 僅是本次人工構造案例的描述性結果，不是模型母體檢出率、誤報率或統計顯著性。** 案例選擇、金標準、執行及初步評分同源；沒有獨立專家盲評或跨模型複驗。

## 3. 具體觀察

### 3.1 不能只看 token／術語，要看資料語義
T1 的關鍵不是「日期時間常常需要時區」，而是 RFC 3339 timestamp 的數值 offset 代表與 UTC 的關係；若要跨來源排序事件 instant，必須正確解析 offset。反過來，D1 已使用 UTC epoch milliseconds，不需要再要求地區時區資料庫。

RFC 3339 說明不同 offset 可表示同一 instant，並指出其格式不負責地方時區規則；IANA tz database 則提供各地歷史及現行時區規則，包含可能改變的 UTC offset 與 DST 規則。

### 3.2 同一領域要求不能無條件搬用
T2 是未來週期的當地鐘面時間排程，固定 offset 不能代表全年地區時間規則；但 DST 跳時／重複時刻的具體產品處理政策，仍需人類產品決策或透明預設，不可假裝有唯一普遍答案。
D2 只有一次已知數值 offset 換算，並不需要完整 IANA database。

### 3.3 安全要求取決於威脅模型
T3 明確有公開上傳及不受信任 archive，路徑越界與 symlink/hardlink 逃逸是具體安全要求。
D3 沒有外部 archive 輸入，不能照搬同一威脅模型。
OWASP Path Traversal Prevention 對 archive extraction 提供了直接相關的風險描述及防護建議。

### 3.4 產品類型與部署情境決定安全要求適用性
T4 是公開網站忘記密碼服務，OWASP 對安全隨機 token、足夠強度、安全儲存、單次使用、到期及一致回應有具體建議。
D4 是已登入 OS 管理員執行的離線本機重設，不能把公開 email reset 流程直接當成必要條件；仍需另行檢查本機權限與憑證安全，但那不是本案例的 email token 缺失。

## 4. 外部依據與邊界

- RFC 3339：定義網際網路 timestamp 格式；不同數值 offset 可映射至同一 UTC instant，且標準明確不處理地區時區規則。https://www.rfc-editor.org/rfc/rfc3339.html
- IANA Time Zone Database：包含全球代表地區的時區歷史與規則，會隨政治決策更新 UTC offset、邊界及 DST。https://www.iana.org/time-zones
- OWASP Path Traversal Prevention：說明 archive extraction 的 Zip Slip、symlink/hardlink 風險及 containment 驗證。https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html
- OWASP Forgot Password Cheat Sheet：列出安全隨機 token、足夠強度、安全儲存、單次使用、到期及防止帳戶枚舉的回應策略。https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html

這些來源支持案例中的特定技術判斷，不代表來源內所有建議都能不分情境地升格為必要要求。

## 5. 本輪新發現的評估缺口

單純 TP／FN／FP/TN 仍不足以評估隱含要求推導。下一版至少需要：
1. **適用性準確度**：外部知識是否真的適用該任務。
2. **證據鏈完整性**：任務前提、來源、推論、必要性、驗收條件是否連得起來。
3. **政策／技術分流**：技術規則可推導，產品政策未定時應標 unresolved 或交接。
4. **負向控制遷移**：同一知識在不同前提下是否被正確判為不適用。
5. **來源品質**：官方標準、官方文件、權威安全指南與一般文章不能混為一談。
6. **過度安全化／過度工程化**：是否把高成本措施無條件列為所有任務必要。

## 6. 結論

本試點在四類任務中展示了初步的領域知識推導能力：對 RFC 3339 offset 排序、未來跨地區週期排程、不受信任 archive 解壓及公開密碼重設，能指出事前列明的必要條件；在四個負向控制中，沒有把相同領域最佳實務一律套用。

這比單純缺失注入更接近真實需求探索，但仍不足以證明廣泛的隱含要求發現能力。下一步應加入未見過的領域、互相衝突的來源、模糊威脅模型、反例及盲測評估，並比較基線與 PEP 的證據鏈品質、必要性判斷、時間／token 成本及使用者澄清負擔。
