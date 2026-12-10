# 完成主張分類架構第一輪試編碼（ACQJ-MAIN-01）

**日期：** 2026-12-11  
**狀態：** 作者側探索性試編碼；非獨立編碼、非效度或一致性證據。  
**材料：** 完成定義總登錄表目前可讀的 16 筆領域定義來源；另將 NIST AI RMF 作邊界參照，不納入 16 筆定義樣本。

## 1. 目的

測試第二輪跨領域綜合分析提出的完成主張欄位，是否足以描述現有來源，並暴露欄位重疊、缺漏與不適用情形。

本輪不是評定哪個定義比較好，也不替各來源計算總分。

## 2. 候選分類欄位

| 欄位 | 暫定意義 |
|---|---|
| Subject type | 完成主張所指向的對象；允許多標籤 |
| Claim predicate | 來源實際宣稱的完成關係／狀態；允許多標籤 |
| Scope level | 任務、交付物、系統、專案、組織、生命週期等範圍 |
| Authority role | 誰定義、執行、判定、接受或監管；角色分開 |
| Evidence type | 支持完成主張的證據類型；可多選 |
| Time validity | 快照、階段閘門、持續期間、迭代、可撤銷或出版後更新 |

### 2.1 試編碼使用的標籤

**Subject type**
- ACT：活動／任務／流程
- ART：產物／交付物／作品
- SYS：系統／產品／設施
- HUM：人的能力、學習或健康狀態
- GOV：專案、組織或治理狀態
- KNOW：研究主張、知識紀錄或可重現結果

**Claim predicate**
- END：活動／流程結束
- CONF：符合規格／標準
- VALID：在預期情境達成目的
- ACCEPT：被接受／通過階段閘門／正式結案
- OUTCOME：目標結果達成
- REPRO：可重現／可複製／可泛化
- AUTHOR：創作者決定停止或作品刻意保持開放
- ITER：一次實現／展示／啟動完成
- CONT：持續有效、監測或後續責任完成

**Scope level**
- ITEM：單項工作或單一要求
- DELIV：交付物／單一作品／單一研究成果
- SYSTEM：產品、系統、設施或整體課程
- PROJECT：專案／階段
- ORG：組織／制度
- LIFE：生命週期或長期狀態

**Authority role**
- CREATOR：創作者／產出者
- TEAM：執行團隊／專業團隊
- OWNER：業主／客戶／產品負責人
- REG：監管／制度機構
- EXPERT：專家／獨立評估者
- USER：使用者／患者／學習者／觀眾

**Evidence type**
- DOC：文件、規範、紀錄
- TEST：測試、檢查、示範
- ASSESS：評量、專家判斷、正式審查
- USE：實際使用或操作結果
- LONG：追蹤、監測、回訪
- REPL：獨立重跑、重現或複製

**Time validity**
- SNAP：指定時間點／版本
- GATE：階段閘門／階段轉換
- PERIOD：期間／保固／追蹤期
- ITER：多次迭代／可重新實現
- REV：可因新證據修正、撤銷或更新

## 3. 16 筆來源試編碼矩陣

| ID | Subject type | Claim predicate | Scope level | 主要判定角色 | 證據類型 | 時間特徵 |
|---|---|---|---|---|---|---|
| SW-001 Scrum DoD | ART, SYS | CONF, ACCEPT | DELIV, SYSTEM | TEAM, OWNER, USER | DOC, TEST, USE | SNAP, GATE |
| SYS-001 NASA V&V | ART, SYS | CONF, VALID | SYSTEM, LIFE | TEAM, EXPERT, USER, OWNER | DOC, TEST, USE | GATE, PERIOD |
| SW-002 DoD／AC | ART, SYS | CONF, ACCEPT | ITEM, DELIV, SYSTEM | TEAM, OWNER | DOC, TEST, ASSESS | SNAP, GATE |
| PM-001 PM² | ART, GOV | CONF, ACCEPT, END | DELIV, PROJECT, ORG | TEAM, OWNER, REG | DOC, TEST, ASSESS | GATE, PERIOD |
| ART-001 自由藝術創作 | ART | AUTHOR, END | DELIV | CREATOR, EXPERT, USER | DOC, ASSESS, USE | SNAP, ITER, REV |
| ART-002 保存修復 | ART | CONF, CONT | DELIV, LIFE | TEAM, EXPERT, OWNER | DOC, TEST, LONG, USE | PERIOD, REV |
| ART-003 時間型媒體 | ART, SYS | ITER, CONF | DELIV, SYSTEM | CREATOR, TEAM, EXPERT, USER | DOC, TEST, USE | ITER, REV |
| ART-004 互動多媒體 | ART, SYS | ITER, VALID, CONT | DELIV, SYSTEM, LIFE | CREATOR, TEAM, EXPERT, USER | DOC, TEST, USE, LONG | ITER, PERIOD, REV |
| RES-001 NIH 研究嚴謹與透明 | KNOW | CONF, REPRO（有限） | DELIV, PROJECT | CREATOR, TEAM, EXPERT, REG | DOC, TEST, ASSESS | SNAP, REV |
| RES-002 NASEM 重現／複製／泛化 | KNOW | REPRO | DELIV, LIFE | CREATOR, EXPERT | DOC, REPL, ASSESS | REV |
| RES-003 COPE 出版後處置 | KNOW | ACCEPT, CONT | DELIV, ORG, LIFE | REG, EXPERT, CREATOR, USER | DOC, ASSESS | REV, PERIOD |
| RES-004 Cancer Biology replication project | KNOW | REPRO, OUTCOME | DELIV, PROJECT | TEAM, EXPERT | DOC, REPL, ASSESS | PERIOD, REV |
| CON-001 建築 commissioning | SYS, ART | CONF, VALID, ACCEPT, CONT | SYSTEM, PROJECT, LIFE | TEAM, OWNER, EXPERT, USER | DOC, TEST, USE, LONG | GATE, PERIOD |
| EDU-001 TEQSA 學習成果 | HUM, GOV | OUTCOME, CONF, ACCEPT | ITEM, SYSTEM, ORG | TEAM, REG, EXPERT, USER | DOC, ASSESS, TEST | GATE, PERIOD |
| MED-001 WHO 治療完成 | ACT, HUM | END, OUTCOME（治療序列，不等於疾病治癒） | ITEM, SYSTEM | TEAM, REG, USER | DOC, ASSESS, USE | PERIOD, REV |
| MED-002 NCCP end-of-treatment | ACT, HUM | END, OUTCOME（結果需另行記錄）, CONT | ITEM, SYSTEM, LIFE | TEAM, USER | DOC, ASSESS, USE, LONG | GATE, PERIOD, REV |

**注意：** 此表是研究者側依目前文件摘要的初次編碼，不是對原始機構文本逐句進行的完整內容分析；每個標籤都需要回到來源條目核對。某一來源列出多種角色，不表示它們對所有主張都有相同權限。

## 4. 試編碼中出現的結構問題

### 4.1 Subject type 與 Scope level 不是同一維度

例如一門課程是 SYSTEM scope，但完成對象可以是 HUM（學習者成果）、GOV（課程制度）或 ART（課程交付物）。若把「課程」當成對象，就會漏掉它其實同時有多種完成主張。

### 4.2 Claim predicate 不能強制互斥

NASA V&V 同一來源明確包含 CONF 與 VALID；PM² 同時有交付物接受、階段閘門與行政結案；醫療路徑則把 END、治療反應與後續照護分開。應採一來源多主張、每個主張獨立編碼的資料模型，而非每個來源只給一個類別。

### 4.3 OUTCOME 必須指定「哪一個結果」

MED-001 的療程完成是完成治療序列，不代表治癒；MED-002 的 end-of-treatment review 可能記錄 remission，也可能記錄 inadequate response。若只用 OUTCOME 而不附結果對象與值，會把「治療流程完成」誤讀成「臨床結果成功」。

### 4.4 Authority 必須拆成角色，不可只有一個驗收者欄位

定義者、執行者、證據提供者、判定者、接受者、監管者可能不同。現有資料卡雖有「驗收者／判定者」，但需要更精確的角色分工，否則容易將業主接受、監管合規與使用者滿意混為一談。

### 4.5 Time validity 不是單純的有效期限

GATE 表示狀態轉換；PERIOD 表示某段時間持續責任；ITER 表示作品或系統有多次實現；REV 表示新證據可改變先前判定。這些不是同一種時間性，應分開保存。

### 4.6 Evidence type 不能代表證據充分

有測試不等於測試足夠；有專家評估不等於獨立；有使用紀錄不等於代表性使用。此分類只能記錄證據形式，還需另外記錄來源、品質、獨立性、涵蓋範圍及與主張的對應關係。

## 5. 對候選模型的修正建議

第一輪試編碼不支持把原候選模型當成七欄平面表格直接定稿。建議改成兩層：

### 層 A：來源層
- source_id
- source_domain
- source_authority
- source_version
- source_scope
- collection_status
- source_limitations

### 層 B：完成主張層（同一來源可有多筆）
- claim_id
- source_id
- subject_type（多標籤）
- subject_description
- claim_predicate（多標籤）
- scope_level
- target_outcome（明確寫出是哪種結果）
- authority_roles（定義／執行／判定／接受／監管分開）
- evidence_records
- time_validity
- exception_and_unknown
- applicability_limit
- confidence_and_coding_note

這可避免把一份包含多個完成主張的制度文件壓成單一分類。

## 6. 本輪結論與限制

- 16 筆來源均可暫時放入候選欄位，但多數需要一來源拆成多個 claim 才能正確表示。
- 本輪未發現必須撤回「完成主張需帶對象、主張、範圍、判定權、證據與時間」的候選想法；但資料結構需由來源層／主張層兩層構成。
- 這不代表分類完整、欄位已具效度或評估者能一致使用。
- 本輪只有一個作者側編碼者；沒有獨立雙人編碼、盲評或專家裁決。
- 下一步應先用兩個多主張來源（NASA V&V、PM²）與兩個反例來源（ART-001、MED-002）做逐條 claim 拆分，再請獨立評估者檢查欄位定義是否清晰。若無獨立評估者，必須保留限制，不得把自我試編碼稱為一致性驗證。

**研究判定：** 候選欄位模型通過初步可容納性檢查，但其單層結構不夠；暫定採來源層＋完成主張層兩層資料模型，等待反例與獨立審查。
