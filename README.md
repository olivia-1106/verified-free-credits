# 免费额度实测数据库

**简体中文** · [English](README.en.md) · [繁體中文（粵語）](README.zh-TW.md) · [日本語](README.ja.md)

免费云 / GPU / AI API / 开发者工具额度，每条区分「官网宣称」与「账号实测到账」，专记绑卡陷阱、地区限制、电话/实名门槛、到期与签到规则。**本库每日更新**：新平台核实后增补，过期条目标记保留，实际看到的变更记入 CHANGELOG。本库每天检查一次，两次检查之间发生的金额或规则变化可能被漏掉，CHANGELOG 只记录实际看到的变更，不猜测中间步骤。

共 **65** 条 · 实测可领 42 · 陷阱 5 · 有门槛 14 · 已过期 4 · 更新于 2026-12-22

筛选站：[olivia-1106.github.io/verified-free-credits](https://olivia-1106.github.io/verified-free-credits/) · 结构化数据：[`data/offers.json`](data/offers.json) · 变更日志：[`CHANGELOG.md`](CHANGELOG.md)

> 只记录公开条款与实测结论，不提供共享 key、批量注册、多账号或风控绕过。额度随时会变，领取前以官方页面为准。

## ✅ 实测可领（42）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[AgentRouter](https://agentrouter.org)** | LLM API, 签到 | 每日签到额度 | 每天签到 $25（退出重登一次）；只有 2 个模型；长期闲置额度可能被回收 | 否 | 每日签到 | 2026-12-16 | 模型只有 2 个，写错模型名报 503；长期闲置额度可能被回收 |
| **[Articul8 Bivia](https://app.articul8.ai/plan)** | LLM API | 10 亿免费 tokens | 到账 10 亿 tokens（不是 100 亿），90 天过期；Bivia 是返回带信心分数的类型化决定的决策模型，不是聊天模型 | 否 | 注册起 90 天 | 2026-12-06 | 是决策模型不是聊天模型；key 只显示一次 |
| **[Cloady](https://cloady.com/)** | 云 | 免费应用托管 | 免费档：每月 10GB 流量、100 万次 HTTP 请求、4 CPU 小时、360 GB-hours 内存；长期免费区域只有德国 EU1、美国东、美国西 | 否 | 每月 1 日 UTC 重置 | 2026-12-02 | 7 天没流量自动暂停，要手动重启；超规格上限整个 workspace 变付费；只有一个免费 workspace，勿删 |
| **[Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/)** | LLM API, 云 | 每日免费 neurons | 免费计划有每日 neuron 额度 | 否 | 每日刷新 | 2026-12-02 |  |
| **[Cohere](https://dashboard.cohere.com/api-keys)** | LLM API | 试用 key | 每月 1,000 次 API 调用，Chat 每模型 20 RPM，仅非商业用途 | 否 | 每月刷新 | 2026-12-05 | 仅非商业用途 |
| **[Firecrawl](https://www.firecrawl.dev/)** | 搜索, 开发者工具 | 每月 1,000 credits 免费 | 账号到账 1,025（计划 1,000 + 奖励 25），每月刷新，免绑卡 | 否 | 每月刷新 | 2026-12-15 | Smart Upgrade 默认关，勿误开自动升级 |
| **[Freebuff](https://freebuff.com/)** | LLM API, 开发者工具 | 每天 30 小时免费 | 香港账号每天 5 小时，16:00 HKT 补充；额度随连接地区变化 | 否 | 每日刷新 | 2026-12-12 | 地区决定额度，香港只有宣称的六分之一；额度随连接出口变化，未锁定 |
| **[Gamma](https://gamma.app/)** | 开发者工具, 图片 | 免费计划 credits | 400 credits，不刷新；每份最多 10 张幻灯片；导出带水印 | 否 |  | 2026-12-06 | 额度不刷新，用完靠推荐或升级 |
| **[GitHub Codespaces](https://github.com/features/codespaces)** | 云, 开发者工具 | 个人账号免费档 | 每月 120 core-hours + 15 GB-month 存储（2 核机器约 60 小时/月），默认 $0 消费上限，免绑卡 | 否 | 每月刷新 | 2026-12-13 | 用完停机省额度，闲置默认 30 分钟停机；不适合 24 小时常驻 |
| **[GitHub Copilot Free](https://github.com/features/copilot)** | 开发者工具 | Copilot 免费档 | Copilot Free 可用；Copilot Student 要学生身份 | 否 |  | 2026-12-07 | 学生版要学生身份核验 |
| **[Gladia](https://www.gladia.io/)** | 语音 | €50 免费额度 | €50 到账，免绑卡（Solaria-3 异步转写约 312 小时） | 否 |  | 2026-12-07 |  |
| **[Google Colab](https://colab.research.google.com/)** | GPU, 云 | 免费 GPU 笔记本 | 免费档有每周 GPU 配额（实测约 30 小时/周）和 TPU 配额；只有部分比赛/TPU 要身份验证 | 否 | 每周配额 | 2026-11-22 | GPU 型号和时长随负载浮动 |
| **[Google Vids](https://blog.google/products-and-platforms/products/workspace/vids-25-videos-offer/)** | 视频 | 2027-01-31 前最多免费生成 25 条 AI 视频 | 账号生成前显示 AI 视频额度还剩 250 秒，生成 1 条 3 秒 720p 视频后剩 247 秒；全程没要求绑卡、付款或升级。实测账号带 Google AI Plus，官方限额表里 AI Plus 与免费个人账号同为 60 秒/月，250 秒高于常规套餐限额；无套餐免费账号未单独实测 | 否 | 2027-01-31（活动截止，官方宣称） | 2026-12-18 | 额度按秒扣，不是按条：250 秒按默认 10 秒一条正好 25 条，选短一点能多生成几条、选长一点就少几条；账号页面没写到期/重置日期，也没写 25 条是每月额度还是活动期总量，未确认，不要当每月 25 条；1080p 和编辑视频要升级；实测 720p 生成成功，预览未见可见水印（不可见水印未验证）；实测账号带 Google AI Plus；官方限额表里 AI Plus 与免费个人账号同为 60 秒/月，无套餐免费账号未单独实测 |
| **[Groq](https://console.groq.com/keys)** | LLM API | 免费计划 | 永久免费，免绑卡；按模型限额，如 Qwen3.8-27B 30 RPM / 1,000 RPD / 8K TPM / 200K TPD | 否 |  | 2026-12-11 | 邮箱魔法链接易过期，Google 登录更稳 |
| **[Hugging Face ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu)** | GPU | Spaces 免费 GPU | 免费账号有 ZeroGPU 配额 | 否 |  | 2026-12-02 | 配额按日计，热门时段排队 |
| **[Jina AI](https://jina.ai/api-dashboard/key-manager/)** | 搜索, LLM API | 10,000,000 免费 tokens | 1000 万 tokens 已核实；100 RPM / 100K TPM；仅非商业用途 | 否 |  | 2026-12-05 | 仅非商业用途；完整 key 只在创建时显示 |
| **[Kaggle](https://www.kaggle.com/)** | GPU, 云 | 免费 GPU 笔记本 | Google 账号登录即有 GPU/TPU 笔记本配额 | 否 | 每周配额 | 2026-11-22 |  |
| **[Oumi](https://oumi.ai/)** | LLM API | 新用户 $50 额度 | 个人邮箱 $25（企业邮箱才 $50），有效期至 2027-03-11 | 否 | 2027-03-11 | 2026-12-11 | 个人邮箱只有一半 |
| **[Prized](https://prized.dev/dashboard)** | 云 | $30 免费额度 | 一次性 $30 到账；Nano 开发盒 2 vCPU / 2GB / 40GB，$0.014/小时，闲置 2 小时自动暂停 | 否 |  | 2026-12-04 | 额度约 3 个月量级，无明确日历到期日 |
| **[Simular Box](https://box.simular.ai/)** | 云 | 免费云电脑 | Free 计划 $0，一次性 5,000 credits；实测机器 2 核 / 3.8Gi 内存 / 20G 磁盘；闲置休眠，闲置 14 天删除 | 否 |  | 2026-12-12 | 实测规格低于预期宣传；闲置 14 天删除，要定期唤醒 |
| **[SubQ Savant](https://console.subq.ai/)** | LLM API | $15 推广额度 | 账单核实 $15.00 到账；4M 上下文预览模型可用 | 否 |  | 2026-12-04 | 到期日页面未显示 |
| **[Tabstack](https://tabstack.ai/pricing)** | 搜索, 开发者工具 | 10,000 试用 credits | 10,000 credits 到账，免绑卡，自动充值关；Extract 10 credits/次，Research 250/action | 否 |  | 2026-12-11 | Research 一个任务可能跑多个 action，消耗比标价高 |
| **[TestMu Embody](https://www.testmuai.com/)** | 开发者工具 | 5,000 免费 credits（文档） | 到账 1,000 complementary credits，2027-01-01 过期；免费档 1 个并行会话、单次最长 30 分钟 | 否 | 2027-01-01 | 2026-12-16 | 实际到账 1,000 不是文档的 5,000；另有 500 credits 要连接首个 agent 才解锁，未核实 |
| **[Veida](https://veida.ai/)** | 图片, 签到 | 免费图片生成额度 | Image v1 免 credits 无限用；其他模型耗 credits；每日签到加额度带连续奖励 | 否 | 每日签到 | 2026-12-16 | 宣称的 172 是首月累计上限，不是注册即到账 |
| **[VoidAI](https://voidai.app/dashboard/keys)** | LLM API | 每天 125,000 免费 credits | 每天 125,000 到账，免费计划永不过期，未用额度可手动滚入 Vault（上限 250,000） | 否 | 每日刷新 | 2026-12-12 | Claude 访问要付费订阅等条件，免费档够不着 |
| **[LightCanvas](https://lightcanvasai.com/en/account/?intent=api#api)** | 图片 | 每日 10 张免费标准 API 图 | 2026-12-18 邮箱注册后在账号页实测：Daily free API images remaining 10/10，没绑卡，HD 余额 0；文生图与图生图共用每日 10 张，00:00 UTC 重置；网页端图生图另有 3/3 | 否 | 每日刷新 | 2026-12-18 | 文生图与图生图共用每日 10 张，00:00 UTC 重置（香港时间早上 8 点）；网页端图生图另有 3/3；省略 quality 也按 standard 免费；达上限停请求、不扣 HD；PNG 完成 1 小时内下载；API key 需在账号页自建，新 key 会取代旧 key |
| **[Hive (Friendly AI Labs)](https://hive.codes/)** | 云, 开发者工具 | 登录送 $20 Hive credits，免绑卡、不用 GitHub，每周最多 5 个免费 goal session | 2026-12-18 用 Google 登录后在 Usage & billing 实测：Free preview，早期访问 $0，Hive credits $20.00/$20.00 全数未用，本周免费 session 10/10，session 与 token 均为 0，未显示付款方式；模型选择器 Free 分页把额度对应到 Gemini 3.8 Flash 与 Claude Haiku 5.5 | 否 | 每周配额 | 2026-12-18 | 只有 Google 或 GitHub 登录的账号有这 $20；邮箱密码、Apple、企业 SSO 登录拿不到，会提示改用 Google 登录；账号实际显示每周 10 个免费 session，与官网公告和计费文档写的 5 个冲突，以账号为准、可能被改回；额度只能在 Hive 里跑 Gemini 3.8 Flash 与 Claude Haiku 5.5，不是通用 API 额度；文档称永不过期、每日最多用 $5、周一 UTC 重置，账号页未显示这三点；早期访问免费，之后计划 $20/月、收费前提前通知；自己电脑上跑的 agent 保持免费 |
| **[Chunkify](https://chunkify.dev/pricing)** | 视频, 开发者工具 | Pay as you go 新账号完成 onboarding 送 $10 welcome credit，免绑卡、不过期 | 2026-12-18 用 Google 以个人开发者身份注册后在 Billing 实测：Pay as you go 无月费，余额 $10，交易记录 Welcome bonus +$10，无付款方式在档；onboarding 只问项目问题和选填网站，不用填公司信息 | 否 | 不过期（官方宣称） | 2026-12-18 | 个人邮箱每账号一次，工作邮箱每个公司域名一次；一次性邮箱不支持注册；Billing 页未显示到期日；定价页与条款称 welcome credit 不过期，未在账号页核实；视频处理 API 不是生成视频：HD 流媒体准备 $0.03/输入分钟，$10 约 333 分钟；存储与 CDN 自备，临时输出只保留 24 小时，源文件最大 10 GiB，1 席位、2 项目、每月 50 GiB 输出传输；处理前要先有足够额度覆盖费用，用完先充值才能继续；官网一篇旧指南写过要验证卡，现行定价页、注册页与账号 Billing 均无绑卡 |
| **[Arena](https://arena.ai/)** | 开发者工具 | Chat 里免费直选 GPT-6.3 Astra（Medium），不用订阅 | 2026-12-19 用邮箱注册，没绑卡、没开付费计划；Chat 模型选择器能选 gpt-6.3-astra-medium，测试消息得到正常回复。账号页没显示用量上限或上下文长度。免费额度不是无限：官方额度说明称每日 usage credits 从首条 prompt 起算 24 小时窗口，具体总量未公布 | 否 | 2026-12-22 02:00 HKT（Direct 指定模型，公告口径；账号页未显示） · 每日 usage credits（总量未公布） | 2026-12-19 | 只是网页 Chat/Code 使用，不是 API 额度；指定 GPT-6.3 只能选 Medium 一档；Direct 指定模型限时至香港时间 2026-12-22 02:00 为公告口径，账号页未显示截止时间；免费额度非无限：每日 usage credits、首条 prompt 起算 24 小时窗口，具体总量和单条扣除未公布；Chat 里不能连 GitHub、不能联网读仓库链接；GitHub 连接只在 Agent Mode，且 Agent Mode 不能选模型、不保证是 GPT-6.3；Code 模式可生成并预览前端页面，但不能把修改写回仓库 |
| **[BlockRun](https://blockrun.ai/free)** | LLM API | 9 个免费开源聊天模型，免注册、免 API key、免钱包 | 2026-12-20 无鉴权头实测 OpenAI 兼容接口（https://blockrun.ai/api/v1）：目录 124 个模型，其中 9 个免费（输入/输出均 $0），但只有 2 个标可用。poolside/laguna-xs-2.1 两次调用都成功；nvidia/nemotron-3.5-lightning 虽标可用，两次都返回 429 容量耗尽。官方文档限额为每 IP 10 次/分钟、100 次/小时，未打满实测 | 否 | none stated (standing free tier, not one-time credit) · 10 req/min, 100 req/hour per IP (official docs) | 2026-12-20 | 容量不稳：9 个免费模型当时只有 2 个标可用，其中 1 个实测两次都 429 容量耗尽；可能被网关 fallback 到其他免费模型作答，以响应 model 字段为准；实测有一次正文混入 reasoning 片段；隐私：BlockRun 保留每通调用的 prompt 与回复副本，上游免费档条款可能允许用 prompt 改进服务，不要发敏感内容；限额按 IP 计算，共享出口 IP 会互相挤占；官方文档为 10 次/分钟、100 次/小时，未打满实测；失败响应会推荐付费模型与 USDC 充值；付费模型与免费档是两回事，别误开 |
| **[GrexLabs](https://www.grexlabs.in/chat-api)** | LLM API | 真正无限的免费 :free 模型，免 key、免配额 | 2026-12-20 无鉴权实测：目录 304 个模型，:free id 共 21 个（含 auto:free，即具名免费模型 20 个），auto:free 回复干净。自家 chat-api 页明写免 key 每 IP 100 次/天（60 次/分钟、20 次/10 秒），「无限」不成立。指定模型调用有一次连接断开，重试返回未完成的 reasoning 片段，响应头显示请求被转手其他免费网关 | 否 | none stated (standing free tier) · 100 req/day per IP keyless (official chat-api page, not load-tested) | 2026-12-20 | 「无限」宣称与自家每 IP 100 次/天限额冲突，以具体限额页为准；relay 转手其他免费网关，指定模型不保证由该模型作答；实测出现连接断开与 reasoning 截断；免费模型数宣称与目录对不上：宣称 21 个 :free 加 auto:free，目录含 auto 共 21 个；prompt 经第三方上游，隐私承诺只覆盖 GrexLabs 本身 |
| **[Marly Studio](https://marly.studio)** | 视频 | 免费 AI 视频切片：游客 1 小时/周，Google 登录 3 小时/周 | 2026-12-20 游客实测，免注册免登录免绑卡：上传页显示本周剩 1 小时处理量、3 个 jobs；上传 2 分 41 秒测试视频自动处理，额度扣为剩 58 分钟、2 个 jobs，产出 23 秒带字幕竖屏 clip、水印清晰可见，下载成功。Google 登录档（3 小时/周、10 jobs/周）为官网口径，未亲手实测 | 否 | none stated (standing free tier) · weekly reset, no rollover | 2026-12-20 | 免费导出带「made with marly.studio」水印，游客与 Google 免费档都有；游客共享每周网络上限，耗尽后上传入口禁用，须登录或换网络；YouTube 链接导入暂停，可上传文件或贴 Twitch/Kick/TikTok 链接；免费额度曾从 4 小时/周拆分下调为游客 1 小时 + Google 3 小时；生成 clip 只保留约 7 天 |
| **[100milionseek](https://100milionseek.top/)** | LLM API | 注册送 1 亿免费 tokens | 2026-12-20 邮箱注册、没绑卡：账户显示一次性 100,000,000 tokens，不刷新不重置，不是旧宣称的 1 亿/天。使用免费 API 须绑定注册满 30 天的 GitHub 或 Telegram。API 调用未亲手实测，key 只显示一次 | 否 | none stated for the one-time balance · none (one-time 100M tokens, no refill) | 2026-12-20 | 旧宣称「1 亿/天」现改为一次性共 1 亿；状态字段仍写 daily_tokens，以账户页为准；须绑 GitHub（注册满 30 天）或 Telegram 才能用免费 API；key 完整值只显示一次，要即时保存或轮换；免费名额按小时分批，一人一号，拒一次性邮箱；第三方 relay、非 DeepSeek 官方；API 调用未亲手实测 |
| **[BazaarLink](https://bazaarlink.ai)** | LLM API | agent 接口注册领 key 用免费模型，免邮箱 | 2026-12-20 经 agent 接口注册（PoW 加问卷，无邮箱无密码）、没绑卡：5 个免费模型，账户显示每日 points 上限 925、20 请求/分钟。两次 chat 调用均因全站共享免费容量满返回 429，成功调用未调通 | 否 | key disabled after 7 days unused · daily points reset 00:00 UTC | 2026-12-20 | 全站共享免费容量会满：个人额度没动，两次测试 chat 都 429；额度口径冲突：官网称无余额 60 加权单位/天、10 RPM，账户显示 925 points/天、20 RPM，换算未公布；agent 注册每 IP 24 小时一次，key 7 天不用禁用；免费模型名单会轮换，依赖某模型前先看当前目录 |
| **[Merkium](https://www.merkium.nl/)** | LLM API | Charon 与 Neptune 模型免费，免绑卡 | 2026-12-20 邮箱注册、Free 计划、没绑卡无付款方式：账户显示 $5.00 余额，站内 Charon 1.2 聊天测试回复正常。API 调用未亲手实测。dashboard 给 Charon 1.2 标价输入 $0.10/输出 $0.30 每 1M tokens，与文档称 Charon/Neptune 免费冲突，用量只显示百分比 | 否 | API key expires after 90 days · usage shown as daily/monthly percentages, amounts undisclosed | 2026-12-20 | 文档称 Charon/Neptune 免费，但 dashboard 标价且显示 $5 余额，扣费方式未实测；配额只给百分比，绝对上限不公布；key 90 天到期，完整值只显示一次；Charon 1.2 上下文 dashboard 显示 262,144，不是宣传的 1M；API 调用未亲手实测，只核实了站内聊天 |
| **[NovAI](https://aiapi-pro.com/)** | LLM API | $2 欢迎金加 5 个免费模型，每天 10 次，免绑卡 | 2026-12-20 用 Google 登录注册（邮箱注册被拒，用户名格式不接受）、没绑卡：$2.00 欢迎金已到账，称约 14 天有效、确切到期未显示。每日配额为免费文字/图片 10 次、免费视频 5 次。站内测试返回 503 供应商流量过高，成功调用未调通 | 否 | $2 welcome credit about 14 days (exact date not shown) · daily free calls reset at midnight UTC+8 | 2026-12-20 | 邮箱注册可能因用户名格式被拒，Google 登录可通；$2 欢迎金约 14 天，dashboard 不显示确切到期日；免费量小：免费模型每天共文字/图片 10 次、视频 5 次；图片输出带上游 AI 生成标识，付费也不去；站内测试 503 供应商流量过高；运营主体不透明，别预存大额、别发敏感数据 |
| **[Bolt.new](https://bolt.new)** | 开发者工具 | 免费建站工具，每月 1M tokens | 2026-12-20 Google 登录注册、没绑卡：Free 计划显示每月 1M tokens、每日上限 300K，未消耗，2027-01-01 补充、未用 tokens 同日到期。核实当时未发起生成；这是网页用量，不是 API 额度 | 否 | unused tokens expire at monthly refill · 1M tokens/month, 300K/day cap | 2026-12-20 | 每日 300K 约等于每天 3 次 prompt，每月 1M 不结转；发布站带 Made in Bolt 标记，Free 不能用自定义域名；只是网页建站用量，不是 API 额度；免费额度个人工作区与未付费团队共用 |
| **[Photoroom API](https://www.photoroom.com/)** | 图片 | 每月 1,000 次免费 sandbox 图片调用，带水印 | 2026-12-20 邮箱验证码注册、没绑卡，未发起调用：API keys 页写明 sandbox key 每月免费处理至多 1,000 张带水印图片，Live key 可免费测试 10 张。Overview 小工具却显示 0 of 0 images，与 Live 免费 10 张口径不一致 | 否 | none stated · 1,000 sandbox images/month | 2026-12-20 | sandbox 输出带水印，只有 10 张 Live 测试图无水印；Overview 显示 0 of 0，与宣称 Live 免费 10 张冲突，未实测调用定案；条款称免费账号须提供付款方式、定价页称免绑卡；实测注册未要求绑卡；免费账号按条款限个人非商业使用 |
| **[Apify](https://apify.com/)** | 开发者工具 | Free 计划每月 $5 用量，免绑卡 | 2026-12-20 Google 登录注册、没绑卡：Free 计划显示 2026-12-20 至 2027-01-19 周期免费用量 $0/$5，hard limit $5，无付款方式。核实当时未运行 Actor、未建 token | 否 | monthly cycle · $5/month, no rollover | 2026-12-20 | 每月 $5 不结转，用完要等下个周期；Free 计划 $5 是硬上限，长 Actor 运行可能在上限处停 |
| **[Tavily](https://tavily.com/)** | 搜索 | 免费 Researcher 计划每月 1,000 API credits，免绑卡 | 2026-12-20 邮箱注册并验证、没绑卡（onboarding 绑卡页可跳过继续免费），pay as you go 关闭：Researcher 计划每月 1,000 credits，playground 基础搜索实测扣 1 credit | 否 | monthly cycle · 1,000 credits/month | 2026-12-20 | onboarding 有绑卡页，选继续免费跳过，不要绑卡；不想超额收费就保持 pay as you go 关闭 |
| **[PC Place](https://pc.place/free)** | 云 | GitHub 登录免绑卡，每月 100 运行小时的免费 Linux VM | 2026-12-21 GitHub 登录注册、没绑卡、没进等候名单，账号即时开通：1GB RAM VM 已运行，带桌面（Chrome）与 SSH，当月免费 100 运行小时（每月 1 日重置）。只计运行时间，闲置 15 分钟休眠，可用桌面/SSH/API 唤醒。10GB 磁盘与 30 天未用删除仅公开宣称，未在账号内核实 | 否 | monthly cycle · 100 running hours/month, resets on the 1st | 2026-12-21 | 只计运行小时，但 VM 开着就一直扣；闲置 15 分钟休眠；10GB 磁盘与 30 天未用删除仅公开宣称，未在账号内核实；API token 注册时只显示一次，重新生成后旧 token 失效；可选升级：加卡后同一台 VM 转按分钟计费、每月最多 $2，小心误开 |
| **[PixAI](https://pixai.art/)** | 图片 | AI 生图免费 credits，社交帖流传公开兑换码 | 2026-12-21 邮箱注册成功，未绑卡、未付费、无手机号/身份验证。迎新实测 25,000 credits（Daily Claim 10,000 + Bonus 15,000）。19 个公开兑换码逐一实测，11 个成功共 +141,500，8 个失败（1 个达使用上限、7 个已过期），最终余额 166,500 免费 credits（Paid 0）。流传的 30 万+ 及三码各 50,000 说法不成立，该三码实测均已过期。积分到期日账号页未显示，未核实 | 否 | not shown in account (unverified) | 2026-12-21 | 公开兑换码多为限量或已过期，流传的 30 万+ 总额不可靠，迎新与每日领取才是稳定部分；积分到期日账号页未显示，未核实；免费积分是否包含 API 使用未实测 |

## 🪤 陷阱避坑（宣称与实测不符）（5）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[Archil](https://archil.com/holiday-hackathon)** | 云 | 参加 Holiday Hackathon，GitHub/Google 登录送 $100，免绑卡 | 兑换页强制绑卡开 Developer 计划（今日 $0，首月后 $10/月，额度用完按量收费） | 兑换时强制 |  | 2026-12-15 | 官网称免绑卡，兑换页强制绑卡开付费计划；官网称额度一个月，兑换页写永不过期，口径冲突 |
| **[HPC-AI](https://hpc-ai.com/)** | LLM API | 注册送 $2 | 多次核查余额一直 $0.00，交易记录为空 | 否 |  | 2026-12-11 | 注册成功页称已送 $2，实际未到账；邀请码额度名额已满 |
| **[Perplexity Orchestrator API (Flash models)](https://www.perplexity.ai/)** | LLM API | 两个 Flash 模型 $0/1M tokens | 模型确实 $0，但账单文档要求先绑卡并购买 API credits 才能调用 | 是 |  | 2026-12-15 | 免费模型在付费门槛后面 |
| **[Runway](https://runwayml.com)** | 视频 | 一次性 125 免费 credits，不过期，免绑卡 | 2026-12-20 注册并邮箱验证、Free 订阅、没绑卡：credits 显示 0 workspace credits、0 one-time Free plan credits，无用量。宣称的一次性 125 credits 没有到账，原因（可能与反欺诈扣发有关）未证实 | 否 | claimed no expiry · none (one-time, claimed) | 2026-12-20 | 宣称一次性 125 credits，新注册账号实测 0；免费导出带水印、旗舰模型付费（官方口径）；125 credits 真正出现在账号前，不要按它排项目 |
| **[Exa](https://exa.ai/)** | 搜索 | 免费 Starter 计划每月 $10 credits 加 bonus，免绑卡 | 2026-12-20 邮箱验证码注册、没绑卡：Free tier 余额 $0.00，横幅写「To unlock your free credits, add a card」。未建 API key、未测试，也没有绑卡 | 兑换时强制 | locked until a card is added · claimed monthly (locked behind card) | 2026-12-20 | 宣称免绑卡免费 credits，账号却要求绑卡才解锁；绑卡前余额 $0.00；不绑卡就不要把每月 $10 当可领 |

## 🚧 有门槛（绑卡/电话/实名/审核）（14）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[AceCloud](https://acecloud.ai/)** | GPU, 云 | 约 $200 GPU 额度，免绑卡（FAQ） | 要 DigiLocker 个人 KYC 加可退的 INR 1.18 Razorpay 付款（可能要印度支付方式）；7 天与 30 天有效期口径冲突 | 验证扣款 |  | 2026-12-09 | 免绑卡说法与实际 KYC+付款验证不符；有效期口径冲突 |
| **[CloudFerro CREODIAS](https://cloudferro.com/)** | 云, GPU | €250 额度 | 只给企业主体，个人领不了 | 否 |  | 2026-12-08 | 个人领不了 |
| **[Daytona](https://www.daytona.io/)** | 云 | 一次性 $200，免绑卡 | Gmail 邮箱注册被拒；Google 注册卡在电话验证 | 否 |  | 2026-12-08 | 电话验证是实际门槛 |
| **[Deepgram](https://deepgram.com/)** | 语音 | $200 免费额度，免绑卡，不过期 | 邮箱注册多次报 Failed to sign up（过了 reCAPTCHA 也一样），账号很可能没建好 | 否 |  | 2026-12-10 | 注册流程本身可能卡死，Google 注册或找回密码待试 |
| **[E2B](https://e2b.dev/)** | 云, 开发者工具 | $100 免费额度 | 余额 $100.00，2028-01-01 过期，但 API 要先做一次性 $5 绑卡验证才能调 | 验证扣款 | 2028-01-01 | 2026-12-05 | 额度到账但不用卡验证就调不了 API |
| **[LandingAI ADE](https://landing.ai/)** | 开发者工具 | 1,000 免费 credits | 资格已核实：1,000 credits，90 天过期，免绑卡；把文档解析成结构化数据 | 否 | 注册起 90 天 | 2026-12-08 |  |
| **[Microsoft for Startups](https://www.microsoft.com/en-us/startups)** | 云 | 最高 $150,000 额度 | 入门档 $200（90 天），要 LinkedIn 验证和绑卡验证开 Azure；高档位要企业验证和大工作量 | 验证扣款 |  | 2026-12-10 | headline 数字与入门档差三个数量级 |
| **[ModelScope GPU](https://modelscope.cn/)** | GPU | 新用户 36 小时免费 GPU（A10 24GB） | 解锁 GPU 要大陆阿里云账号实名验证；国际账号绑不了 | 否 |  | 2026-12-11 | API 每日次数已改点数制，不是固定 2,000 次 |
| **[Realastic AI](https://realasticai.com/api/free-image-generation-api)** | 图片 | 新账号 100 credits | 资格已查：100 credits，注册起 7 天有效，免绑卡；尚未领取 | 否 | 注册起 7 天 | 2026-12-07 | 注册起 7 天过期，有需求再注册 |
| **[Simafri](https://www.simafri.com/)** | 云 | 项目免费 VPS | 申请制；用真实项目站申请，2026-12-16 被拒（Not selected）；2026-12-17 复核说明项目本身符合计划，只因申请域名为纯数字、难记难分享，可换可读域名重新申请 | 否 |  | 2026-12-18 | 要真实项目申请审核；2026-12-16 申请被拒；复核说明项目本身符合计划，只因申请域名为纯数字、难记难分享，可换可读域名重新申请；明文禁止 proxy/VPN/中继用途；另有开源计划（托管 2 核/4GB/50GB、不要求域名、需认可的开源许可证+活跃项目+真实服务器需求），与 Free VPS 是两个计划 |
| **[Lightning AI](https://lightning.ai/)** | GPU, 云 | Free 计划每月最多 30 free credits，另有免费 CPU Studio | 新注册已重开：2026-12-21 GitHub 登录注册成功、无手机号验证、未绑卡。Free 计划 credits 实测 0，25 free credits 须先加付款方式才能领。免费 Default CPU Studio（4 核、GCP、闲置 10 分钟自动休眠）已创建，但卡在分配机器逾 15 分钟未进入可用状态，RAM/存储未显示。2026-12-22 两次复查卡在登录，Studio 可用状态未核实 | 验证扣款 |  | 2026-12-21 | 25 free credits 须先加付款方式才能领，未绑卡实测 credits 为 0；免费 CPU Studio 创建后卡在分配机器逾 15 分钟未可用，2026-12-22 复查卡在登录、可用状态未核实；Studio 闲置 10 分钟自动休眠；RAM/存储界面未显示数字，未核实 |
| **[raven-1 (LangChain via OpenRouter)](https://docs.langchain.com/langsmith/trajectory-model-openrouter)** | LLM API | beta 期免费至 2027-01-01 00:00 UTC，经 OpenRouter 模型 langchain/raven-1:free 调用 | 2026-12-18 官方文档核实、未亲手注册实测：轨迹评估模型（不是聊天模型），对 agent 轨迹按 1–10 个类型化问题作答并引用证据；需 OpenRouter 账号和 API key，不需要 LangSmith 账号；官方称 :free 变体不要求购买 credits，限 20 次/分钟、50 次/日 | 否 | 2027-01-01 08:00 HKT（beta 免费期截止，官方口径） | 2026-12-18 | 官方口径核实、未亲手注册实测，不能当实测可领；限时免费至 2027-01-01 08:00 HKT，之后收费；用 langchain/raven-1:free 变体，避免误走付费路由；是轨迹评估模型不是聊天模型，走 Decisions API，不是 OpenAI 兼容的 chat completions，普通聊天客户端接不上；免费变体限 20 次/分钟、50 次/日；轨迹上限 500 万 token / 40MB，每请求 1–10 个问题 |
| **[FreeInference](https://freeinference.org/)** | LLM API | 面向研究与教育的免费 OpenAI/Anthropic 兼容 API，免绑卡 | 2026-12-20 提交注册、邮箱已验证，但账号仍待管理员批准：进不了 dashboard、没建 key、额度与调用均未实测。这是哈佛 SEAS 研究服务，非哈佛邮箱须人工审核，注册须同意研究数据收集与去标识化数据可共享发表。额度官方不公布 | 否 | not published · quota not published | 2026-12-20 | 人工审核门槛：邮箱验证不等于批准，验证页「已激活」文案误导；全部 prompt 与回复记录用于研究，去标识化数据可共享发表且可能无法撤回；额度官方不公布（只称 generous），第三方说法互相冲突；尚未获批未实测，批准邮件到之前不要当可用 |
| **[Opper](https://opper.ai/)** | LLM API | playground 与 API 免费 Gemma 模型，免绑卡 | 2026-12-20 邮箱注册、没绑卡，预付余额 $0。playground 选免费 Gemma 4 模型返回「在 Hong Kong 不可用」，免费档在香港用不了，API 调用未亲手实测。目录有 2 个免费 Gemma 4 模型，限额未公布，premium 模型需绑卡 | 否 | none stated · rate limits not published | 2026-12-20 | 免费 Gemma 模型有地区限制：playground 报香港不可用；免费档限额未公布；premium、embeddings、realtime、图片需绑卡，无卡返回 402；余额 $0，免费模型之外都要先设付款 |

## ⌛ 已过期 / 已关闭（4）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[Asari AI](https://asari.ai/pricing)** | LLM API | $100 免费额度 | 2026-12-11 实测到账 $20.00（2026-12-31 过期）；活动已结束，新用户余额 $0、首个请求前至少充值 $10（2026-12-17 官方计费文档核实） | 否 | 2026-12-31 | 2026-12-17 | 实际到账是宣称的五分之一；活动已结束：新用户余额 $0，首个请求前至少充值 $10 |
| **[AI21](https://www.ai21.com/)** | LLM API | 免费试用额度 | 核查时已关闭 | 否 |  | 2026-12-11 |  |
| **[Inception Labs](https://www.inceptionlabs.ai/)** | LLM API | 免费 API | 核查时新注册已关闭 | 否 |  | 2026-12-02 | 新注册关闭 |
| **[Packet.ai](https://packet.ai/token-factory)** | LLM API | 免费推理期 | 免费期 2026-12-16 08:00 HKT 结束；条款把香港列为受限地区 | 否 | 2026-12-16 | 2026-12-16 | 免费期后按 token 扣钱包，Reserved 模型按分钟收费勿误开 |

## 许可

代码 MIT；数据与文档 CC BY 4.0（转载请署名回链）。详见 [LICENSE](LICENSE)。
