# 免费额度实测数据库

免费云 / GPU / AI API / 开发者工具额度，每条区分「官网宣称」与「账号实测到账」，专记绑卡陷阱、地区限制、电话/实名门槛、到期与签到规则。

共 **42** 条 · 实测可领 25 · 陷阱 3 · 有门槛 10 · 已过期 4 · 更新于 2026-12-16

筛选站：[olivia-1106.github.io/verified-free-credits](https://olivia-1106.github.io/verified-free-credits/) · 结构化数据：[`data/offers.json`](data/offers.json) · 变更日志：[`CHANGELOG.md`](CHANGELOG.md) · [English](README.en.md)

> 只记录公开条款与实测结论，不提供共享 key、批量注册、多账号或风控绕过。额度随时会变，领取前以官方页面为准。

## ✅ 实测可领（25）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[AgentRouter](https://agentrouter.org)** | llm-api, checkin | Daily check-in credit | $25 per daily check-in (logout/login once); only 2 models available; idle accounts may have credit reclaimed | 否 | daily check-in | 2026-12-16 | 模型只有 2 个，写错模型名报 503；长期闲置额度可能被回收 |
| **[Articul8 Bivia](https://app.articul8.ai/plan)** | llm-api | 1B free tokens | 1.0B free tokens (not 10B), expires in 90 days; Bivia is a decision model returning typed decisions, not a chat model | 否 | 90 days from sign-up | 2026-12-06 | 是决策模型不是聊天模型；key 只显示一次 |
| **[Asari AI](https://asari.ai/pricing)** | llm-api | $100 free credit | $20.00 credited, expires 2026-12-31; one model only (DeepSeek V4.1 Flash) | 否 | 2026-12-31 | 2026-12-11 | 实际到账是宣称的五分之一 |
| **[Cloady](https://cloady.com/)** | cloud | Free app hosting | Free tier: 10GB traffic/month, 1M HTTP requests, 4 CPU-hours, 360 GB-hours RAM; long-term free regions only Germany EU1, US East, US West | 否 | monthly, resets 1st UTC | 2026-12-02 | 7 天没流量自动暂停，要手动重启；超规格上限整个 workspace 变付费；只有一个免费 workspace，勿删 |
| **[Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/)** | llm-api, cloud | Free tier neurons daily | Free daily neuron allowance on free plan | 否 | daily | 2026-12-02 |  |
| **[Cohere](https://dashboard.cohere.com/api-keys)** | llm-api | Trial key | 1,000 API calls/month, chat 20 RPM per model, non-commercial only | 否 | monthly | 2026-12-05 | 仅非商业用途 |
| **[Firecrawl](https://www.firecrawl.dev/)** | search, devtool | 1,000 credits/month free | 1,025 credits on account (1,000 plan + 25 bonus), refreshes monthly, no card | 否 | monthly | 2026-12-15 | Smart Upgrade 默认关，勿误开自动升级 |
| **[Freebuff](https://freebuff.com/)** | llm-api, devtool | 30 free hours per day | Hong Kong accounts get 5 hours/day, refilling 16:00 HKT; allowance varies by connection region | 否 | daily | 2026-12-12 | 地区决定额度，香港只有宣称的六分之一；额度随连接出口变化，未锁定 |
| **[Gamma](https://gamma.app/)** | devtool, image | Free plan credits | 400 credits, no refresh; max 10 slides per deck; exports carry watermark | 否 |  | 2026-12-06 | 额度不刷新，用完靠推荐或升级 |
| **[GitHub Codespaces](https://github.com/features/codespaces)** | cloud, devtool | Free tier for personal accounts | 120 core-hours/month + 15 GB-month storage (2-core machine ≈ 60h/month), $0 spending limit by default, no card | 否 | monthly | 2026-12-13 | 用完停机省额度，闲置默认 30 分钟停机；不适合 24 小时常驻 |
| **[GitHub Copilot Free](https://github.com/features/copilot)** | devtool | Free Copilot tier | Copilot Free available; Copilot Student requires student status | 否 |  | 2026-12-07 | 学生版要学生身份核验 |
| **[Gladia](https://www.gladia.io/)** | voice | €50 free credit | €50 credited, no card (async transcription roughly 312 hours on Solaria-3) | 否 |  | 2026-12-07 |  |
| **[Google Colab](https://colab.research.google.com/)** | gpu, cloud | Free GPU notebooks | Free tier with weekly GPU quota (about 30h/week observed) and TPU quota; identity verification only needed for some competitions/TPU | 否 | weekly quota | 2026-11-22 | GPU 型号和时长随负载浮动 |
| **[Groq](https://console.groq.com/keys)** | llm-api | Free plan | Free forever, no card; per-model limits e.g. Qwen3.8-27B 30 RPM / 1,000 RPD / 8K TPM / 200K TPD | 否 |  | 2026-12-11 | 邮箱魔法链接易过期，Google 登录更稳 |
| **[Hugging Face ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu)** | gpu | Free GPU for Spaces | Free ZeroGPU quota for Spaces on free account | 否 |  | 2026-12-02 | 配额按日计，热门时段排队 |
| **[Jina AI](https://jina.ai/api-dashboard/key-manager/)** | search, llm-api | 10,000,000 free tokens | 10M tokens verified; 100 RPM / 100K TPM; non-commercial only | 否 |  | 2026-12-05 | 仅非商业用途；完整 key 只在创建时显示 |
| **[Kaggle](https://www.kaggle.com/)** | gpu, cloud | Free GPU notebooks | Free GPU/TPU notebook quota with Google account sign-in | 否 | weekly quota | 2026-11-22 |  |
| **[Oumi](https://oumi.ai/)** | llm-api | $50 new-user credit | $25 with personal email ($50 needs company email), valid to 2027-03-11 | 否 | 2027-03-11 | 2026-12-11 | 个人邮箱只有一半 |
| **[Prized](https://prized.dev/dashboard)** | cloud | $30 free credit | $30 one-time credit credited; Nano dev box 2 vCPU / 2GB / 40GB at $0.014/hour, auto-pauses after 2h idle | 否 |  | 2026-12-04 | 额度约 3 个月量级，无明确日历到期日 |
| **[Simular Box](https://box.simular.ai/)** | cloud | Free cloud computer | Free plan $0, one-time 5,000 credits; actual machine 2 cores / 3.8Gi RAM / 20G disk; sleeps when idle, deleted after 14 idle days | 否 |  | 2026-12-12 | 实测规格低于预期宣传；闲置 14 天删除，要定期唤醒 |
| **[SubQ Savant](https://console.subq.ai/)** | llm-api | $15 promotional credit | $15.00 credit balance verified in billing; 4M-context preview model available | 否 |  | 2026-12-04 | 到期日页面未显示 |
| **[Tabstack](https://tabstack.ai/pricing)** | search, devtool | 10,000 trial credits | 10,000 credits credited, no card, auto-recharge off; extract 10 credits, research 250/action | 否 |  | 2026-12-11 | Research 一个任务可能跑多个 action，消耗比标价高 |
| **[TestMu Embody](https://www.testmuai.com/)** | devtool | 5,000 free credits (docs) | 1,000 complementary credits, expires 2027-01-01; free plan 1 parallel session, 30 min max | 否 | 2027-01-01 | 2026-12-16 | 实际到账 1,000 不是文档的 5,000；另有 500 credits 要连接首个 agent 才解锁，未核实 |
| **[Veida](https://veida.ai/)** | image, checkin | Free image generation credits | Image v1 unlimited at 0 credits; other models cost credits; daily check-in adds credits with streak bonuses | 否 | daily check-in | 2026-12-16 | 宣称的 172 是首月累计上限，不是注册即到账 |
| **[VoidAI](https://voidai.app/dashboard/keys)** | llm-api | 125,000 free credits daily | 125,000 credits/day credited, free plan never expires, unused credits can roll into Vault (cap 250,000) | 否 | daily | 2026-12-12 | Claude 访问要付费订阅等条件，免费档够不着 |

## 🪤 陷阱避坑（宣称与实测不符）（3）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[Archil](https://archil.com/holiday-hackathon)** | cloud | Join the Holiday Hackathon, log in with GitHub/Google, get $100 credit, no card | Redemption page forces a card-backed Developer plan ($0 today, $10/month after first month, usage billed after credit) | 兑换时强制 |  | 2026-12-15 | 官网称免绑卡，兑换页强制绑卡开付费计划；官网称额度一个月，兑换页写永不过期，口径冲突 |
| **[HPC-AI](https://hpc-ai.com/)** | llm-api | $2 free credit on sign-up | Balance stayed $0.00 across repeated checks; transaction history empty | 否 |  | 2026-12-11 | 注册成功页称已送 $2，实际未到账；邀请码额度名额已满 |
| **[Perplexity Orchestrator API (Flash models)](https://www.perplexity.ai/)** | llm-api | Two Flash models at $0 per 1M tokens | Models are $0, but billing docs require a card on file and purchased API credits before any API access | 是 |  | 2026-12-15 | 免费模型在付费门槛后面 |

## 🚧 有门槛（绑卡/电话/实名/审核）（10）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[AceCloud](https://acecloud.ai/)** | gpu, cloud | About $200 GPU credit, no card (FAQ) | Requires DigiLocker personal KYC and a refundable INR 1.18 Razorpay payment that may need an Indian payment method; 7-day vs 30-day validity inconsistency | 验证扣款 |  | 2026-12-09 | 免绑卡说法与实际 KYC+付款验证不符；有效期口径冲突 |
| **[CloudFerro CREODIAS](https://cloudferro.com/)** | cloud, gpu | €250 credit | Business-entity offer, not applicable to individuals | 否 |  | 2026-12-08 | 个人领不了 |
| **[Daytona](https://www.daytona.io/)** | cloud | $200 one-time credit, no card | Gmail email registration rejected; Google sign-up paused at phone verification | 否 |  | 2026-12-08 | 电话验证是实际门槛 |
| **[Deepgram](https://deepgram.com/)** | voice | $200 free credit, no card, no expiry | Email sign-up repeatedly failed with 'Failed to sign up' even after reCAPTCHA; account likely never created | 否 |  | 2026-12-10 | 注册流程本身可能卡死，Google 注册或找回密码待试 |
| **[E2B](https://e2b.dev/)** | cloud, devtool | $100 free credit | $100.00 balance, expires 2028-01-01, but API blocked until a one-time $5 card verification | 验证扣款 | 2028-01-01 | 2026-12-05 | 额度到账但不用卡验证就调不了 API |
| **[LandingAI ADE](https://landing.ai/)** | devtool | 1,000 free credits | Eligibility verified: 1,000 credits, 90-day expiry, no card; document parsing to structured data | 否 | 90 days from sign-up | 2026-12-08 |  |
| **[Microsoft for Startups](https://www.microsoft.com/en-us/startups)** | cloud | Up to $150,000 credits | Entry tier is $200 (90 days) with LinkedIn verification and card verification to open Azure; top tiers need business verification and large workloads | 验证扣款 |  | 2026-12-10 | headline 数字与入门档差三个数量级 |
| **[ModelScope GPU](https://modelscope.cn/)** | gpu | 36 free GPU hours (A10 24GB) for new users | Unlocking GPU requires a mainland China Alibaba Cloud account with real-name verification; international accounts cannot bind | 否 |  | 2026-12-11 | API 每日次数已改点数制，不是固定 2,000 次 |
| **[Realastic AI](https://realasticai.com/api/free-image-generation-api)** | image | 100 credits for new accounts | Eligibility checked: 100 credits valid 7 days from registration, no card; not yet claimed | 否 | 7 days from registration | 2026-12-07 | 注册起 7 天过期，有需求再注册 |
| **[Simafri](https://www.simafri.com/)** | cloud | Free VPS for projects | Application-based; status remained 'In preparation' after applying with a real project site | 否 |  | 2026-12-13 | 要真实项目申请审核；明文禁止 proxy/VPN/中继用途 |

## ⌛ 已过期 / 已关闭（4）

| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |
|---|---|---|---|---|---|---|---|
| **[AI21](https://www.ai21.com/)** | llm-api | Free trial credits | Found closed at check time | 否 |  | 2026-12-11 |  |
| **[Inception Labs](https://www.inceptionlabs.ai/)** | llm-api | Free API access | New sign-ups closed at check time | 否 |  | 2026-12-02 | 新注册关闭 |
| **[Lightning AI](https://lightning.ai/)** | gpu, cloud | Free GPU studios | New sign-ups closed at check time | 否 |  | 2026-12-02 | 新注册关闭 |
| **[Packet.ai](https://packet.ai/token-factory)** | llm-api | Free inference period | Free period ended 2026-12-16 08:00 HKT; Hong Kong listed as restricted region in terms | 否 | 2026-12-16 | 2026-12-16 | 免费期后按 token 扣钱包，Reserved 模型按分钟收费勿误开 |

## 许可

代码 MIT；数据与文档 CC BY 4.0（转载请署名回链）。详见 [LICENSE](LICENSE)。
