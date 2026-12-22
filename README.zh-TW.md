# 免費額度實測資料庫

[简体中文](README.md) · [English](README.en.md) · **繁體中文（粵語）** · [日本語](README.ja.md)

免費雲端 / GPU / AI API / 開發者工具額度，每條都分清楚「官網點講」同「帳戶實際到帳」，專記綁卡陷阱、地區限制、電話/實名門檻、到期同簽到規則。唔好淨係信宣傳，要睇實測。**呢個庫每日更新**：新平台核實完就加，過期嘅會標明保留，實際見到嘅變更會記入 CHANGELOG。呢個庫每日檢查一次，兩次檢查之間發生嘅金額或者規則變化可能漏咗，CHANGELOG 只記錄實際見到嘅變更，唔會估中間步驟。

共 **65** 條 · 實測領到 42 · 陷阱 5 · 有門檻 14 · 已過期 4 · 更新於 2026-12-22

篩選站：[olivia-1106.github.io/verified-free-credits](https://olivia-1106.github.io/verified-free-credits/) · 結構化數據：[`data/offers.json`](data/offers.json) · 變更記錄：[`CHANGELOG.md`](CHANGELOG.md)

> 只記公開條款同實測結果，唔提供共享 key、批量註冊、多帳戶或者繞風控。額度隨時會變，領之前以官方頁面為準。

## ✅ 實測領到（42）

| 名稱 | 類別 | 官網宣稱 | 實測結果 | 綁卡 | 到期/刷新 | 核實 | 伏位 |
|---|---|---|---|---|---|---|---|
| **[AgentRouter](https://agentrouter.org)** | LLM API, 簽到 | 每日簽到額度 | 每日簽到 $25（登出再登入一次）；得 2 個模型；長期唔用額度可能被收回 | 唔使 | 每日簽到 | 2026-12-16 | 得 2 個模型，寫錯模型名會報 503；長期唔用，額度可能被收回 |
| **[Articul8 Bivia](https://app.articul8.ai/plan)** | LLM API | 10 億免費 tokens | 到帳 10 億 tokens（唔係 100 億），90 日過期；Bivia 係俾帶信心分數嘅類型化決定嘅決策模型，唔係聊天模型 | 唔使 | 註冊起 90 日 | 2026-12-06 | 係決策模型，唔係聊天模型；key 只係建立嗰陣顯示一次 |
| **[Cloady](https://cloady.com/)** | 雲端 | 免費應用託管 | 免費檔：每月 10GB 流量、100 萬次 HTTP 請求、4 CPU 小時、360 GB-hours 記憶體；長期免費地區得德國 EU1、美國東、美國西 | 唔使 | 每月 1 號 UTC 重置 | 2026-12-02 | 7 日冇流量會自動暫停，要手動重啟；超規格上限，成個 workspace 變收費；得一個免費 workspace，唔好刪 |
| **[Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/)** | LLM API, 雲端 | 每日免費 neurons | 免費計劃有每日 neuron 額度 | 唔使 | 每日刷新 | 2026-12-02 |  |
| **[Cohere](https://dashboard.cohere.com/api-keys)** | LLM API | 試用 key | 每月 1,000 次 API 調用，Chat 每個模型 20 RPM，只限非商業用途 | 唔使 | 每月刷新 | 2026-12-05 | 只限非商業用途 |
| **[Firecrawl](https://www.firecrawl.dev/)** | 搜尋, 開發者工具 | 每月 1,000 credits 免費 | 帳戶到帳 1,025（計劃 1,000 + 獎勵 25），每月刷新，唔使綁卡 | 唔使 | 每月刷新 | 2026-12-15 | Smart Upgrade 預設係閂嘅，唔好誤開自動升級 |
| **[Freebuff](https://freebuff.com/)** | LLM API, 開發者工具 | 每日 30 小時免費 | 香港帳戶每日 5 小時，下晝 4 點（HKT）補充；額度會跟連線地區變 | 唔使 | 每日刷新 | 2026-12-12 | 地區決定額度，香港得宣稱嘅六分之一；額度跟連線出口變，冇鎖定 |
| **[Gamma](https://gamma.app/)** | 開發者工具, 圖片 | 免費計劃 credits | 400 credits，唔會刷新；每份最多 10 張投影片；匯出有水印 | 唔使 |  | 2026-12-06 | 額度唔刷新，用晒要靠推薦或者升級 |
| **[GitHub Codespaces](https://github.com/features/codespaces)** | 雲端, 開發者工具 | 個人帳戶免費檔 | 每月 120 core-hours + 15 GB-month 儲存（2 核機約 60 小時/月），預設 $0 消費上限，唔使綁卡 | 唔使 | 每月刷新 | 2026-12-13 | 用完要停機慳額度，閒置預設 30 分鐘停機；唔適合 24 小時長開 |
| **[GitHub Copilot Free](https://github.com/features/copilot)** | 開發者工具 | Copilot 免費檔 | Copilot Free 用得；Copilot Student 要學生身份 | 唔使 |  | 2026-12-07 | 學生版要核實學生身份 |
| **[Gladia](https://www.gladia.io/)** | 語音 | €50 免費額度 | €50 到帳，唔使綁卡（Solaria-3 非同步轉寫約 312 小時） | 唔使 |  | 2026-12-07 |  |
| **[Google Colab](https://colab.research.google.com/)** | GPU, 雲端 | 免費 GPU 筆記本 | 免費檔有每週 GPU 配額（實測約 30 小時/週）同 TPU 配額；只有部分比賽/TPU 要身份驗證 | 唔使 | 每週配額 | 2026-11-22 | GPU 型號同時間會跟負載浮動 |
| **[Google Vids](https://blog.google/products-and-platforms/products/workspace/vids-25-videos-offer/)** | 影片 | 2027-01-31 前最多免費生成 25 條 AI 影片 | 帳戶生成前顯示 AI 影片額度仲剩 250 秒，生成 1 條 3 秒 720p 影片之後剩 247 秒；全程冇要求綁卡、付款或者升級。實測帳戶有 Google AI Plus，官方限額表入面 AI Plus 同免費個人帳戶都係 60 秒/月，250 秒高過常規套餐限額；冇套餐嘅免費帳戶未有另外實測 | 唔使 | 2027-01-31（活動截止，官方宣稱） | 2026-12-18 | 額度按秒扣，唔係按條：250 秒用預設 10 秒一條啱啱好 25 條，揀短啲可以生成多幾條、揀長啲就少幾條；帳戶頁面冇寫到期／重置日期，亦冇寫 25 條係每月額度定活動期總量，未確認，唔好當每月 25 條；1080p 同編輯影片要升級；實測 720p 生成成功，預覽冇見到可見水印（不可見水印未驗證）；實測帳戶有 Google AI Plus；官方限額表入面 AI Plus 同免費個人帳戶都係 60 秒/月，冇套餐嘅免費帳戶未有另外實測 |
| **[Groq](https://console.groq.com/keys)** | LLM API | 免費計劃 | 永久免費，唔使綁卡；按模型限額，例如 Qwen3.8-27B 30 RPM / 1,000 RPD / 8K TPM / 200K TPD | 唔使 |  | 2026-12-11 | 電郵魔法連結好易過期，用 Google 登入穩陣啲 |
| **[Hugging Face ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu)** | GPU | Spaces 免費 GPU | 免費帳戶有 ZeroGPU 配額 | 唔使 |  | 2026-12-02 | 配額按日計，旺季要排隊 |
| **[Jina AI](https://jina.ai/api-dashboard/key-manager/)** | 搜尋, LLM API | 10,000,000 免費 tokens | 1000 萬 tokens 已核實；100 RPM / 100K TPM；只限非商業用途 | 唔使 |  | 2026-12-05 | 只限非商業用途；完整 key 只係建立嗰陣顯示 |
| **[Kaggle](https://www.kaggle.com/)** | GPU, 雲端 | 免費 GPU 筆記本 | 用 Google 帳戶登入就有 GPU/TPU 筆記本配額 | 唔使 | 每週配額 | 2026-11-22 |  |
| **[Oumi](https://oumi.ai/)** | LLM API | 新用戶 $50 額度 | 個人電郵得 $25（公司電郵先有 $50），有效期至 2027-03-11 | 唔使 | 2027-03-11 | 2026-12-11 | 個人電郵得一半 |
| **[Prized](https://prized.dev/dashboard)** | 雲端 | $30 免費額度 | 一次性 $30 到帳；Nano 開發盒 2 vCPU / 2GB / 40GB，$0.014/小時，閒置 2 小時自動暫停 | 唔使 |  | 2026-12-04 | 額度約 3 個月量級，冇明確到期日 |
| **[Simular Box](https://box.simular.ai/)** | 雲端 | 免費雲端電腦 | Free 計劃 $0，一次性 5,000 credits；實測部機 2 核 / 3.8Gi 記憶體 / 20G 硬碟；閒置會瞓，閒置 14 日會刪 | 唔使 |  | 2026-12-12 | 實測規格低過宣傳預期；閒置 14 日會刪，要定期喚醒 |
| **[SubQ Savant](https://console.subq.ai/)** | LLM API | $15 推廣額度 | 帳單核實 $15.00 到帳；4M 上下文預覽模型用得 | 唔使 |  | 2026-12-04 | 頁面冇顯示到期日 |
| **[Tabstack](https://tabstack.ai/pricing)** | 搜尋, 開發者工具 | 10,000 試用 credits | 10,000 credits 到帳，唔使綁卡，自動充值閂咗；Extract 10 credits/次，Research 250/action | 唔使 |  | 2026-12-11 | Research 一個任務可能行多個 action，消耗高過標價 |
| **[TestMu Embody](https://www.testmuai.com/)** | 開發者工具 | 5,000 免費 credits（文件） | 到帳 1,000 complementary credits，2027-01-01 過期；免費檔 1 個並行 session、單次最長 30 分鐘 | 唔使 | 2027-01-01 | 2026-12-16 | 實際到帳 1,000，唔係文件寫嘅 5,000；另有 500 credits 要連接第一個 agent 先解鎖，未核實 |
| **[Veida](https://veida.ai/)** | 圖片, 簽到 | 免費圖片生成額度 | Image v1 唔使 credits 無限用；其他模型要耗 credits；每日簽到加額度，有連續獎勵 | 唔使 | 每日簽到 | 2026-12-16 | 宣稱嘅 172 係首月累計上限，唔係註冊即到帳 |
| **[VoidAI](https://voidai.app/dashboard/keys)** | LLM API | 每日 125,000 免費 credits | 每日 125,000 到帳，免費計劃永不過期，未用額度可以手動撥入 Vault（上限 250,000） | 唔使 | 每日刷新 | 2026-12-12 | Claude 存取要付費訂閱等條件，免費檔去唔到 |
| **[LightCanvas](https://lightcanvasai.com/en/account/?intent=api#api)** | 圖片 | 每日 10 張免費標準 API 圖 | 2026-12-18 電郵註冊後喺帳戶頁實測：Daily free API images remaining 10/10，冇綁卡，HD 餘額 0；文生圖同圖生圖共用每日 10 張，00:00 UTC 重置；網頁端圖生圖另外有 3/3 | 唔使 | 每日刷新 | 2026-12-18 | 文生圖同圖生圖共用每日 10 張，00:00 UTC 重置（香港時間朝早 8 點）；網頁端圖生圖另外有 3/3；省略 quality 都按 standard 免費；到上限就停請求、唔扣 HD；PNG 完成 1 小時內下載；API key 要喺帳戶頁自己建，新 key 會取代舊 key |
| **[Hive (Friendly AI Labs)](https://hive.codes/)** | 雲端, 開發者工具 | 登入送 $20 Hive credits，唔使綁卡、唔使 GitHub，每週最多 5 個免費 goal session | 2026-12-18 用 Google 登入後喺 Usage & billing 實測：Free preview，早期存取 $0，Hive credits $20.00/$20.00 全數未用，今個星期免費 session 10/10，session 同 token 都係 0，冇顯示付款方式；模型選擇器 Free 分頁將額度對應到 Gemini 3.8 Flash 同 Claude Haiku 5.5 | 唔使 | 每週配額 | 2026-12-18 | 只有 Google 或者 GitHub 登入嘅帳戶先有呢 $20；電郵密碼、Apple、企業 SSO 登入拎唔到，會提示改用 Google 登入；帳戶實際顯示每週 10 個免費 session，同官網公告同計費文件寫嘅 5 個衝突，以帳戶為準、可能被改返；額度只可以喺 Hive 入面跑 Gemini 3.8 Flash 同 Claude Haiku 5.5，唔係通用 API 額度；文件話永不過期、每日最多用 $5、星期一 UTC 重置，帳戶頁冇顯示呢三點；早期存取免費，之後計劃 $20/月、收費前提前通知；自己電腦上面跑嘅 agent 保持免費 |
| **[Chunkify](https://chunkify.dev/pricing)** | 影片, 開發者工具 | Pay as you go 新帳戶完成 onboarding 送 $10 welcome credit，唔使綁卡、唔過期 | 2026-12-18 用 Google 以個人開發者身分註冊後喺 Billing 實測：Pay as you go 冇月費，餘額 $10，交易記錄 Welcome bonus +$10，冇付款方式在檔；onboarding 只問項目問題同選填網站，唔使填公司資料 | 唔使 | 唔過期（官方宣稱） | 2026-12-18 | 個人電郵每帳戶一次，工作電郵每個公司域名一次；一次性電郵唔支援註冊；Billing 頁冇顯示到期日；定價頁同條款話 welcome credit 唔過期，未喺帳戶頁核實；影片處理 API 唔係生成影片：HD 串流準備 $0.03/輸入分鐘，$10 約 333 分鐘；儲存同 CDN 自備，臨時輸出只保留 24 小時，源檔案最大 10 GiB，1 席位、2 項目、每月 50 GiB 輸出傳輸；處理前要先有足夠額度覆蓋費用，用完先充值先可以繼續；官網一篇舊指南寫過要驗證卡，現行定價頁、註冊頁同帳戶 Billing 都冇綁卡 |
| **[Arena](https://arena.ai/)** | 開發者工具 | Chat 入面免費直選 GPT-6.3 Astra（Medium），唔使訂閱 | 2026-12-19 用電郵註冊，冇綁卡、冇開付費計劃；Chat 模型選擇器揀到 gpt-6.3-astra-medium，測試訊息得到正常回覆。帳戶頁冇顯示用量上限或者上下文長度。免費額度唔係無限：官方額度說明話每日 usage credits 由第一條 prompt 起計 24 小時窗口，具體總量未公布 | 唔使 | 2026-12-22 02:00 HKT（Direct 指定模型，公告口徑；帳戶頁冇顯示） · 每日 usage credits（總量未公布） | 2026-12-19 | 只係網頁 Chat/Code 使用，唔係 API 額度；指定 GPT-6.3 只可以揀 Medium 一檔；Direct 指定模型限時至香港時間 2026-12-22 02:00 係公告口徑，帳戶頁冇顯示截止時間；免費額度唔係無限：每日 usage credits、第一條 prompt 起計 24 小時窗口，具體總量同每條扣幾多未公布；Chat 入面連唔到 GitHub、亦都上唔到網讀倉庫連結；GitHub 連接只喺 Agent Mode，而 Agent Mode 揀唔到模型、唔保證係 GPT-6.3；Code 模式可以生成同預覽前端頁面，但唔可以將修改寫返入倉庫 |
| **[BlockRun](https://blockrun.ai/free)** | LLM API | 9 個免費開源聊天模型，免註冊、免 API key、免錢包 | 2026-12-20 冇鑒權頭實測 OpenAI 兼容接口（https://blockrun.ai/api/v1）：目錄 124 個模型，其中 9 個免費（輸入/輸出都係 $0），但只有 2 個標可用。poolside/laguna-xs-2.1 兩次調用都成功；nvidia/nemotron-3.5-lightning 雖然標可用，兩次都回 429 容量耗盡。官方文件限額係每 IP 10 次/分鐘、100 次/小時，未打滿實測 | 唔使 | none stated (standing free tier, not one-time credit) · 10 req/min, 100 req/hour per IP (official docs) | 2026-12-20 | 容量唔穩：9 個免費模型當時只有 2 個標可用，其中 1 個實測兩次都 429 容量耗盡；可能會被網關 fallback 去其他免費模型作答，以回應 model 欄位為準；實測有一次正文混入 reasoning 片段；私隱：BlockRun 會保留每通調用嘅 prompt 同回覆副本，上游免費檔條款可能容許用 prompt 改進服務，唔好發敏感內容；限額按 IP 計，共享出口 IP 會互相擠佔；官方文件寫 10 次/分鐘、100 次/小時，未打滿實測；失敗回應會推付費模型同 USDC 充值；付費模型同免費檔係兩回事，唔好誤開 |
| **[GrexLabs](https://www.grexlabs.in/chat-api)** | LLM API | 真正無限嘅免費 :free 模型，免 key、免配額 | 2026-12-20 無鑒權實測：目錄 304 個模型，:free id 共 21 個（連 auto:free，即具名免費模型 20 個），auto:free 回覆乾淨。自家 chat-api 頁明寫免 key 每 IP 100 次/日（60 次/分鐘、20 次/10 秒），「無限」唔成立。指定模型調用有一次連接斷開，重試回未完成嘅 reasoning 片段，回應頭顯示請求被轉手其他免費網關 | 唔使 | none stated (standing free tier) · 100 req/day per IP keyless (official chat-api page, not load-tested) | 2026-12-20 | 「無限」宣稱同自家每 IP 100 次/日限額衝突，以具體限額頁為準；relay 轉手其他免費網關，指定模型唔保證由嗰個模型作答；實測出現連接斷開同 reasoning 截斷；免費模型數宣稱同目錄對唔上：宣稱 21 個 :free 加 auto:free，目錄連 auto 共 21 個；prompt 經第三方上游，私隱承諾只覆蓋 GrexLabs 本身 |
| **[Marly Studio](https://marly.studio)** | 影片 | 免費 AI 影片切片：訪客 1 小時/週，Google 登入 3 小時/週 | 2026-12-20 訪客實測，免註冊免登入免綁卡：上傳頁顯示今週剩 1 小時處理量、3 個 jobs；上傳 2 分 41 秒測試影片自動處理，額度扣到剩 58 分鐘、2 個 jobs，產出 23 秒帶字幕直屏 clip、水印清晰可見，下載成功。Google 登入檔（3 小時/週、10 jobs/週）係官網口徑，未親手實測 | 唔使 | none stated (standing free tier) · weekly reset, no rollover | 2026-12-20 | 免費匯出帶「made with marly.studio」水印，訪客同 Google 免費檔都有；訪客共享每週網絡上限，用晒之後上傳入口停用，要登入或者換網絡；YouTube 連結匯入暫停，可以上傳檔案或者貼 Twitch/Kick/TikTok 連結；免費額度曾經由 4 小時/週拆分下調做訪客 1 小時 + Google 3 小時；生成 clip 只保留約 7 日 |
| **[100milionseek](https://100milionseek.top/)** | LLM API | 註冊送 1 億免費 tokens | 2026-12-20 電郵註冊、冇綁卡：帳戶顯示一次性 100,000,000 tokens，唔刷新唔重置，唔係舊宣稱嘅 1 億/日。用免費 API 要綁定註冊滿 30 日嘅 GitHub 或者 Telegram。API 調用未親手實測，key 只顯示一次 | 唔使 | none stated for the one-time balance · none (one-time 100M tokens, no refill) | 2026-12-20 | 舊宣稱「1 億/日」而家改做一次性共 1 億；狀態欄位仲寫 daily_tokens，以帳戶頁為準；要綁 GitHub（註冊滿 30 日）或者 Telegram 先用到免費 API；key 完整值只顯示一次，要即時保存或者輪換；免費名額按小時分批，一人一號，拒一次性電郵；第三方 relay、唔係 DeepSeek 官方；API 調用未親手實測 |
| **[BazaarLink](https://bazaarlink.ai)** | LLM API | agent 接口註冊領 key 用免費模型，免電郵 | 2026-12-20 經 agent 接口註冊（PoW 加問卷，冇電郵冇密碼）、冇綁卡：5 個免費模型，帳戶顯示每日 points 上限 925、20 請求/分鐘。兩次 chat 調用都因為全站共享免費容量滿回 429，成功調用未調通 | 唔使 | key disabled after 7 days unused · daily points reset 00:00 UTC | 2026-12-20 | 全站共享免費容量會滿：個人額度冇郁，兩次測試 chat 都 429；額度口徑衝突：官網稱無餘額 60 加權單位/日、10 RPM，帳戶顯示 925 points/日、20 RPM，換算未公布；agent 註冊每 IP 24 小時一次，key 7 日唔用會停用；免費模型名單會輪換，靠某個模型之前先睇當前目錄 |
| **[Merkium](https://www.merkium.nl/)** | LLM API | Charon 同 Neptune 模型免費，免綁卡 | 2026-12-20 電郵註冊、Free 計劃、冇綁卡冇付款方式：帳戶顯示 $5.00 餘額，站內 Charon 1.2 聊天測試回覆正常。API 調用未親手實測。dashboard 畀 Charon 1.2 標價輸入 $0.10/輸出 $0.30 每 1M tokens，同文件稱 Charon/Neptune 免費衝突，用量只顯示百分比 | 唔使 | API key expires after 90 days · usage shown as daily/monthly percentages, amounts undisclosed | 2026-12-20 | 文件稱 Charon/Neptune 免費，但 dashboard 標價又顯示 $5 餘額，扣費方式未實測；配額只畀百分比，絕對上限唔公布；key 90 日到期，完整值只顯示一次；Charon 1.2 上下文 dashboard 顯示 262,144，唔係宣傳嘅 1M；API 調用未親手實測，只核實咗站內聊天 |
| **[NovAI](https://aiapi-pro.com/)** | LLM API | $2 歡迎金加 5 個免費模型，每日 10 次，免綁卡 | 2026-12-20 用 Google 登入註冊（電郵註冊被拒，用戶名格式唔接受）、冇綁卡：$2.00 歡迎金已到帳，稱約 14 日有效、確切到期冇顯示。每日配額係免費文字/圖片 10 次、免費影片 5 次。站內測試回 503 供應商流量過高，成功調用未調通 | 唔使 | $2 welcome credit about 14 days (exact date not shown) · daily free calls reset at midnight UTC+8 | 2026-12-20 | 電郵註冊可能因為用戶名格式被拒，Google 登入得通；$2 歡迎金約 14 日，dashboard 唔顯示確切到期日；免費量細：免費模型每日共文字/圖片 10 次、影片 5 次；圖片輸出帶上游 AI 生成標識，付費都唔去；站內測試 503 供應商流量過高；營運主體唔透明，唔好預存大額、唔好發敏感數據 |
| **[Bolt.new](https://bolt.new)** | 開發者工具 | 免費建站工具，每月 1M tokens | 2026-12-20 Google 登入註冊、冇綁卡：Free 計劃顯示每月 1M tokens、每日上限 300K，未消耗，2027-01-01 補充、未用 tokens 同日到期。核實當時未發起生成；呢個係網頁用量，唔係 API 額度 | 唔使 | unused tokens expire at monthly refill · 1M tokens/month, 300K/day cap | 2026-12-20 | 每日 300K 約等於每日 3 次 prompt，每月 1M 唔結轉；發佈站帶 Made in Bolt 標記，Free 唔可以用自訂域名；只係網頁建站用量，唔係 API 額度；免費額度個人工作區同未付費團隊共用 |
| **[Photoroom API](https://www.photoroom.com/)** | 圖片 | 每月 1,000 次免費 sandbox 圖片調用，帶水印 | 2026-12-20 電郵驗證碼註冊、冇綁卡，未發起調用：API keys 頁寫明 sandbox key 每月免費處理至多 1,000 張帶水印圖片，Live key 可以免費測試 10 張。Overview 小工具就顯示 0 of 0 images，同 Live 免費 10 張口徑唔一致 | 唔使 | none stated · 1,000 sandbox images/month | 2026-12-20 | sandbox 輸出帶水印，只有 10 張 Live 測試圖無水印；Overview 顯示 0 of 0，同宣稱 Live 免費 10 張衝突，未實測調用定案；條款稱免費帳號要提供付款方式、定價頁稱免綁卡；實測註冊未要求綁卡；免費帳號按條款限個人非商業使用 |
| **[Apify](https://apify.com/)** | 開發者工具 | Free 計劃每月 $5 用量，免綁卡 | 2026-12-20 Google 登入註冊、冇綁卡：Free 計劃顯示 2026-12-20 至 2027-01-19 週期免費用量 $0/$5，hard limit $5，冇付款方式。核實當時未運行 Actor、未建 token | 唔使 | monthly cycle · $5/month, no rollover | 2026-12-20 | 每月 $5 唔結轉，用完要等下個週期；Free 計劃 $5 係硬上限，長 Actor 運行可能喺上限處停 |
| **[Tavily](https://tavily.com/)** | 搜尋 | 免費 Researcher 計劃每月 1,000 API credits，免綁卡 | 2026-12-20 電郵註冊並驗證、冇綁卡（onboarding 綁卡頁可以跳過繼續免費），pay as you go 關閉：Researcher 計劃每月 1,000 credits，playground 基本搜尋實測扣 1 credit | 唔使 | monthly cycle · 1,000 credits/month | 2026-12-20 | onboarding 有綁卡頁，揀繼續免費跳過，唔好綁卡；唔想超額收費就保持 pay as you go 關閉 |
| **[PC Place](https://pc.place/free)** | 雲端 | GitHub 登入免綁卡，每月 100 運行小時嘅免費 Linux VM | 2026-12-21 GitHub 登入註冊、冇綁卡、冇入等候名單，帳號即時開通：1GB RAM VM 已運行，帶桌面（Chrome）同 SSH，當月免費 100 運行小時（每月 1 日重置）。只計運行時間，閒置 15 分鐘休眠，可以用桌面/SSH/API 喚醒。10GB 磁碟同 30 日冇用刪除只係公開宣稱，未喺帳號入面核實 | 唔使 | monthly cycle · 100 running hours/month, resets on the 1st | 2026-12-21 | 只計運行小時，但 VM 開住就一直扣；閒置 15 分鐘休眠；10GB 磁碟同 30 日冇用刪除只係公開宣稱，未喺帳號入面核實；API token 註冊嗰陣只顯示一次，重新生成之後舊 token 失效；可選升級：加卡之後同一台 VM 轉按分鐘計費、每月最多 $2，小心誤開 |
| **[PixAI](https://pixai.art/)** | 圖片 | AI 生圖免費 credits，社交帖流傳公開兌換碼 | 2026-12-21 電郵註冊成功，冇綁卡、冇付費、冇手機號/身份驗證。迎新實測 25,000 credits（Daily Claim 10,000 + Bonus 15,000）。19 個公開兌換碼逐一實測，11 個成功共 +141,500，8 個失敗（1 個達使用上限、7 個已過期），最終餘額 166,500 免費 credits（Paid 0）。流傳嘅 30 萬+ 同三碼各 50,000 講法唔成立，嗰三碼實測全部已過期。積分到期日帳號頁冇顯示，未核實 | 唔使 | not shown in account (unverified) | 2026-12-21 | 公開兌換碼多數係限量或者已過期，流傳嘅 30 萬+ 總額唔可靠，迎新同每日領取先係穩定部分；積分到期日帳號頁冇顯示，未核實；免費積分包唔包 API 使用未實測 |

## 🪤 陷阱避伏（講一套做一套）（5）

| 名稱 | 類別 | 官網宣稱 | 實測結果 | 綁卡 | 到期/刷新 | 核實 | 伏位 |
|---|---|---|---|---|---|---|---|
| **[Archil](https://archil.com/holiday-hackathon)** | 雲端 | 參加 Holiday Hackathon，GitHub/Google 登入送 $100，唔使綁卡 | 兌換頁強制綁卡開 Developer 計劃（今日 $0，首月後 $10/月，額度用晒按量收費） | 兌換時強制 |  | 2026-12-15 | 官網話唔使綁卡，兌換頁就強制綁卡開付費計劃；官網話額度一個月，兌換頁寫永不過期，講法唔一致 |
| **[HPC-AI](https://hpc-ai.com/)** | LLM API | 註冊送 $2 | 查咗幾次餘額都係 $0.00，交易記錄係空嘅 | 唔使 |  | 2026-12-11 | 註冊成功頁話已送 $2，實際冇到帳；邀請碼額度名額已滿 |
| **[Perplexity Orchestrator API (Flash models)](https://www.perplexity.ai/)** | LLM API | 兩個 Flash 模型 $0/1M tokens | 模型真係 $0，但帳單文件要求先綁卡同買 API credits 先調用到 | 要 |  | 2026-12-15 | 免費模型喺付費門檻後面 |
| **[Runway](https://runwayml.com)** | 影片 | 一次性 125 免費 credits，唔過期，免綁卡 | 2026-12-20 註冊並電郵驗證、Free 訂閱、冇綁卡：credits 顯示 0 workspace credits、0 one-time Free plan credits，無用量。宣稱嘅一次性 125 credits 冇到帳，原因（可能同反欺詐扣發有關）未證實 | 唔使 | claimed no expiry · none (one-time, claimed) | 2026-12-20 | 宣稱一次性 125 credits，新註冊帳號實測 0；免費匯出帶水印、旗艦模型付費（官方口徑）；125 credits 真正出現喺帳號之前，唔好按佢排項目 |
| **[Exa](https://exa.ai/)** | 搜尋 | 免費 Starter 計劃每月 $10 credits 加 bonus，免綁卡 | 2026-12-20 電郵驗證碼註冊、冇綁卡：Free tier 餘額 $0.00，橫幅寫「To unlock your free credits, add a card」。未建 API key、未測試，亦冇綁卡 | 兌換時強制 | locked until a card is added · claimed monthly (locked behind card) | 2026-12-20 | 宣稱免綁卡免費 credits，帳號卻要求綁卡先解鎖；綁卡前餘額 $0.00；唔綁卡就唔好將每月 $10 當可領 |

## 🚧 有門檻（綁卡/電話/實名/審核）（14）

| 名稱 | 類別 | 官網宣稱 | 實測結果 | 綁卡 | 到期/刷新 | 核實 | 伏位 |
|---|---|---|---|---|---|---|---|
| **[AceCloud](https://acecloud.ai/)** | GPU, 雲端 | 約 $200 GPU 額度，唔使綁卡（FAQ） | 要 DigiLocker 個人 KYC 加可退嘅 INR 1.18 Razorpay 付款（可能要印度支付方式）；7 日同 30 日有效期講法唔一致 | 驗證扣款 |  | 2026-12-09 | 話唔使綁卡，但實際要 KYC 加付款驗證；有效期講法唔一致 |
| **[CloudFerro CREODIAS](https://cloudferro.com/)** | 雲端, GPU | €250 額度 | 只俾企業，個人領唔到 | 唔使 |  | 2026-12-08 | 個人領唔到 |
| **[Daytona](https://www.daytona.io/)** | 雲端 | 一次性 $200，唔使綁卡 | Gmail 電郵註冊被拒；Google 註冊卡喺電話驗證 | 唔使 |  | 2026-12-08 | 電話驗證先係真正門檻 |
| **[Deepgram](https://deepgram.com/)** | 語音 | $200 免費額度，唔使綁卡，唔過期 | 電郵註冊多次報 Failed to sign up（過咗 reCAPTCHA 都一樣），帳戶好可能根本冇開到 | 唔使 |  | 2026-12-10 | 註冊流程本身可能卡死，Google 註冊或者搵返密碼未試 |
| **[E2B](https://e2b.dev/)** | 雲端, 開發者工具 | $100 免費額度 | 餘額 $100.00，2028-01-01 過期，但 API 要先做一次性 $5 綁卡驗證先調用到 | 驗證扣款 | 2028-01-01 | 2026-12-05 | 額度到咗，但唔綁卡驗證就調唔到 API |
| **[LandingAI ADE](https://landing.ai/)** | 開發者工具 | 1,000 免費 credits | 資格已核實：1,000 credits，90 日過期，唔使綁卡；將文件解析成結構化數據 | 唔使 | 註冊起 90 日 | 2026-12-08 |  |
| **[Microsoft for Startups](https://www.microsoft.com/en-us/startups)** | 雲端 | 最高 $150,000 額度 | 入門檔 $200（90 日），要 LinkedIn 驗證同綁卡驗證開 Azure；高檔位要企業驗證同大工作量 | 驗證扣款 |  | 2026-12-10 | 標題數字同入門檔差三個數量級 |
| **[ModelScope GPU](https://modelscope.cn/)** | GPU | 新用戶 36 小時免費 GPU（A10 24GB） | 解鎖 GPU 要內地阿里雲帳戶實名驗證；國際帳戶綁唔到 | 唔使 |  | 2026-12-11 | API 每日次數已改點數制，唔係固定 2,000 次 |
| **[Realastic AI](https://realasticai.com/api/free-image-generation-api)** | 圖片 | 新帳戶 100 credits | 資格已查：100 credits，註冊起 7 日有效，唔使綁卡；未領 | 唔使 | 註冊起 7 日 | 2026-12-07 | 註冊起 7 日就過期，有需要先註冊 |
| **[Simafri](https://www.simafri.com/)** | 雲端 | 項目免費 VPS | 申請制；用真實項目站申請，2026-12-16 被拒（Not selected）；2026-12-17 覆核說明項目本身符合計劃，只因申請域名係純數字、難記難分享，可以換可讀域名重新申請 | 唔使 |  | 2026-12-18 | 要真實項目申請審核；2026-12-16 申請被拒；覆核說明項目本身符合計劃，只因申請域名係純數字、難記難分享，可以換可讀域名重新申請；明文禁止 proxy/VPN/中繼用途；另外有開源計劃（託管 2 核/4GB/50GB、唔要求域名、需要認可嘅開源許可證＋活躍項目＋真實伺服器需求），同 Free VPS 係兩個計劃 |
| **[Lightning AI](https://lightning.ai/)** | GPU, 雲端 | Free 計劃每月最多 30 free credits，另有免費 CPU Studio | 新註冊已經重開：2026-12-21 GitHub 登入註冊成功、冇手機號驗證、冇綁卡。Free 計劃 credits 實測 0，25 free credits 要加咗付款方式先領到。免費 Default CPU Studio（4 核、GCP、閒置 10 分鐘自動休眠）已經建立，但卡喺分配機器超過 15 分鐘都未入到可用狀態，RAM/儲存冇顯示。2026-12-22 兩次復查卡喺登入，Studio 可用狀態未核實 | 驗證扣款 |  | 2026-12-21 | 25 free credits 要加咗付款方式先領到，冇綁卡實測 credits 係 0；免費 CPU Studio 建立之後卡喺分配機器超過 15 分鐘未可用，2026-12-22 復查卡喺登入、可用狀態未核實；Studio 閒置 10 分鐘自動休眠；RAM/儲存介面冇顯示數字，未核實 |
| **[raven-1 (LangChain via OpenRouter)](https://docs.langchain.com/langsmith/trajectory-model-openrouter)** | LLM API | beta 期免費至 2027-01-01 00:00 UTC，經 OpenRouter 模型 langchain/raven-1:free 調用 | 2026-12-18 官方文件核實、未親手註冊實測：軌跡評估模型（唔係聊天模型），對 agent 軌跡按 1–10 個類型化問題作答並引用證據；需要 OpenRouter 帳戶同 API key，唔需要 LangSmith 帳戶；官方話 :free 變體唔要求買 credits，限 20 次/分鐘、50 次/日 | 唔使 | 2027-01-01 08:00 HKT（beta 免費期截止，官方口徑） | 2026-12-18 | 官方口徑核實、未親手註冊實測，唔好當實測領到；限時免費至 2027-01-01 08:00 HKT，之後收費；用 langchain/raven-1:free 變體，避免誤行付費路由；係軌跡評估模型唔係聊天模型，行 Decisions API，唔係 OpenAI 相容嘅 chat completions，普通聊天客戶端接唔上；免費變體限 20 次/分鐘、50 次/日；軌跡上限 500 萬 token / 40MB，每個請求 1–10 個問題 |
| **[FreeInference](https://freeinference.org/)** | LLM API | 面向研究同教育嘅免費 OpenAI/Anthropic 兼容 API，免綁卡 | 2026-12-20 提交註冊、電郵已驗證，但帳號仲等管理員批准：入唔到 dashboard、冇建 key、額度同調用都未實測。呢個係哈佛 SEAS 研究服務，非哈佛電郵要人工審核，註冊要同意研究數據收集同去識別化數據可共享發表。額度官方唔公布 | 唔使 | not published · quota not published | 2026-12-20 | 人工審核門檻：電郵驗證唔等於批准，驗證頁「已激活」文案誤導；全部 prompt 同回覆記錄用於研究，去識別化數據可共享發表而且可能無法撤回；額度官方唔公布（只稱 generous），第三方講法互相衝突；仲未獲批未實測，批准電郵到之前唔好當可用 |
| **[Opper](https://opper.ai/)** | LLM API | playground 同 API 免費 Gemma 模型，免綁卡 | 2026-12-20 電郵註冊、冇綁卡，預付餘額 $0。playground 揀免費 Gemma 4 模型回「喺 Hong Kong 唔可用」，免費檔喺香港用唔到，API 調用未親手實測。目錄有 2 個免費 Gemma 4 模型，限額未公布，premium 模型要綁卡 | 唔使 | none stated · rate limits not published | 2026-12-20 | 免費 Gemma 模型有地區限制：playground 報香港唔可用；免費檔限額未公布；premium、embeddings、realtime、圖片要綁卡，無卡回 402；餘額 $0，免費模型之外都要先設付款 |

## ⌛ 已過期 / 已閂（4）

| 名稱 | 類別 | 官網宣稱 | 實測結果 | 綁卡 | 到期/刷新 | 核實 | 伏位 |
|---|---|---|---|---|---|---|---|
| **[Asari AI](https://asari.ai/pricing)** | LLM API | $100 免費額度 | 2026-12-11 實測到帳 $20.00（2026-12-31 過期）；活動已完，新用戶餘額 $0、第一個請求前最少要增值 $10（2026-12-17 官方計費文件核實） | 唔使 | 2026-12-31 | 2026-12-17 | 實際到帳得宣稱嘅五分之一；活動已完：新用戶 $0 起步，最少增值 $10 先用到 |
| **[AI21](https://www.ai21.com/)** | LLM API | 免費試用額度 | 核查嗰陣已經閂咗 | 唔使 |  | 2026-12-11 |  |
| **[Inception Labs](https://www.inceptionlabs.ai/)** | LLM API | 免費 API | 核查嗰陣新註冊已經閂咗 | 唔使 |  | 2026-12-02 | 新註冊已閂 |
| **[Packet.ai](https://packet.ai/token-factory)** | LLM API | 免費推理期 | 免費期 2026-12-16 朝早 8 點（HKT）完咗；條款將香港列為受限地區 | 唔使 | 2026-12-16 | 2026-12-16 | 免費期後按 token 扣銀包，Reserved 模型按分鐘收費，唔好誤開 |

## 授權

程式碼 MIT；數據同文件 CC BY 4.0（轉載請署名回鏈）。詳見 [LICENSE](LICENSE)。
