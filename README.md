# 7-ELEVEN Taiwan 商業新聞分析 Agent｜第 3 組（Group 3）

國立暨南國際大學「商業時事分析（BNA-EMI 1151）」第 3 組期末專題（Term Project）。
Instructor: Prof. Shihmin Lo／指導教授：駱世民

- 網站：https://s110251022-glitch.github.io/bna-emi-g3-tp/
- 首頁檔案：`index.html`（雙語單頁網站：首頁、Agent 分析台、PESTEL、BMC、Financial BI、News DA（TP-DA）、每週情報、詞彙表、團隊與方法）

## 文件 Documents
- PRD（中英對照 / bilingual）：[docs/G3_PRD_v5_20261216_bilingual.md](docs/G3_PRD_v5_20261216_bilingual.md)
- 自我檢核紀錄（英文 SVG / Self-check record）：[docs/NCNU_1151_BNA-EMI_G3_Self-check.svg](docs/NCNU_1151_BNA-EMI_G3_Self-check.svg)

## 說明
- 純靜態網頁，沒有後端、資料庫或 API 金鑰；內容與審核狀態每天約 06:50（台北）自動同步自主網站（`tools/build_site.py`，只更新資料、只帶審核狀態，不含審核者姓名、帳號或留言）。
- 外部載入：Chart.js（cdnjs）、YouTube（組員 D-ID 影片，點擊後才載入）；標籤點閱數使用免費、免金鑰的公開計數服務（匿名，不含個人資料）。
- 資料來源以公開資訊觀測站（MOPS）、統一超商公開財報、官方公告與原始新聞報導為主，各頁均附原始連結。
- AI 使用揭露：資料整理與初稿由 BNA Agent（Claude）協助，解讀經小組討論、改寫並審核。
- 非 7-ELEVEN 或統一超商官方網站；7-ELEVEN 及相關商標屬其權利人所有。
