# 免费额度实测数据库

**简体中文** · [English](README.en.md) · [繁體中文（粵語）](README.zh-TW.md) · [日本語](README.ja.md)

免费云 / GPU / AI API / 开发者工具额度，每条区分「官网宣称」与「账号实测到账」，专记绑卡陷阱、地区限制、电话/实名门槛、到期与签到规则。**本库每日更新**：新平台核实后增补，过期条目标记保留，实际看到的变更记入 CHANGELOG。本库每天检查一次，两次检查之间发生的金额或规则变化可能被漏掉，CHANGELOG 只记录实际看到的变更，不猜测中间步骤。

共 **49** 条 · 实测可领 30 · 陷阱 3 · 有门槛 11 · 已过期 5 · 更新于 2026-12-20

筛选站：[olivia-1106.github.io/verified-free-credits](https://olivia-1106.github.io/verified-free-credits/) · 结构化数据：[`data/offers.json`](data/offers.json) · 变更日志：[`CHANGELOG.md`](CHANGELOG.md)

> 只记录公开条款与实测结论，不提供共享 key、批量注册、多账号或风控绕过。额度随时会变，领取前以官方页面为准。

## ✅ 实测可领（30）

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

## 🪤 陷阱避坑（宣称与实测不符）（3）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[Archil](https://archil.com/holiday-hackathon)** | 云 | 参加 Holiday Hackathon，GitHub/Google 登录送 $100，免绑卡 | 兑换页强制绑卡开 Developer 计划（今日 $0，首月后 $10/月，额度用完按量收费） | 兑换时强制 |  | 2026-12-15 | 官网称免绑卡，兑换页强制绑卡开付费计划；官网称额度一个月，兑换页写永不过期，口径冲突 |
| **[HPC-AI](https://hpc-ai.com/)** | LLM API | 注册送 $2 | 多次核查余额一直 $0.00，交易记录为空 | 否 |  | 2026-12-11 | 注册成功页称已送 $2，实际未到账；邀请码额度名额已满 |
| **[Perplexity Orchestrator API (Flash models)](https://www.perplexity.ai/)** | LLM API | 两个 Flash 模型 $0/1M tokens | 模型确实 $0，但账单文档要求先绑卡并购买 API credits 才能调用 | 是 |  | 2026-12-15 | 免费模型在付费门槛后面 |

## 🚧 有门槛（绑卡/电话/实名/审核）（11）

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
| **[raven-1 (LangChain via OpenRouter)](https://docs.langchain.com/langsmith/trajectory-model-openrouter)** | LLM API | beta 期免费至 2027-01-01 00:00 UTC，经 OpenRouter 模型 langchain/raven-1:free 调用 | 2026-12-18 官方文档核实、未亲手注册实测：轨迹评估模型（不是聊天模型），对 agent 轨迹按 1–10 个类型化问题作答并引用证据；需 OpenRouter 账号和 API key，不需要 LangSmith 账号；官方称 :free 变体不要求购买 credits，限 20 次/分钟、50 次/日 | 否 | 2027-01-01 08:00 HKT（beta 免费期截止，官方口径） | 2026-12-18 | 官方口径核实、未亲手注册实测，不能当实测可领；限时免费至 2027-01-01 08:00 HKT，之后收费；用 langchain/raven-1:free 变体，避免误走付费路由；是轨迹评估模型不是聊天模型，走 Decisions API，不是 OpenAI 兼容的 chat completions，普通聊天客户端接不上；免费变体限 20 次/分钟、50 次/日；轨迹上限 500 万 token / 40MB，每请求 1–10 个问题 |

## ⌛ 已过期 / 已关闭（5）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[Asari AI](https://asari.ai/pricing)** | LLM API | $100 免费额度 | 2026-12-11 实测到账 $20.00（2026-12-31 过期）；活动已结束，新用户余额 $0、首个请求前至少充值 $10（2026-12-17 官方计费文档核实） | 否 | 2026-12-31 | 2026-12-17 | 实际到账是宣称的五分之一；活动已结束：新用户余额 $0，首个请求前至少充值 $10 |
| **[AI21](https://www.ai21.com/)** | LLM API | 免费试用额度 | 核查时已关闭 | 否 |  | 2026-12-11 |  |
| **[Inception Labs](https://www.inceptionlabs.ai/)** | LLM API | 免费 API | 核查时新注册已关闭 | 否 |  | 2026-12-02 | 新注册关闭 |
| **[Lightning AI](https://lightning.ai/)** | GPU, 云 | 免费 GPU studios | 核查时新注册已关闭 | 否 |  | 2026-12-02 | 新注册关闭 |
| **[Packet.ai](https://packet.ai/token-factory)** | LLM API | 免费推理期 | 免费期 2026-12-16 08:00 HKT 结束；条款把香港列为受限地区 | 否 | 2026-12-16 | 2026-12-16 | 免费期后按 token 扣钱包，Reserved 模型按分钟收费勿误开 |

## 许可

代码 MIT；数据与文档 CC BY 4.0（转载请署名回链）。详见 [LICENSE](LICENSE)。
