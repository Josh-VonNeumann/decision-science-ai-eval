# 決策科學 × AI 評估學習系統：設計文件

日期：2026-11-27
狀態：待使用者核准

標記說明：**（已決定）** 是使用者在討論中決定的；**（設計判斷）** 是設計時代為決定、可以推翻的。

## 1. 目的與理由

把這個資料夾變成《統計與量化分析學習計畫》（兩年、四階段）的工作基地，同時做到四件事：

1. 存放學習資料：教材、論文、筆記
2. 記錄進度：26 週課表、各階段檢核點、投入時數
3. 每週配套實作：「每讀完一個概念，寫一段模擬驗證它」
4. 在 GitHub 上公開展示：統計直覺圖鑑、每月一篇文章

為什麼要這樣做：計畫的兩個設計原則。「作品累積」要求每個階段都做一個公開的 side project，同時當作品集和創業題目的來源。「直觀優先」要求每個重要結果都用模擬親眼看過。所以系統最重要的是讓「練習」變成「作品」的路徑最短。

時程：第 1 週從 2026-11-30（週一）開始，系統必須在那之前可以用。

## 2. 目標、非目標、反目標

**目標**

- 每週開工時，一個指令就知道這週要做什麼，並拿到一份已經建好架構的練習本。
- 一份練習整理好之後，一個指令就能變成圖鑑頁面；push 到 GitHub 後自動上線。
- 進度一眼就看得到：README 和網站首頁都顯示目前週次、完成週數、累計時數（對照 180 小時的估計）、檢核點狀態。
- 階段二到四可以沿用同一套系統，不需要重建。

**非目標**

- 不和 `learning-system` 整合。兩者獨立，只參考它的架構與風格。**（已決定）**
- 不把每週練習本發佈到網站，只在 repo 裡看得到。**（設計判斷）**
- 不連接 Personal-Website。
- 不先寫階段二以後的週課表，只預留位置。
- 不做每天打卡式的時數紀錄；每週回顧時記一個大約的時數。**（設計判斷）**

**反目標**（技術上可行也算失敗）

- Claude 替使用者設計模擬。計畫的第 5 條做法是「用 AI 當助教：請 AI 解釋推導、出練習題、檢查程式，但模擬的設計要自己想」。CLAUDE.md 和所有指令都必須守住這條。
- 每週維護系統的時間超過 10 分鐘，排擠學習時間。
- 有版權的書檔或 PDF 出現在公開 repo。
- 個人資料（學校信箱、私人筆記）出現在公開 repo。

## 3. 限制

- 資料夾在 OneDrive 裡，路徑含中文與空白。git 在 OneDrive 裡可以正常運作（`learning-system` 就是這樣），但 Python 虛擬環境有上萬個小檔案，不能放進 OneDrive 的同步範圍。
- 環境：Windows 11；已有 Python 3.12、uv 0.12、git、gh（已登入 Josh-VonNeumann）、node。
- repo 是公開的：所有進 git 的檔案（包括 CLAUDE.md）任何人都看得到。
- 圖鑑頁面在瀏覽器中用 Pyodide 執行。可以用 NumPy、SciPy、pandas、matplotlib、Altair，不能用 PyMC。
- 語言：網站、圖鑑、文章、README 都用英文；之後的筆記也用英文。**（已決定）** 既有的兩份中文計畫檔維持原樣。
- 每週 7 小時的節奏不能被系統維護吃掉。

## 4. 方案比較

| 方案 | 做法 | 取捨 |
| --- | --- | --- |
| **一：marimo 加 GitHub Pages（已選定）** | 練習本和圖鑑都用 marimo（純 `.py` 檔）；圖鑑匯出成在瀏覽器內執行的網頁，由 GitHub Actions 自動發佈 | 練習和作品是同一種檔案，git 上看得出改了什麼，免費也不需要伺服器；代價是首次載入約 10 秒，PyMC 不能在瀏覽器裡跑 |
| 二：Jupyter 加 Quarto | Jupyter 寫練習，Quarto 做網站 | 文章排版最好；但 `.ipynb` 的差異很難讀，互動功能要另外學 Observable JS 或 Shinylive |
| 三：Streamlit | 做成多頁 app，放在 Community Cloud | 能跑 PyMC；但需要伺服器、沒人用時會休眠，練習和作品變成兩套東西 |

選擇方案一的理由：「練習整理好就能上架」最符合「作品累積」原則。

**已決定的事項**

- 整個資料夾放在一個公開 repo（方案 A）；書檔和私人筆記放在不進 git 的資料夾。
- 和 `learning-system` 獨立，參考它的架構與風格：CLAUDE.md、`.claude/skills/` 指令、資料夾地圖表、繁體中文、短而先講結論。
- 工具：marimo 加 GitHub Pages。
- 語言：所有公開產出和之後的筆記都用英文。

## 5. 設計

### 5.1 資料夾結構

```
Decision Science and AI Evaluation/      ← repo 根目錄
├── README.md                  公開門面：這是什麼、進度摘要、網站連結、怎麼使用
├── CLAUDE.md                  Claude 的角色與規則（公開，不放個人資料）
├── LICENSE                    程式碼 MIT
├── LICENSE-CONTENT            文章與筆記 CC BY 4.0
├── pyproject.toml、uv.lock    環境（由 uv 管理）
├── plans/
│   ├── 統計與量化分析學習計畫.md   ← 從根目錄搬入；檢核點勾選框是檢核點狀態的唯一來源
│   └── 階段一課表.md              ← 從根目錄搬入；「狀態」欄是週進度的唯一來源
├── notebooks/
│   ├── _template.py           每週練習本的範本
│   └── stage1/w01.py …        每週一份 marimo 練習本
├── gallery/                   統計直覺圖鑑：每頁一個 marimo app，發佈到網站
├── articles/                  每月文章：marimo 筆記本，發佈到網站
├── papers/
│   └── _template.md           論文與影片筆記範本（三遍讀法）
├── progress/
│   ├── weekly/2026-W49.md …   每週回顧（front matter 記時數）
│   ├── checkpoints/           檢核點作答紀錄
│   └── quarterly/             每季檢討
├── site/                      網站首頁的範本與 CSS
├── scripts/
│   ├── progress.py            計算進度、更新 README 進度區塊、輸出 progress.json
│   ├── new_week.py            依課表產生本週練習本
│   └── build_site.py          匯出圖鑑與文章、產生首頁到 _site/
├── tests/                     scripts 的測試
├── .claude/skills/            Claude Code 指令（見 5.6）
├── .github/workflows/pages.yml
├── materials/                 書檔、PDF、投影片：不進 git；只有 README.md 進 git，列出各教材的取得方式
├── private/                   私人筆記：不進 git
└── docs/design/               本文件
```

**檔名規則（設計判斷）**：新檔案一律用英文檔名；gallery 和 articles 用英文 slug（例如 `gallery/clt.py`）；練習本用 `wNN.py`，標題寫在檔案裡。兩份既有的中文計畫檔保留原檔名。

**語言（設計判斷）**：所有新寫進 repo 的檔案都用英文，包括 README、CLAUDE.md、`.claude/skills/`、範本、每週回顧。Claude 在對話中用使用者使用的語言回覆，目前是繁體中文。

### 5.2 進度紀錄

三種資訊各有一個唯一來源，互不重複：

| 資訊 | 唯一來源 | 誰改 |
| --- | --- | --- |
| 週狀態：未開始、進行中、完成、略過 | `plans/階段一課表.md` 的「狀態」欄 | `/week` 開工時改為「進行中」；`/weekly-review` 結束時改為「完成」；使用者也可以手動改 |
| 檢核點是否通過 | 總計畫各階段檢核點的 `- [ ]` 勾選框 | `/checkpoint` 確認通過後打勾；作答紀錄存在 `progress/checkpoints/` |
| 每週時數與反思 | `progress/weekly/YYYY-Www.md` 的 front matter（`week`、`hours`）和內文 | `/weekly-review` 起草，使用者修改 |

狀態值沿用課表裡的中文（未開始、進行中、完成、略過）；腳本也接受對應的英文（Not started、In progress、Done、Skipped），以便日後把課表改寫成英文。

狀態的意義：沒做完的週保持「進行中」，下週接著做；「略過」用在刻意不做的週（例如緩衝週沒有進度要補，就拿來休息），進度計算時視同完成。

`scripts/progress.py` 有三個子命令：

- `status`：印出目前進度週（第一個不是「完成」或「略過」的週）、照日曆應該在第幾週、落後幾週、完成週數／26、累計時數／180、檢核點通過數／4。
- `readme`：把上面的摘要寫進 README.md 裡 `<!-- progress:start -->` 和 `<!-- progress:end -->` 之間。
- `json`：輸出 `progress.json`，給網站首頁使用。

「目前進度週」以第一個沒完成的週為準，而不是看日曆，這呼應計畫的「晚開始就整體順延」；同時也顯示日曆週，讓落後多少一目了然。落後超過兩週時，`/week` 會引用計畫的調整原則：延長該階段，不壓縮階段一。

只有「狀態」欄和檢核點勾選框會被指令自動修改。plans 裡的其他內容，Claude 只能提議，使用者同意後才改（沿用 `learning-system` 的規則）。

**實作注意**：

- 課表是 markdown 表格，解析時要能處理儲存格裡跳脫的 `\|`（第 4 週有 `E[Y\|X]`）。
- 三個區段的欄名略有不同（「閱讀與影片」和「閱讀」），要用欄位位置或同時接受兩種欄名。
- ISO 週次：2026-11-30 是 2026-W49。
- 腳本接受課表檔案路徑作為參數，以後的 `階段二課表.md` 只要沿用同樣的表格格式就能直接使用。

### 5.3 每週練習本

`scripts/new_week.py <週次>` 讀課表中該週的主題、閱讀、模擬練習、side project 欄位，從 `notebooks/_template.py` 產生 `notebooks/stage1/wNN.py`。檔案已存在時不覆蓋。

範本用英文，結構對應計畫的「每週一個 notebook：模擬程式、一張圖、三句話的解釋」和「一個概念一張圖」：

1. **This week**：主題、教材、課表上的模擬練習。這些內容自動從中文課表原文帶入，由使用者自己改寫成英文。
2. **Concept 1…n**：每個概念一節，依序是 "What I expect to see"、模擬（空白的程式格）、"What I actually saw"
3. **One figure**：最能代表本週的一張圖
4. **30-second explanation**：三句話
5. **Still unclear**：還說不清楚的地方
6. **Gallery candidate**：哪段模擬值得做成圖鑑頁面

範本只放標題和提示，不放任何模擬程式碼。

### 5.4 圖鑑與文章

- 每個圖鑑頁面是 `gallery/` 裡的一個 marimo app。檔案開頭有一段 metadata 註解（標題、一句話說明、對應週次、標籤、是否為草稿），`build_site.py` 讀它來產生首頁卡片。格式由實作者決定，必須是 marimo 能正常開啟的註解。
- 圖鑑頁面用 `marimo export html-wasm --mode run` 匯出：在瀏覽器內執行，程式碼預設隱藏、可以展開。
- 文章用 `marimo export html` 匯出：建置時先執行一次，產生載入很快的靜態頁面。某篇文章需要互動時，在 metadata 標記 `interactive: true`，改用 WASM 匯出。
- 從練習到作品：`/publish <練習本>` 協助把使用者指定的模擬搬到 gallery 的新檔案，加上互動元件（滑桿、下拉選單）和說明文字的骨架，再在本機用 `marimo run` 預覽。核心模擬邏輯照搬使用者的練習本，不由 Claude 重寫。
- 第 14 週以後的貝氏頁面：PyMC 留在練習本裡；圖鑑版改用 NumPy 實作（格點近似、自己寫的 Metropolis），或者先算好結果，存成小型資料檔再載入。

### 5.5 網站

- 網址：`https://josh-vonneumann.github.io/decision-science-ai-eval/`
- 首頁是 `build_site.py` 產生的靜態 HTML，不需要 Pyodide，所以打開就能看：

```
┌──────────────────────────────────────────────────────┐
│ Statistical Intuition Gallery                          │
│ Seeing statistics through simulation.                  │
│ A learning log on decision science × AI evaluation.    │
├──────────────────────────────────────────────────────┤
│ Progress  Stage 1 ▓▓▓░░░░░░░░  Week 3/26 · Checks 0/4  │
├──────────────────────────────────────────────────────┤
│ Gallery                                                │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐     │
│ │Central Limit │ │p-values under│ │Power curves  │     │
│ │Theorem       │ │the null      │ │& sample size │     │
│ │Week 3        │ │Week 10       │ │Week 10       │     │
│ └──────────────┘ └──────────────┘ └──────────────┘     │
├──────────────────────────────────────────────────────┤
│ Writing                                                │
│ 2026-12  Why sample means look normal                  │
├──────────────────────────────────────────────────────┤
│ GitHub repo · Learning plan                            │
└──────────────────────────────────────────────────────┘
```

- 網站語言：英文。**（已決定）**
- 樣式：一個 CSS 檔、系統字型、支援深淺色模式；不使用前端框架。**（設計判斷）**
- 還沒有圖鑑頁面或文章時，該區塊顯示 "Coming soon"，不留空。
- 發佈：push 到 main 時，GitHub Actions 用 uv 安裝環境、執行 `build_site.py`、部署到 Pages。只有 gallery/、articles/、site/、scripts/、plans/、progress/ 有變動時才建置。
- 本機預覽：`uv run python scripts/build_site.py`，再用 `uv run python -m http.server -d _site` 開啟。
- 驗證流水線：實作者放一個極簡的示範頁，metadata 標為草稿。它會被建置和部署，但不列在首頁，用來確認 WASM 匯出和部署都正常。使用者的第一個正式頁面上線後就刪掉。

### 5.6 Claude Code 指令

仿照 `learning-system`：每個指令是 `.claude/skills/<名稱>/SKILL.md`，檔案用英文寫，回覆短而先講結論。

| 指令 | 什麼時候用 | 做什麼 |
| --- | --- | --- |
| `/week [週次]` | 週一開工 | 顯示目前進度週和日曆週；依計畫的每週節奏列出週一到週日要做什麼（週一至週四讀教材加模擬，週五看影片或讀論文，週末做 side project）；沒有練習本就用 `new_week.py` 建立；把該週狀態改為「進行中」 |
| `/weekly-review` | 週日 | 讀本週練習本和 git 紀錄，起草 `progress/weekly/YYYY-Www.md`，內容是做了什麼、時數（問使用者）、還說不清楚的地方、下週調整；更新課表狀態；執行 `progress.py readme` |
| `/checkpoint <編號>` | 檢核點所在週（第 9、10、13、23、26 週） | 依總計畫的檢核點出題（例如「不看書，用模擬算出 A/B 測試的檢定力與樣本數」），使用者作答後評估，通過才打勾；作答紀錄存在 `progress/checkpoints/` |
| `/publish <練習本>` | 週末做 side project 時 | 見 5.4 |
| `/quarterly-review` | 每季 | 對照檢核點和進度，依計畫的調整原則提出繼續、延長或調整的建議，存在 `progress/quarterly/` |

所有指令都遵守 CLAUDE.md 的助教規則。commit 和 push 會公開內容，所以指令完成後只顯示變更並詢問，使用者說好才 commit 和 push。

### 5.7 CLAUDE.md

仿照 `learning-system` 的結構，但不放任何個人背景，因為 repo 是公開的：

- **角色**：統計助教兼系統管理者。
- **助教規則**（照計畫第 5 條）：可以解釋推導、出練習題、檢查程式、指出模擬設計的漏洞；不替使用者設計或寫出練習本裡的模擬。使用者要看答案時，先給提示；再問一次才給。
- **語言與回覆風格**：CLAUDE.md 本身用英文寫。寫進 repo 的檔案一律用英文；對話中用使用者使用的語言回覆。回覆要短、具體、先講結論。
- **其他內容**：資料夾地圖（誰改什麼）、進度的唯一來源、指令清單、目前階段與週次。
- **公開 repo 提醒**：不寫入個人資料；書檔只放在 materials/。

### 5.8 環境

- 用 uv 管理。`pyproject.toml` 指定 Python 3.12，依賴 marimo、numpy、scipy、pandas、matplotlib、altair；開發用依賴放 pytest。PyMC 和 ArviZ 放在選用群組 `bayes`，第 14 週前再安裝。
- 虛擬環境放在 OneDrive 外面的 `%LOCALAPPDATA%\venvs\decision-science-ai-eval`，用 junction 連到專案的 `.venv`。**（設計判斷）** 實作時要確認 OneDrive 沒有同步 junction 裡的內容；如果會同步，就改用 `UV_PROJECT_ENVIRONMENT` 環境變數，並把設定方法寫進 README。
- `.gitignore`：`.venv/`、`_site/`、`__pycache__/`、`__marimo__/`、`materials/*`（保留 `!materials/README.md`）、`private/`、`.claude/settings.local.json`、Office 暫存檔。

### 5.9 Git 與 GitHub

- 在這個資料夾執行 `git init`，分支用 main。
- 這個 repo 的 commit 信箱用 GitHub 提供的 noreply 地址（`141123041+Josh-VonNeumann@users.noreply.github.com`），只用 `git config --local` 設在這個 repo，全域設定不動。這是為了避免公開 repo 的 commit 暴露學校信箱。**（設計判斷）**
- 建立公開 repo `Josh-VonNeumann/decision-science-ai-eval`，並啟用 GitHub Pages（來源設為 GitHub Actions）。**（設計判斷：repo 名稱）**
- 第一次 commit 前檢查：沒有 PDF，也沒有 materials/ 或 private/ 裡的內容。

## 6. 留給實作者決定

- 網站 CSS 的細節與配色。
- `progress.py` 輸出格式的細節。
- 圖鑑 metadata 註解的格式。
- 測試：`progress.py` 的表格解析和 `new_week.py` 要有 pytest 測試；網站建置在 CI 跑過就算驗證。
- 要不要加 `.claude/settings.json` 預先允許常用的唯讀指令。
