# G3_PRD_7-ELEVEN Taiwan（v5，中英對照 / Bilingual）

## 產品需求文件：7-ELEVEN 台灣商業新聞分析 Agent
## Product Requirements Document — 7-ELEVEN Taiwan Business News Analysis Agent

| 項目 Item | 中文 | English |
|---|---|---|
| 組別 Group | G3 · 暨南大學 1151 商業時事分析（BNA-EMI）· 指導教授：駱世民 | G3 · NCNU 1151 BNA-EMI · Instructor: Prof. Shihmin Lo |
| 研究公司 Company | 台灣 7-ELEVEN，由統一超商經營（上市代號 2912） | 7-ELEVEN Taiwan, operated by President Chain Store Corporation (TWSE: 2912) |
| 範圍 Scope | 台灣便利商店零售，包括門市、數位通路、會員與生活服務；不擴大到整個統一集團 | Taiwan convenience-store retail, including stores, digital channels, membership and everyday-life services; the wider Uni-President group is out of scope |
| 公開網址 Live URL | https://s110251022-glitch.github.io/bna-emi-g3-tp/ | https://s110251022-glitch.github.io/bna-emi-g3-tp/ |
| 版本 Version | v5，2026 年 12 月 16 日（v4：同日上午；v3：同日凌晨；v2：12 月 12 日；v1：11 月 11 日）。第 9 節列出 v4 之後的變更 | v5, 16 December 2026 (v4: same morning; v3: early that day; v2: 12 Dec; v1: 11 Nov). Section 9 lists changes since v4 |

---

# 1. 開發動機 Development Intent

## 1.1 為什麼選台灣 7-ELEVEN？ Why 7-ELEVEN Taiwan?

**中文**
台灣 7-ELEVEN 不只是一家便利商店連鎖。它的 7,359 家門市（2026 年 9 月底）連結了 uniopen 會員、數位支付、物流，以及繳費、寄取件等日常生活服務，所以**顧客關係（Customer Relationships, CR）**和**通路（Channels, CH）**是它創造價值的核心。
它的經營結果也受到競爭、消費行為、科技、法規、人力與能源成本影響。這些證據分散在財報、公司公告、政府資料和新聞裡，因此小組需要一個 Agent 來蒐集、查證並把它們連起來。

**English**
7-ELEVEN Taiwan is more than a convenience-store chain. Its 7,359 stores (end of September 2026) connect with the uniopen membership programme, digital payments, logistics and everyday services such as bill payments and parcels. This makes **Customer Relationships (CR)** and **Channels (CH)** central to how it creates value.
Its results are also shaped by competition, consumer behaviour, technology, regulation, labour and energy costs. The evidence is scattered across filings, company announcements, government releases and news, which is why the group needs an Agent to collect, check and connect it.

## 1.2 主要讀者與研究問題 Main reader and research question

**中文**
**主要讀者（2026/12/8 決定）：**關注統一超商（2912）的投資人。網站判斷營收成長能不能轉成獲利，並列出接下來要追蹤的指標；不對公司提出經營建議，也不做投資推薦。

**研究問題：**營收持續創新高，但營業利益幾乎沒有成長。7-ELEVEN 能不能把門市、會員與物流帶來的成長，轉成獲利？

**目前結論（小組解讀，待審核；12/15 改寫）：**營收擴張還沒有帶動獲利效率提升；接下來要看門市網絡與會員基礎能不能變成收入。

1. **成長還沒有變成規模經濟。**2026 年前三季毛利率從 34.47% 小幅升到 34.50%，但營業費用率從 30.15% 升到 30.39%，營業利益率降到 4.11%。多出來的營收還沒有讓營運成本占營收的比例下降。
2. **從賣商品走向讓門市與會員變現。**會員訂閱和零售媒體廣告顯示 7-ELEVEN 正嘗試把門市、會員和來客轉成新的收入。在各項收入、成本和利潤揭露之前，還無法確認它們能改善獲利效率。
3. **優勢取決於效率，不只是店數。**和全家的競爭，除了規模，也要看費用控管、單店產出、物流效率與數位變現。如果營收持續成長而費用率沒有下降，規模優勢可能還沒反映在獲利上。

每一點都連到背後的分析（成本結構、門市通路、物流投資、會員洞察、收入來源、顧客關係、利潤率比較、供應鏈）。

**English**
**Main reader (decided 8 Dec 2026):** investors following President Chain Store (2912). The site judges whether revenue growth is turning into profit and lists the indicators to watch. It does not give management advice or investment recommendations.

**Research question:** Revenue keeps reaching record highs, but operating income has barely grown. Can 7-ELEVEN turn growth from its stores, members and logistics into profit?

**Current conclusion (group interpretation, pending review; rewritten 15 Dec 2026):** Revenue growth has not lifted profit efficiency; the next thing to watch is whether the store network and member base can be turned into income.

1. **Growth has not yet become economies of scale.** In 9M 2026 gross margin edged up from 34.47% to 34.50%, but the operating-expense ratio rose from 30.15% to 30.39%, pulling operating margin down to 4.11%. Extra revenue has not yet lowered running costs relative to sales.
2. **From selling goods to monetising stores and members.** Member subscriptions and retail-media advertising show 7-ELEVEN trying to turn its stores, members and customer traffic into new income. Until revenue, cost and profit figures for each are disclosed, we cannot confirm that they improve profit efficiency.
3. **Advantage depends on efficiency, not just store count.** Competition with FamilyMart should be judged by expense control, output per store, logistics efficiency and digital monetisation as well as by size. If revenue keeps growing while the expense ratio does not fall, the scale advantage may not yet show up in profit.

Each point links to the analyses behind it (cost structure, store channels, logistics investment, member insight, revenue streams, customer relationships, margin comparison, supply chain).

## 1.3 開發目標 Development objectives

| # | 中文 | English |
|---|---|---|
| 1 | **蒐集：**定時從可追溯的公開來源取得資訊 | **Collect** information on a fixed schedule from traceable public sources |
| 2 | **查證：**分析前先把每個數字和說法對回原始來源 | **Verify** every figure and claim against its original source before analysis |
| 3 | **分析：**用 PESTEL、BMC、Financial BI、News DA 解讀，只在有證據時才把發現連起來 | **Analyse** through PESTEL, BMC, Financial BI and News DA, linking findings only where evidence supports it |
| 4 | **呈現：**在雙語網站上呈現可追溯的結果，訪客也能**自己執行 Agent** | **Present** traceable results on a bilingual website, where visitors can also **run the Agent themselves** |

**核心概念 Core idea：**從「發生了什麼」走到「這對台灣 7-ELEVEN 有什麼意義」，並把事實、公司說法、小組解讀和證據缺口分開。 / Move from *what happened* to *why it matters for 7-ELEVEN Taiwan*, keeping facts, company claims, group interpretation and evidence gaps apart.

---

# 2. Agent 流程 Agent Workflow

## 2.1 六個步驟與分工 Six steps, and who does what

**先查證、再分析（W14 課堂筆記）/ Verification comes before analysis (W14 class note):**
**搜尋 Search → 查證 Verify → 整理 Structure → 分析 Analyze → 送審 Review → 呈現 Present**

| 步驟 Step | AI 做什麼 | 組員做什麼 | The AI does | Group members do |
|---|---|---|---|---|
| 1 搜尋 Search | 每天 06:17（台北）用 6–10 組關鍵字搜尋近 3 天新聞，篩約 20 則候選，記錄每個來源的查閱日 | 在 PRD 訂範圍：只看台灣 7-ELEVEN 和它的對手、夥伴 | Runs 6–10 query groups daily at 06:17 (Taipei) over the last 3 days, screens about 20 candidates and records each source's retrieval date | Set the scope: Taiwan 7-ELEVEN and its rivals and partners only |
| 2 查證 Verify | 刪掉範圍外、超過 3 天、重複的新聞，同一事件合併。找原始公告，核對公司、期間、用詞、單位與金額，來源分 A/B/C 級；找不到原始公告標「未驗證」，之後查到補在**同一事件** | 財務數字對 MOPS，新聞說法用老師的查證指令（證交所／櫃買 OpenAPI、MOPS）核對，補官方來源與第二來源 | Drops out-of-scope, stale and duplicate items and merges reports of one event. Finds the original announcement and checks company, period, wording, units and amounts; grades sources A/B/C. No original → "unverified", later added to the **same event** | Check figures against MOPS and news claims with the instructor's claim-check prompt (TWSE/TPEx OpenAPI, MOPS); add official and second sources |
| 3 整理 Structure | 分類、加上網站 7 類標籤、排優先度，記錄來源的發布日、查閱日、等級與原始公告 | 訂 7 類標籤定義，不設配額 | Classifies, adds up to 7 site tags, sets priority, stores publication date, retrieval date, tier and original announcement | Define the 7 tags; no quotas |
| 4 分析 Analyze | 只用已查證數字，判斷主要模組；把「對 7-ELEVEN 的意義」寫成 2–4 段有分類標題、各畫一個重點的初稿（2.6 節），每個 BMC 連結寫一句依據 | 改寫解讀、刪掉沒證據的推測、補小組觀點 | Uses verified figures only, routes the event, drafts "what it means for 7-ELEVEN" as 2–4 labelled points with one highlight each (section 2.6), and writes a basis sentence for every BMC link | Rewrite interpretations, remove unsupported speculation, add the group's view |
| 5 送審 Review | 所有解讀與假設一律標「待審」 | 在審核模式逐項核准或退回，必寫原因；退回內容不在公開頁顯示 | Marks every interpretation and hypothesis **pending** | Approve or reject each item, always with a reason; rejected items are hidden |
| 6 呈現 Present | 寫入資料庫並記錄每次執行；更新失敗或漏跑時保留上次成功的版本並顯示失敗（2.7 節） | 挑首頁 Key Insights，決定何時發布公開快照 | Writes to the database and logs every run; on a failure or missed run the last successful version stays visible and the failure is shown (section 2.7) | Choose home-page Key Insights and decide when to publish the public snapshot |

## 2.2 來源分級 Source tiers

| 等級 Tier | 包含 Includes | 規則 Rule |
|---|---|---|
| A | 公司公告與財報（MOPS、財報、法說簡報、新聞稿、官方活動頁）、政府機關 / Company filings and releases (MOPS, statements, investor decks, press releases, official event pages), government agencies | 財務數字一律以 A 級為準 / Financial figures always rest on A-tier sources |
| B | 可信媒體與研究（中央社、經濟日報、工商時報、數位時代等）/ Reputable media and research (CNA, Economic Daily News, Commercial Times, Business Next, etc.) | 關鍵說法需 1 個 A 級或 2 個一致的 B 級；只有 1 個 B 級標「單一來源」/ A key claim needs one A or two consistent B sources; one B alone is labelled single-source |
| C | 社群、論壇 / Social media, forums | 不能單獨證明重要事實 / Never enough on its own for a material fact |

## 2.3 AI 不能做的事（程式限制）What the AI cannot do (enforced in code)

| 中文 | English |
|---|---|
| 不能把任何內容標成「已核准」，網站只認 `reviews` 集合裡的審核紀錄 | It cannot mark anything as approved; the site only accepts reviews stored in the `reviews` collection |
| 不能寫入審核紀錄，`reviews` 只開放給登入組員 | It cannot write reviews; `reviews` is writable only by signed-in members |
| 排程 Agent 只寫資料庫，不能改頁面或分享設定 | The scheduled agent writes only to the database and cannot change pages or sharing |
| 前端與公開儲存庫沒有任何 API 金鑰；若使用 API 只能用免費、不綁信用卡的 | No API keys in the front end or public repository; any API must be free and need no credit card |

## 2.4 排程與紀錄 Schedule and record keeping

| 工作 Job | 時間 Schedule | 產出 Output |
|---|---|---|
| 每日新聞 Daily news run | 每天 06:17（台北）/ Daily, 06:17 Taipei | 新增或更新事件，執行紀錄含候選數與留用數 / New or updated events; a run log with candidates screened and kept |
| 週報 Weekly report | 每週一，整理上一週 / Mondays, covering the previous week | 新的週報，標明期間與產生時間，舊週報不覆蓋 / A new dated report with period and generation time; older reports never overwritten |
| 月營收 Monthly revenue | 每月 9–14 日 / Days 9–14 of each month | 對過 MOPS 後加入 Financial BI / Added to Financial BI after checking MOPS |

## 2.5 組員改寫與寫作規則 Member rewrites and writing rules

**中文**
組員在審核模式退回項目時，可以附上改寫後的解讀與官方來源，由組長合併到同一份資料：
1. **組員文字取代 AI 初稿**，AI 初稿保留在紀錄裡可還原；該項目回到「待審」，等組員核准。
2. **官方來源加為 A 級**並標為原始公告，連結去掉追蹤參數；官方頁面沒有的數字仍標示出自媒體。
3. **不提經營建議。**讀者是投資人，「7-ELEVEN 應該……」的句子改寫成觀察重點（「仍待觀察」「要看的是……」），其餘分析與數字保留原文。
4. **畫重點。**每段小組解讀標出 1–3 個關鍵句，中英文都有。
5. **刪除事件**前先備份，並在同一步驟更新所有引用它的週報與解讀。

**English**
When members return an item in review mode, they can attach a rewritten interpretation and official sources, which the group leader merges into the single data source:
1. **The member's text replaces the AI draft.** The draft is kept so the change can be undone, and the item returns to **pending** until approved.
2. **Official sources are added as A-tier** and marked as the original announcement; tracking parameters are removed. Figures the official page does not show stay attributed to the media.
3. **No management advice.** Because the reader is an investor, "7-ELEVEN should…" sentences become points to watch; the rest is kept as written.
4. **Highlights.** Every group interpretation marks one to three key sentences in both languages.
5. **Removing an event:** back it up first and update every weekly report or interpretation that cites it in the same step.

## 2.6 新聞解讀的版面 How each news interpretation is laid out

**中文**
從 2026/12/16 起，排程 Agent 寫新事件的解讀時，使用和組員相同的版面，讓讀者幾秒內就能掃過：

| 部分 | 規則 |
|---|---|
| 分段 | 2–4 段，每段一到兩句，以編號卡片顯示 |
| 分類標題 | 每段開頭一個短標題說明這段在講什麼，例如「策略意義」「營運影響」「收入來源」「成本壓力」「獲利落差」「競爭意涵」「會員經營」「數字解讀」，依內容挑選，不硬湊 |
| 畫重點 | 每段每種語言只畫 1 個重點，必須從該段原文一字不差取出；Agent 寫入前會檢查 |
| 最後一段 | 固定是證據缺口（「證據限制」或「待驗證」）：哪些只是公司說法或推論、還缺哪些數據 |
| 用語 | 推論標「此為推論」、公司說法標「公司稱」、不提經營建議 |

12/16 新增的 4 則事件（X-STORE 10、高雄國際航站商場、12/15 法說會、MARVEL 快閃購）已改成這個版面，文字沒有更動，仍待組員審核。

**English**
From 16 December 2026 the scheduled Agent writes every new event's interpretation in the same layout that members use, so a reader can scan it in seconds:

| Part | Rule |
|---|---|
| Points | 2–4 short points, each one or two sentences, shown as numbered cards |
| Category label | Each point opens with a short label, e.g. *Strategic meaning*, *Operating impact*, *Income sources*, *Cost pressure*, *Revenue vs profit*, *Competition*, *Member relationship*, *Reading the figure*; chosen to fit, none forced |
| Highlight | Exactly one key phrase per point and language, copied word for word from that point; checked before writing |
| Last point | Always the evidence gap (*Evidence limits* or *Still to verify*): what is only a company claim or inference, and which data are missing |
| Wording | Inferences marked, company statements attributed, no management advice |

The four events added on 16 December (X-STORE 10, Kaohsiung airport shops, the 15 December investor briefing, the MARVEL pop-up sale) were split into this layout without changing their wording; they remain pending review.

## 2.7 更新失敗與漏跑 Failed and missed runs

**中文**
執行失敗有兩種，網站都算成「更新失敗」：

| 類型 | 發生什麼 | 網站怎麼顯示 |
|---|---|---|
| 回報失敗 | Agent 有啟動、遇到錯誤並記錄下來 | 寫進失敗紀錄；頁尾紅字說明目前顯示上一次成功的版本 |
| 漏跑 | 排程當天沒有執行紀錄，也沒有錯誤回報（沒有啟動，或在寫入任何資料前就停止） | 頁面比對執行紀錄與日曆，列出缺少的日期並算進失敗次數；主網站頁尾在「最後成功更新」超過 26 小時時另外警告 |

2026/11/19–12/16 共 26 筆執行紀錄（11/19 的 3 筆是手動測試），回報失敗 0 次，**漏跑 4 次：12/2、12/3、12/4、12/11**。原因無法確認，因為排程系統只保留最近一次執行。每次執行會回溯 3 天，所以之後的執行補上了漏跑的日子：12/5 那次補入 5 則 12/3–12/4 的事件（沒有 12/2 的事件），12/12 那次補入 2 則 12/10 的事件。

**English**
A run can fail in two ways, and the site counts both as update failures:

| Type | What happens | How the site shows it |
|---|---|---|
| Reported failure | The Agent starts, hits an error and records it | Added to the failure log; a red footer note says the previous version is shown |
| Missed run | No run record for a scheduled day and no error reported (it never started, or stopped before writing anything) | The page compares run records with the calendar, lists the missing dates and counts them as failures; on the live site the footer also warns after 26 hours without a successful update |

Between 19 November and 16 December 2026 there were 26 run records (three on 19 November were manual tests), no reported failures and **four missed runs: 2, 3, 4 and 11 December**. The cause cannot be confirmed because the scheduler keeps only its latest run. Because each run looks back three days, the next runs covered the missed days: the 5 December run added five events dated 3–4 December (none dated 2 December), and the 12 December run added two events dated 10 December.

---

# 3. 分析模組 Analysis Modules

**中文**每個模組回答不同的問題；只有在證據支持時，交叉分析才把它們連起來。 / **English** Each module answers a distinct question, and cross-analysis links them only where evidence supports it.

| 模組 Module | 問題 Question | 內容 Content |
|---|---|---|
| PESTEL | 哪些外部變化可能影響經營、怎麼影響？/ Which external developments may affect the business, and how? | 六個面向，各有證據、可能的經營影響與追蹤項目 / Six dimensions, each with evidence, potential impact and items to monitor |
| BMC | 7-ELEVEN 怎麼創造、傳遞、獲取價值？/ How does 7-ELEVEN create, deliver and capture value? | 九宮格，依老師用語稱目標客群（TA）與成本結構（CS）；TA 區塊有三群受眾圖；「供給 × 需求」子頁（三組對照題）；價值主張下有願付價格（WTP）段落 / Nine blocks using the instructor's terms Target Audience (TA) and Cost Structure (CS); a three-group audience map; a **Supply × Demand** sub-page; a **willingness-to-pay (WTP)** section under Value Proposition |
| Financial BI | 財務與營運表現怎麼變？/ How are financial and operating performance changing? | 先放討論卡（這頁發現什麼），再用分頁放數據：KPI、營收與成長（**成長速度折線圖**，見 4.7 節）、收入來源（RS）、成本結構（CS）、營運與競爭（和全家比較、規模與本業、可點選的波特五力圖）、追蹤指標、工資敏感度；**進階**：投資人儀表、異動訊號（5.2 節）、驗證與來源。上漲紅、下跌綠（台股慣例） / Discussion cards first, then evidence in tabs: KPIs, revenue and growth (a **growth-pace line chart**, section 4.7), revenue streams (RS), cost structure (CS), operations and competition (FamilyMart comparison, scale and core business, a clickable Five Forces map), indicators to watch, wage sensitivity; **More**: investor desk, Signals (section 5.2), verification and sources. Rising figures red, falling green (Taiwan convention) |
| News DA | 哪些事件重要、出現什麼趨勢？/ Which events matter, and what patterns are emerging? | 季度趨勢（預設分頁）、新聞 × BMC 討論卡（編號 1–5）、各季標籤數、以月曆呈現的新聞紀錄、含「新聞 ≠ 真相」的方法頁；事件詳情三個分頁：摘要、來源與查證、BMC 連結與依據 / Quarterly trends (default), News × BMC cards numbered 1–5, tag counts by quarter, a calendar news log, and a method page with "News ≠ truth"; event details have three tabs: summary, sources & verification, BMC links with basis |

**所有模組共通的限制 Limits for every module：**統一超商合併財報不能當成台灣 7-ELEVEN 品牌單獨的成果；事件和數字變化同時發生只代表時間重疊，不代表因果。 / President Chain Store's consolidated results must not be presented as the 7-ELEVEN Taiwan brand's results alone. An event that coincides with a change in the figures is a time overlap, not a cause.

---

# 4. 呈現：雙語網站、Agent 分析台與影片 Present: Website, Agent Desk and Video

## 4.1 網站架構 Site map

| 頁面 Page | 內容 Content |
|---|---|
| 首頁 Home | 摘要、研究問題、目前結論（三點與相關分析）、追蹤指標、三張 Key Insights（每點一張）、本週週報、2 分鐘影片 / Executive summary, research question, conclusion with three points and related analyses, indicators to watch, three Key Insights, this week's report, 2-minute video |
| Agent 分析台 Run the Agent | 訪客自己執行的分析 Agent（4.2 節）/ Visitor-run analysis agent (section 4.2) |
| PESTEL · BMC（＋供給 × 需求）· Financial BI · News DA | 四個分析模組 / The four modules |
| 每週情報 Weekly Intelligence | 本週與歷史週報，各標明期間與產生時間 / Current and archived reports with period and generation time |
| 詞彙表 Glossary | 互動式商業詞彙，3 × 3 分頁格狀、可搜尋 / Interactive business glossary, 3 × 3 paged grid with search |
| 團隊與方法 Team & Methods | 組員卡（4.5 節）、協作、Agent 流程；附錄 A AI 使用、B 資料來源、C 學習歷程 / Member cards (section 4.5), collaboration, Agent workflow; Appendices A AI use, B Data sources, C Learning journey |
| 審核（限組員）Review (members only) | 依頁面分組的審核清單、審核紀錄、各組員審核數 / Review queue by page, review log, per-member counts |

**全站功能 Site-wide features：**全站中英切換；淺色／深色模式；語音導覽（英文預設 British-Male、中文 Taiwan-Yating）；響應式版面；選單與回首頁；每個搜尋框有搜尋圖示；黑線加 7-ELEVEN 紅的線條圖示（4.6 節）。頁尾依語言顯示指導教授、AI 使用揭露、資料來源、版權，以及資料截至日與最後成功更新。 / Chinese/English switch; light/dark mode; audio guide (British-Male for English, Taiwan-Yating for Mandarin); responsive layout; menu and home link; a search icon on every search box; line icons in black with a 7-ELEVEN red accent (section 4.6). The footer shows the instructor's name in the active language, AI-use disclosure, data sources, copyright, and the data-as-of date and last successful update.

## 4.2 Agent 分析台：訪客自己執行 Agent desk: the visitor runs the Agent

**目的 Purpose：**訪客在公開網站上自己啟動分析、立即看到結果，不需要 API 金鑰。 / Visitors start an analysis themselves on the public site and see the result immediately, without an API key.

| 輸入 Input | 選項 Options |
|---|---|
| 問題 Question | 營收成長有沒有變成獲利？／毛利率怎麼變？／費用率怎麼變？／跟全家比，利潤率差在哪？ / Did revenue growth turn into profit? · How did gross margin move? · How did the expense ratio move? · How do margins compare with FamilyMart? |
| 期間 Period | 2025Q1–2026Q3，或 2026 前三季 / 2025Q1–2026Q3, or 9M 2026 |
| 比較 Comparison | 去年同季，或上一季 / Same quarter last year, or previous quarter |

| 步驟 Step | 做什麼 What it does |
|---|---|
| 取得 Fetch | 從網站資料取出已查證的 MOPS 數字 / Takes verified MOPS figures from the site's data |
| 檢查 Check | 有原始千元數字時重算比率，並檢查「毛利率 − 費用率 = 營業利益率」/ Recomputes ratios from raw NT$-thousand figures and checks gross margin − expense ratio = operating margin |
| 計算 Calculate | 比率變化用百分點，營收與營業利益變化用百分比 / Ratio changes in percentage points; revenue and operating-income changes in percent |
| 脈絡 Context | 列出同期最多 3 則公司事件，標明只是時間重疊 / Lists up to three same-period company events, labelled as time overlap only |

**輸出 Output：**一句話答案（指出是毛利率還是費用率造成變化）、數字表、依據、這個結果不能告訴你什麼、A 級來源連結、執行時間。最近 10 次結果只存在訪客自己的瀏覽器，不寫入資料庫；異動與離群值沿用 5.2 節門檻。 / A one-sentence answer naming the driver (gross margin or expense ratio), a figures table, the basis, what the result cannot tell you, A-tier source links and the run time. The last 10 runs stay in the visitor's browser only; nothing is written to the database. Signals thresholds (section 5.2) are reused.

**為什麼不用聊天框？Why not a chat box?** 聊天框需要外部 AI 與金鑰，無法安全放在公開靜態網站；12/9 移除，改成這個 Agent。 / A chat box needs an outside AI and a key, which cannot run safely on a public static site. It was removed on 9 December 2026 and replaced by this agent.

## 4.3 兩分鐘雙語影片 Two-minute bilingual video

*Beyond Convenience — The Business Behind 7-ELEVEN Taiwan.* 全長 2:00（含片頭片尾），英文旁白、中英字幕，放在首頁、點擊播放；影片數字已對照網站的查證資料。 / Runs 2:00 including credits, with English narration and Chinese–English subtitles, embedded on the home page with click-to-play; its figures were checked against the site's verified data.

## 4.4 部署與 iframe 嵌入 Deployment and iframe embedding

**中文**
主網站是 claude.ai 上的 artifact，直接讀取即時資料庫；公開版以靜態快照發布在 GitHub Pages。每次同步會複製資料庫內容、審核狀態、組員照片與網站字型，Agent 分析台在兩邊都在瀏覽器內執行。每次同步前要先從資料庫重新產生審核狀態。

**可被其他網頁以 iframe 嵌入（TP Competition 展示頁要求，12/16 確認）：**
- 公開版沒有 X-Frame-Options、沒有 CSP frame-ancestors、沒有 frame-busting 程式（例如 `top.location`）。
- 所有瀏覽器儲存空間（localStorage）的存取都包在防呆裡，在第三方 iframe 被瀏覽器封鎖儲存時網站也不會壞。
- 2026/12/16 推送後，從另一個網域用 iframe 嵌入公開網址實測，首頁與 Financial BI 都正常顯示；iframe 較窄時自動切換手機版排版。
- 繳交與展示請用 GitHub Pages 網址；claude.ai 主網站需要登入與擁有者分享，無法被其他網頁嵌入。

**English**
The main site is a claude.ai artifact that reads the live database. The public version is published on GitHub Pages as a static snapshot. Database content, review status, member photos and the site font are copied at each sync, and the Agent desk runs in the browser on both. Review status must be regenerated from the database before every sync.

**Embeddable in another page's iframe (TP Competition showcase requirement, confirmed 16 Dec):**
- The public site sends no X-Frame-Options, has no CSP frame-ancestors rule and no frame-busting script (such as `top.location`).
- Every browser-storage (localStorage) access is wrapped, so the site still works when a browser blocks storage in a third-party iframe.
- After the 16 December push, the public URL was embedded in an iframe on another domain; the home page and Financial BI displayed correctly, switching to the phone layout when the frame is narrow.
- Use the GitHub Pages URL for submission and the showcase; the claude.ai site needs sign-in and owner sharing, so other pages cannot embed it.

## 4.5 組員卡 Team cards

**中文**
6 張卡片排成 3 × 2（平板 2 欄、手機 1 欄）。每張有圓形照片、英文暱稱與中文姓名、系級、學號；「分工與協作」展開後有組員分工與 D-ID 自我介紹影片。GitHub Pages 上影片直接在卡片內播放；claude.ai 會擋外部播放器，所以改成開到 YouTube。
卡片「分工與協作」那一行右邊有一個 7-ELEVEN 商品小圖案，微微歪斜像貼紙。**圖案由組員自己從 20 個編號選項中挑選（12/16）：**Lola 麵包、Bella 霜淇淋、Melody 珍珠奶茶、Duke 烤地瓜、Brian 茶葉蛋、Richard 思樂冰。

**English**
Six cards in a 3 × 2 grid (two columns on tablets, one on phones). Each shows a circular photo, English nickname and Chinese name, programme and year, and student ID. A "Role and collaboration" fold-out holds the member's role and D-ID self-introduction video. On GitHub Pages the video plays inside the card; on claude.ai, which blocks outside players, it opens on YouTube.
Each card carries a small 7-ELEVEN product icon at the right end of the "Role and collaboration" row, slightly tilted like a sticker. **Each member chose their own icon from a numbered sheet of 20 (16 Dec):** Lola – bread, Bella – soft-serve ice cream, Melody – bubble tea, Duke – roasted sweet potato, Brian – tea egg, Richard – Slurpee.

## 4.6 圖示 Icons

| 位置 Where | 內容 What |
|---|---|
| 詞彙表 Glossary | 51 個詞條標題前都有圖示，展開說明與其他頁面的詞彙小視窗也會顯示；BMC 九格在全站用同一套圖示 / All 51 terms have an icon before the title, also in the expanded explanation and the term pop-up on other pages; the nine BMC blocks use the same icons everywhere |
| BMC 畫布 BMC canvas | 九格標題列的圖示放在白色圓底裡，在灰、黑、紅底與深色模式都看得清楚；區塊詳細頁標題也有 / Each block header shows its icon in a white circle, readable on grey, black and red headers and in dark mode; repeated in the block page title |
| Financial BI「進階」More | 投資人儀表、異動訊號、驗證與來源改成有圖示（儀表、波動線、放大鏡）、外框與「›」的按鈕，旁邊註明「點選查看」/ Investor desk, Signals and Verification shown as buttons with an icon (gauge, pulse, magnifier), a border and "›", labelled "tap to open" |
| 組員卡 Team cards | 組員自選的商品圖案（4.5 節）/ Product icons chosen by members (section 4.5) |

所有圖示都是為這個網站原創繪製的線條圖（黑線加紅色），沒有使用第三方圖示庫、商標或角色。 / All icons are original line drawings made for this site (black with a red accent); no third-party icon sets, logos or characters are used.

## 4.7 成長速度圖 Growth-pace chart

**中文**
Financial BI → 營收與成長的「成長速度：年增率」原本是長條圖，讀者看不出「先放慢、再回升」，16 日改成折線圖：
- 年增率 2023 年 9.17% → 2024 年 6.59% → 2025 年 3.79% → 2026 年 1–10 月 5.88%。
- 下降線段綠色、上升線段紅色（紅漲綠跌），每段標出差距（▼ 2.58、▼ 2.80、▲ 2.09 個百分點），上方以括號標出「放慢」與「回升」。
- 2026 年只有 1–10 月，以虛線和空心點表示尚未滿一年；縱軸從 0% 開始，不放大起伏。
- 說明文字與差距由程式依資料計算，月營收更新時自動跟著變。

**English**
The "Growth pace: YoY" chart under Financial BI → Revenue and growth was a bar chart that did not show the slowdown and rebound clearly. On 16 December it became a line chart:
- YoY growth: 9.17% (2023) → 6.59% (2024) → 3.79% (2025) → 5.88% (Jan–Oct 2026).
- Falling segments are green and rising ones red (red up, green down), each labelled with its change (▼ 2.58, ▼ 2.80, ▲ 2.09 pp), with brackets marking "Slowed" and "Picked up".
- 2026 covers January–October only, so it is drawn dashed with a hollow point; the axis starts at 0% so the swings are not exaggerated.
- The caption and changes are computed from the data and update with new monthly revenue.

---

# 5. 驗收條件 Acceptance Criteria

## 5.1 可測試的條件 Testable conditions

| # | 條件 Condition | 網站怎麼做到 How the site meets it |
|---|---|---|
| 1 | 同一公告被公司與兩家媒體報導時，時間軸只出現一個事件，詳情保留三個來源並指出原始公告 / An announcement covered by the company and two outlets appears as one event that keeps all three sources and names the original | 「來源與查證」分頁列出所有來源、註明已合併，並指出原始公告（`original` 標記，否則取最早的 A 級來源）/ The Sources & verification tab lists every source, notes the merge and picks the original (`original` flag, else the earliest A-tier source) |
| 2 | 沒有原始公告時顯示待查核，查到後更新同一事件 / Without the original, the event shows "to be verified", and the same event is updated once found | 沒有 A 級來源時顯示「原始公告：待查核」；12/15 為三則既有事件補上官方來源（萊爾富福氣卡、11 月合併營收、OPENPOINT 50 億點），沒有另開新事件 / No A-tier source → "Original announcement: to be verified"; on 15 Dec official sources were added to three existing events without creating new ones |
| 3 | 利潤率測試：營業利益率下降 0.21 個百分點，並列出兩個構成比率與期間 / Profit-margin test: operating margin down 0.21 pp, with both component ratios and the period | KPI 表：2025 前三季 → 2026 前三季，毛利率 34.47% → 34.50%、費用率 30.15% → 30.39%、營業利益率 4.32% → 4.11%；Agent 分析台可由原始數字重現 / KPI table: 9M 2025 → 9M 2026, gross margin 34.47% → 34.50%, expense ratio 30.15% → 30.39%, operating margin 4.32% → 4.11%; the Agent desk reproduces it from raw figures |
| 4 | 更新失敗時仍看得到上一次成功的版本，介面分得出資料截至日、最後成功更新與這次失敗 / After a failed update the last successful version is visible, and the interface separates data-as-of, last success and the failure | 每頁頁尾狀態列；回報失敗時紅字說明顯示上一版；漏跑算進失敗並列出日期；主網站超過 26 小時未成功更新時頁尾警告（2.7 節）/ Footer status line on every page; a red note on reported failures; missed runs counted as failures with dates listed; on the live site a footer warning after 26 hours (section 2.7) |
| 5 | 物流新聞的 BMC 連結有一句依據；連到 CH 必須有通路變動的具體證據 / Logistics news has a one-sentence BMC basis; CH only with concrete evidence of a channel change | 「BMC 連結」分頁顯示每個區塊的依據（Agent 的 `bmc_basis` 或小組解讀，否則「待補」）；物流只連 KA/KR，CH 需另有門市或取件標籤 / The BMC links tab shows the basis per block (`bmc_basis` or the group interpretation, else "to add"); logistics links only to KA/KR, CH needs a store or pick-up tag |
| 6 | 訪客在公開網站觸發 Agent，結果對應所選任務 / A visitor triggers the Agent on the live site and the result matches the task | 結果重述所選問題、期間與比較方式，並顯示執行時間 / The result repeats the question, period and comparison and shows the run time |
| 7 | 新舊排程報告都看得到，各有執行日與報告期間 / Older and newer scheduled reports are both available with run date and period | 週報歸檔，每份標明期間與產生時間 / Weekly archive; each report shows its period and generation time |
| 8 | **網站可被其他網頁以 iframe 嵌入**（TP Competition 展示頁）/ **The site can be embedded in another page's iframe** (TP Competition showcase) | 沒有 X-Frame-Options、CSP frame-ancestors 或 frame-busting；12/16 從另一網域實測嵌入成功（4.4 節）/ No X-Frame-Options, CSP frame-ancestors or frame-busting; embedding from another domain tested successfully on 16 Dec (section 4.4) |

## 5.2 異動訊號門檻 Signal thresholds（Financial BI → 異動訊號；Agent 分析台沿用 / reused by the Agent desk）

| 訊號 Signal | 規則 Rule |
|---|---|
| 成長 Growth | 同季對去年同季的營收年增率；最近三季逐季上升標「加速」/ YoY revenue growth for the same quarter; three rising quarters in a row are labelled "accelerating" |
| 突然變動 Abrupt change | 毛利率或營業利益率相鄰兩季差 ≥ 0.5 個百分點；月營收年增率相鄰兩月差 ≥ 4 個百分點 / Gross or operating margin moves ≥ 0.5 pp between adjacent quarters; monthly revenue growth moves ≥ 4 pp between adjacent months |
| 離群值 Outlier | 與所有季度中位數相差 ≥ 1 個百分點；標示前先檢查口徑一致、季度連續、沒有重複 / ≥ 1 pp from the median of all quarters, after checking consistent basis, continuous quarters and no duplicates |
| 特定條件 Specific condition | 只比合併財報、同季對去年同季：營收年增但營業利益率年減，連續兩季以上 / Consolidated only, year on year: revenue up but operating margin down for two or more quarters |
| 公式檢查 Formula check | 毛利率 − 費用率與營業利益率相差 ≤ 0.05 個百分點視為吻合 / Gross margin − expense ratio within 0.05 pp of operating margin counts as a match |

依老師建議，這頁不為了畫圖而畫描述統計圖，只列出有意義的變化，各附觸發規則、同期事件（只代表時間重疊）與還不能下的結論。 / Following the instructor's advice, the page does not draw descriptive-statistics charts for their own sake; it lists meaningful changes, each with its rule, same-period events (time overlap only) and what cannot yet be concluded.

---

# 6. 團隊協作 Team Collaboration

**中文**
六位組員先分工寫 PRD，之後各自負責一個模組或網站功能：PESTEL、BMC、Financial BI、News DA、首頁與每週情報、共用功能與部署。內容在審核模式逐卡核准或退回，退回時附意見與補充來源。組長把所有修改合併到同一份資料後才發布，避免互相覆蓋。
12/14–12/15 一位組員審了約 240 項，其中約 30 項退回並附改寫與官方連結，依 2.5 節規則合併；兩則小組判斷不適合的事件已刪除。12/16 全體組員各自挑選組員卡圖案。

**English**
The six members first divided the PRD between them. Each then led one module or site function: PESTEL, BMC, Financial BI, News DA, home page and weekly intelligence, or shared features and deployment. Content is approved or returned card by card in review mode, with comments and extra sources when returned. The group leader merges all changes into one data source before publishing, so edits never overwrite each other.
On 14–15 December one member reviewed about 240 items; about 30 were returned with rewrites and official links and merged under section 2.5, and two events the group judged unsuitable were removed. On 16 December every member chose their own team-card icon.

---

# 7. 學術誠信與 AI 使用 Academic Integrity and AI Use

| 用途 Use | AI 做了什麼 What AI did | 工具 Tool |
|---|---|---|
| 寫作 Writing | 新聞摘要、解讀初稿、中英翻譯（含組員改寫的翻譯）；初稿在組員改寫與核准前都是待審 / News summaries, first drafts of interpretations, Chinese–English translation (including member rewrites); drafts stay pending until members rewrite and approve | Claude |
| 資料處理 Data processing | 每日搜尋、去重、標籤、用 MOPS 與證交所 OpenAPI 核對數字 / Daily search, de-duplication, tagging, checking figures against MOPS and the TWSE OpenAPI | Claude |
| 網頁 Web page | 網站程式，包括 Agent 分析台、組員卡與圖表 / Site code, including the Agent desk, team cards and charts | Claude |
| 組員照片 Member photos | 把組員自己的照片裁成圓形；兩張特寫照把單色側邊背景延伸，讓臉部大小一致；沒有修改臉部或人物 / Cropped members' own photos to circles; for two close-ups, extended the plain side background so face sizes match; faces and people were not altered | Claude |
| 圖示 Icons | 繪製網站線條圖示（詞彙表、BMC 畫布、Financial BI、組員卡）；組員自選組員卡圖案 / Drew the site's line icons (glossary, BMC canvas, Financial BI, team cards); members picked their own team-card icon | Claude |
| 影片 Video | 製作 2 分鐘雙語影片（工具依影片字幕標示），數字已對照網站 / Used to make the 2-minute bilingual video (tools as credited in the video); figures checked against the site | ChatGPT, ImageGen, Piper |

每則新聞與卡片都連到原始來源。標籤點閱數使用匿名公開計數器，不蒐集個人資料。 / Every news item and card links to its original source. Tag view counts use an anonymous public counter and collect no personal data.

---

# 8. 已知限制 Known Limitations

| 中文 | English |
|---|---|
| 初始資料約回溯 13 個月，而不是 v1 規劃的兩年，由每日 Agent 逐步補齊 | Initial history covers about 13 months instead of the two years planned in v1; the daily Agent is filling the gap |
| 萊爾富、OK 超商未上市，沒有可比較的財務數字 | Hi-Life and OK Mart are unlisted, so there are no comparable financial figures |
| 公司未揭露來客數、轉換率、客單價，也未揭露新收入的金額，商業潛力只能用會員數、店數等間接指標判斷 | The company does not disclose traffic, conversion or basket size, nor the value of new revenue streams, so potential is judged from indirect indicators such as members and stores |
| 約三分之一事件只有單一來源並已標示；部分數字（例如萊爾富福氣卡數量、統一超 1–11 月累計營收）官方頁面沒有，仍出自媒體 | About a third of events have a single source and are labelled; some figures (e.g. Hi-Life fortune-card quantities, PCSC's Jan–Nov cumulative revenue) still rest on media reports because the official page does not show them |
| 全家協作機器人店那則仍在等官方來源 | The FamilyMart cobot-store event is still waiting for an official source |
| 排程漏跑 4 次（12/2–12/4、12/11），原因無法確認，因為排程系統只保留最近一次執行；已算進更新失敗（2.7 節） | Four scheduled runs were missed (2–4 and 11 Dec); the cause cannot be confirmed because the scheduler keeps only its latest run; they are counted as update failures (section 2.7) |
| GitHub Pages 是靜態快照，資料停在上次同步，也不會顯示 26 小時漏跑提醒 | The GitHub Pages version is a static snapshot, so it shows data as of the last sync and no 26-hour missed-run warning |
| 較舊的事件常缺 BMC 依據句（標「待補」），新事件由 Agent 補寫 | Older events often lack a BMC basis sentence ("to add"); new events get one from the Agent |

---

# 9. v4 之後的變更 Changes since v4 (16 Dec 2026, morning)

| 項目 Area | v4 | v5 |
|---|---|---|
| 文件語言 Language | 英文 / English | 中英對照 / Chinese and English side by side |
| iframe 嵌入 Embedding | 未記錄 / Not recorded | 依 TP Competition 要求確認可被其他網頁 iframe 嵌入並實測（4.4 節、5.1 第 8 項）/ Confirmed and tested as embeddable in another page's iframe per the TP Competition notice (section 4.4, criterion 8) |
| 成長速度圖 Growth-pace chart | 長條圖 / Bar chart | 折線圖，標出放慢與回升、各段差距，2026 年以虛線表示（4.7 節）/ Line chart marking slowdown and rebound with the change per segment, 2026 dashed (section 4.7) |
| Financial BI 進階 More links | 純文字連結 / Plain text links | 有圖示、外框與「›」的按鈕，標註「點選查看」（4.6 節）/ Buttons with icon, border and "›", labelled "tap to open" (section 4.6) |

# 10. v3 → v4 的變更 Changes from v3 to v4

| 項目 Area | v3 | v4 |
|---|---|---|
| 漏跑 Missed runs | 12/2–12/4 缺紀錄「原因待查」，失敗次數顯示 0 / Logs missing for 2–4 Dec, "cause under investigation"; failures shown as 0 | 漏跑（12/2–12/4、12/11）算進更新失敗並列出日期；超過 26 小時未成功更新時頁尾警告 / Missed runs counted as failures and listed; footer warning after 26 hours |
| 新聞解讀 New interpretations | AI 初稿是一整段，分段與重點由組員加 / AI drafts were one paragraph; members added layout and highlights | 排程 Agent 直接寫 2–4 段分類解讀、每段一個重點，最後一段是證據缺口 / The Agent writes 2–4 labelled points with one highlight each, ending with the evidence gap |
| 圖示 Icons | 只有側邊選單與頁面標題的章節圖示 / Chapter icons in the side menu and page titles only | 詞彙表 51 個詞條、BMC 畫布九格、組員卡都有圖示 / Icons on all 51 glossary terms, the nine BMC blocks and the team cards |
| 組員卡 Team cards | 數字編號 / Numbered | 組員自選商品圖案 / Product icons chosen by each member |
| News DA | — | 新聞 × BMC 討論卡加上 1–5 編號 / News × BMC cards numbered 1–5 |

# 11. v2 → v3 的變更 Changes from v2 to v3

| 項目 Area | v2 | v3 |
|---|---|---|
| 首頁結論 Home conclusion | 「成長還沒變成獲利」三個理由 / "Growth has not yet turned into profit", three reasons | 小組改寫：獲利效率與門市、會員變現，三點各連到相關分析 / Rewritten by the group: profit efficiency and monetising stores and members, three points linked to analyses |
| Key Insights | 是否保留第四張（LOPIA）未決 / Whether to keep a fourth card (LOPIA) was open | 首頁三張，每點一張；同業成本洞察由組員改寫 / Three cards, one per point; the peer-cost insight rewritten by members |
| 組員審核 Member review | 核准或附原因退回 / Approve or return with a reason | 退回可附改寫與官方來源，依 2.5 節合併 / Returned items can carry rewrites and official sources, merged under section 2.5 |
| 來源 Sources | — | 三則事件補官方來源；刪除兩則事件並清理引用 / Official sources added to three events; two events removed and citations cleaned up |
| Financial BI | 依報告者分頁 / Tabs by presenter | 先討論卡、再數據分頁；五力可點選；紅漲綠跌 / Discussion cards first, evidence in tabs, clickable five forces, red up / green down |
| News DA 與詞彙表 News DA and glossary | 清單 / List views | 新聞紀錄改月曆；詞彙表 3 × 3 分頁 / News log as a calendar; glossary as a 3 × 3 paged grid |
| 團隊與方法 Team & Methods | 組員清單與影片 / Member list with videos | 3 × 2 圓形照片卡，分工與 D-ID 影片收在展開區 / 3 × 2 cards with circular photos; role and D-ID video in a fold-out |
| 網站字型 Site font | 約 1,800 字 / About 1,800 characters | 約 5,800 字，新新聞不再出現替代字型 / About 5,800 characters, so new text no longer falls back to another font |

---

**文件結束 End of PRD**
