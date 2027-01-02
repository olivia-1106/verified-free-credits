# 变更日志

## 2027-01-02

- 更新 Hello、Hark 两条（仍 96 条：实测可领 57、陷阱 7、有门槛 28、已过期 4），四种语言同步。两家 2027-01-02 隔夜补测：标记文件隔夜保留、CSV 隔天记忆召回正确（Hark 文件名、内容、860 字节均对）；Hello hostname 与昨日相同，沙箱未回收或同 ID 恢复无法区分，跨沙箱持久未证，已如实标注。

## 2027-01-01

- 新增 Hello、Hark 两条（现 96 条：实测可领 57、陷阱 7、有门槛 28、已过期 4），四种语言同步。Hello（有门槛）：Google 注册、香港直连、无绑卡，须验手机号且香港号码收不到验证码（美国号码可以）；免费点数只显示百分比、绝对值不公布，2027-01-31 重设，约 6 个任务用 3%，沙箱 2 核/2.0 GiB。Hark（有门槛）：美国代理注册、不绑卡，须验手机号且香港号码收不到验证码（美国号码可以）；免费档每日/每月双上限只显示百分比，约 5 个任务用每日 4%/每月 1%，沙箱 2 核/7.8 GiB。

## 2026-12-31

- 新增 CodeRabbit、Steel 两条（现 94 条：实测可领 57、陷阱 7、有门槛 26、已过期 4），四种语言同步，并修正三处四语口径（Articul8 英文版补信心分数、Google Vids 三版标题补适用账号限定、Junie Lite 三版补「宣称日常使用近乎无限」）。CodeRabbit（实测可领）：GitHub 登录注册免绑卡，Individual Developer/Essentials 每月 50 Carrot credits（$50）账号实测到账、用量 0、2027-01-30 23:40 重置（时区未标），无付款方式、付费用量与多开发者覆盖未启用；只覆盖个人仓库第一个合格私有 PR 作者、启用多开发者付费覆盖会终止免费额度、GitHub App 读写权限与 OSS 训练例外已标注。Steel（实测可领）：邮箱链接注册免绑卡，Launch 一次性 $30 credits 账号实测到账、无付款方式、auto top-up 未开启，账号页未显示到期日（官方称 90 天）；Steel 代理/CAPTCHA/Stealth 须先充值至少 $10 付费 credits 已标注。

## 2026-12-30

- 新增 SnapDeploy、Runta、serv00、KmerHosting 四条（现 92 条：实测可领 55、陷阱 7、有门槛 26、已过期 4），四种语言同步。SnapDeploy（实测可领）：邮箱验证码注册免绑卡，Free Tier $0/forever、100.0 小时剩余、无付款方式，一键 Flask 示例容器实际 RUNNING 且公开 URL 返回页面；约 15 分钟睡眠仅浏览器唤醒、无持久磁盘、US East 单区，首月 free trial 措辞与 Small vCPU 口径冲突已标注。Runta（有门槛）：官网称每 organization 一次性 $50 trial credits 免绑卡，注册后工作区 HIGH DEMAND 排队，$50 是否到账等全部未核实。serv00（有门槛）：波兰非营利免费 FreeBSD 虚拟主机，申请已受理待人工审核，账号未开通、规格未实测，国家列表无 Hong Kong。KmerHosting（有门槛）：免费 LXC VPS 账号页规格与官网一致，但名额已满加入 waitlist，未开通、SSH 未实测。

## 2026-12-29

- 新增 CLōD、Keenable、Inola、treg、Epochal、Devsky 六条（现 88 条：实测可领 54、陷阱 7、有门槛 23、已过期 4），四种语言同步。CLōD（实测可领）：邮箱注册免绑卡，账号每日免费文本 50 次/图片 5 张/视频 3 条，免费视频仅 LTX 2.5。Keenable（实测可领）：Gmail 验证码注册免绑卡，每月 $400 免费额度全额到账（按 $4/1,000 次折算 100,000 次 search/fetch）、2027-01-28 重置。Inola（实测可领）：邮箱注册免绑卡，Cordon mini 每月 15.9M tokens、Decider mini 每月 47.6M tokens，非聊天模型。treg（有门槛）：邮箱验证码注册免绑卡、$1 + free 到账，但 350 次/天等上限只在官网、账号页未确认且未实测调用。Epochal（有门槛）：每月 $10 免费额度账号实测到账，维护者最高 $1,000 额度申请已提交待审核，香港直连被地区限制挡下。Devsky（有门槛）：邮箱注册免绑卡，免费 small 4 vCPU/8GB/30GB 巴黎，但排队第 6,187 位、闲置 30 分钟移除。

## 2026-12-28

- 新增 Freestyle、Railway、Arka (BuildItOmi)、Weeny Cloud 四条（现 82 条：实测可领 51、陷阱 7、有门槛 20、已过期 4），四种语言同步。Freestyle（有门槛）：GitHub 注册免绑卡，账号额度正好是宣称一半（100 vCPU 小时/200 GiB 小时内存/30,000 GiB 小时存储/25GB/5 台），$1 卡验证（称退款、未实测）才翻倍，未建 VM。Railway（有门槛）：ssh railway.new 匿名 VM 两次连接均被拒（Anonymous visitors are limited），未开到 VM，Trial/Free 到账未实测。Arka（实测可领）：邮箱注册免绑卡，1,000,000 免费 tokens 到账（不重置、账号页称不过期），playground 调用成功。Weeny Cloud（有门槛）：S3 5GB 实测在账号内，免费服务器满员排队第 5,651 位无开放日期，Boxing Day 100 台放出时站点报错、登录成功已满。

## 2026-12-27

- 新增 Junie Lite、Siteglade/NuboBot、Uppcoder Spark、Altare、The Vibe Hosting、Extend、Reverhost、AgentWeb、AIEEV Air Cloud 九条（现 78 条：实测可领 50、陷阱 7、有门槛 17、已过期 4），四种语言同步。Junie Lite（实测可领）：邮箱注册免绑卡，Junie CLI 首个请求成功、底层 gpt-6-luna 成本 0，仅限 Air/CLI 非通用 API，到期口径矛盾且地区名单不含香港/澳门/大陆。Siteglade/NuboBot（有门槛）：Starter 免费不绑卡但 credits 0 须自带模型，沙箱实测 4 核/4GiB、只有 /workspace 跨沙箱持久，香港被地区限制、须 App 加支持地区网络，自定义 bot 最多 1 个且 workspace 互不共享。Uppcoder Spark（实测可领）：邮箱注册激活，Billing €0/月无付款方式，1 stack/2GB/2GB/500 CPU 秒每天加每月 1,000 AI credits，未建 stack。Altare（有门槛）：Always Free 配额账号实测一致、绑 Discord 首绑 50 Bolts 到账，但免费 hosting 须手机验证、未实测创建。The Vibe Hosting（有门槛）：匿名创建实测 403、共享出口每网络 2 台名额已满，512MB 常开须手机验证。Extend（实测可领）：工作邮箱注册后 10,000 credits 到账、无付款方式，Gmail 被拒，到期规则未公布。Reverhost（实测可领）：Free plan 配额账号实测一致、无付款方式，beta 单地区、部署未实测。AgentWeb（实测可领）：1,000 次免费动作到账、有效期至 2027-12-27、无付款方式，实际调用未实测。AIEEV Air Cloud（陷阱）：宣称圣诞 $50 credit，注册后余额 0、账号曾被限制、申诉恢复后韩国以外暂停发放且不补发，复查余额仍 0。

## 2026-12-26

- 新增 Crawl4AI Cloud 条目（现 69 条：实测可领 45、陷阱 6、有门槛 14、已过期 4），四种语言同步。2026-12-26 邮箱注册、免绑卡，控制台 Free $0/mo、余额 1,020 credits（每月 1,000 + welcome bonus 20）、2027-01-01 重置、无付款方式，10 请求/分钟、2 并发，正式 API key 已生成（完整值只显示一次）。普通页 0.1 / 真浏览器页 0.8 / 失败不收费为文档宣称，未实测调用；soft launch 额度可变，welcome bonus 按一次性理解。

## 2026-12-23

- 新增 Inferaft、MegaSeek、Gainflow 三条（现 68 条：实测可领 44、陷阱 6、有门槛 14、已过期 4），四种语言同步。Inferaft（陷阱）：定价页宣称无套餐免绑卡每日 5M DeepSeek V4.1 Flash tokens 至 2027-03-30，2026-12-23 Google 注册成功后控制台明示免费名额已被先注册账号占满，No plan、余额 $0、账号内无免费额度，名额是否释放未核实。MegaSeek（实测可领）：2026-12-23 邮箱注册、免绑卡，控制台 Free 计划每日 100,000,000 deepseek-v4.1-flash token 全额到账（00:00 UTC 重置、200K 上下文、10 RPM、3 并发），运营主体不明、第三方网关勿喂私人代码，API key 未新建、调用未实测。Gainflow（实测可领）：2026-12-23 邮箱注册、免绑卡，账号 Credits left 1,000、已用 0；这 1,000 标为 welcome credits，定价页宣称的每月刷新账号内未核实，扣费口径两页冲突、未实测调用。

## 2026-12-22

- 新增 PixAI 条目、Lightning AI 条目更新（现 65 条：实测可领 42、陷阱 5、有门槛 14、已过期 4），四种语言同步。PixAI：2026-12-21 邮箱注册、未绑卡未付费，迎新实测 25,000 credits，19 个公开兑换码实测 11 个成功共 +141,500、8 个失败（1 个达上限、7 个过期），最终余额 166,500（Paid 0）；流传的 30 万+ 与三码各 50,000 说法不成立，积分到期日未显示、未核实。Lightning AI：新注册已重开，2026-12-21 GitHub 登录注册成功、无手机号验证、未绑卡，Free 计划 credits 实测 0（25 free credits 须加付款方式才可领）；免费 Default CPU Studio（4 核、GCP、闲置 10 分钟自动休眠）创建后卡在分配机器逾 15 分钟未可用，2026-12-22 复查卡在登录、可用状态未核实，状态由已过期改为有门槛。

## 2026-12-21

- 新增 PC Place 条目（现 64 条：实测可领 41、陷阱 5、有门槛 13、已过期 5）：2026-12-21 GitHub 登录注册、没绑卡、没进等候名单，账号即时开通，1GB RAM VM 已运行、带桌面（Chrome）与 SSH，当月免费 100 运行小时（每月 1 日重置），只计运行时间、闲置 15 分钟休眠、可桌面/SSH/API 唤醒。10GB 磁盘与 30 天未用删除仅公开宣称、未在账号内核实；API token 注册时只显示一次，重新生成后旧 token 失效；可选升级加卡后同一台 VM 转按分钟计费、每月最多 $2。四种语言同步。

## 2026-12-20

- 批量新增 14 条（现 63 条：实测可领 40、陷阱 5、有门槛 13、已过期 5），均为 2026-12-20 白天逐家核实、晚上一次入库，四种语言同步。实测可领：GrexLabs（免 key 实测可调，但「无限」宣称与自家每 IP 100 次/天限额冲突，且 relay 转手其他免费网关）、Marly Studio（游客免注册 1 小时源视频/周、3 jobs/周，免费导出带水印）、100milionseek（一次性 100M tokens 不刷新，须绑 GitHub 满 30 天或 Telegram，API 未亲手实测）、BazaarLink（agent 接口免邮箱领 key、每日 points 上限 925，两次 chat 因全站共享容量满 429 未调通）、Merkium（账户 $5 余额，文档称免费与 dashboard 标价冲突）、NovAI（Google 登录、$2 欢迎金约 14 天、免费每天 10 次，站内测试 503）、Bolt.new（Free 每月 1M/每日 300K tokens）、Photoroom API（sandbox 每月 1,000 张带水印、Live 免费测 10 张，overview 显示不一致）、Apify（每月 $5 不结转）、Tavily（每月 1,000 credits，基础搜索扣 1）。有门槛：FreeInference（哈佛 SEAS 研究服务，邮箱验证后仍待管理员批准，须同意研究数据收集）、Opper（免费 Gemma 在香港不可用）。陷阱：Runway（宣称一次性 125 credits，实测 0）、Exa（宣称免绑卡每月 $10，实测须绑卡解锁、余额 $0）。

- 新增 BlockRun 条目（现 49 条：实测可领 30、陷阱 3、有门槛 11、已过期 5）：免注册、免 API key、免钱包的免费开源聊天模型，2026-12-20 无鉴权头实测 OpenAI 兼容接口，目录 124 个模型中 9 个免费但只有 2 个标可用，poolside/laguna-xs-2.1 两次调用成功，标可用的 nvidia/nemotron-3.5-lightning 两次 429 容量耗尽；官方文档限额每 IP 10 次/分钟、100 次/小时，未打满实测。网关可能 fallback 到其他免费模型，上游免费档可能用 prompt 改进服务，不要发敏感内容。`verification_method` 新增 `live_api_test`（免注册实际调用），与账号实测、官方文档口径分开。四种语言同步。

## 2026-12-19

- 新增 Arena 条目（现 48 条：实测可领 29、陷阱 3、有门槛 11、已过期 5）：2026-12-19 用邮箱注册、没绑卡、没开付费计划，Chat 模型选择器能选 gpt-6.3-astra-medium 且测试消息得到正常回复，账号页没显示用量上限或上下文长度；只是网页 Chat/Code 使用、不是 API 额度，指定 GPT-6.3 只能选 Medium 一档，Direct 指定模型窗口至 2026-12-22 02:00 HKT 为公告口径、账号页未显示；免费额度非无限，每日 usage credits 从首条 prompt 起算 24 小时窗口、具体总量未公布。四种语言同步。

- README 四种语言各加每日检查的限定说明：本库每天检查一次，两次检查之间发生的金额或规则变化可能被漏掉，CHANGELOG 只记录实际看到的变更、不猜测中间步骤；同时把「every change lands in the changelog」这类说满的措辞改成「实际看到的变更记入 CHANGELOG」口径，四语一致。

## 2026-12-18

- 新增 Hive 与 Chunkify 条目（现 47 条：实测可领 28、陷阱 3、有门槛 11、已过期 5）：Hive 用 Google 登录后 Usage & billing 实测 $20.00 credits 全数到账、Free preview $0、未显示付款方式，本周免费 session 账号显示 10/10，与官网公告及计费文档写的每周 5 个冲突；只有 Google/GitHub 登录账号有这 $20，额度只跑 Gemini 3.8 Flash 与 Claude Haiku 5.5。Chunkify 用 Google 以个人开发者身份注册，Billing 实测 Pay as you go 无月费、余额 $10（Welcome bonus +$10）、无付款方式在档，onboarding 不用填公司信息；定价页与条款称 welcome credit 不过期，Billing 页未显示到期日。四种语言同步。

- 新增 LightCanvas（实测可领）与 raven-1（有门槛）条目，Simafri 条目补开源计划说明（现 45 条：实测可领 26、陷阱 3、有门槛 11、已过期 5）：LightCanvas 邮箱注册后账号页实测每日 10 张免费标准 API 图（文生图与图生图共用、00:00 UTC 重置，网页端图生图另有 3/3），没绑卡，API key 需在账号页自建。raven-1 为 LangChain 轨迹评估模型，经 OpenRouter `langchain/raven-1:free` 限时免费至 2027-01-01 08:00 HKT，官方文档核实、未亲手注册实测，不标实测可领。Simafri 另有开源计划（托管 2 核/4GB/50GB、不要求域名、需认可的开源许可证+活跃项目+真实服务器需求），与 Free VPS 是两个计划。四种语言同步。

- 新增 Google Vids 条目（现 43 条：实测可领 25、陷阱 3、有门槛 10、已过期 5）：官方宣称 2027-01-31 前个人与 Workspace 账号最多免费生成 25 条 AI 视频；账号实测生成前额度 250 秒、生成 1 条 3 秒 720p 视频后 247 秒，没要求绑卡/付款/升级。额度按秒扣，账号页面没写 25 条是每月额度还是活动期总量，未确认；实测账号带 Google AI Plus（官方限额表里与免费个人账号同为 60 秒/月），无套餐免费账号未单独实测。四种语言同步。

## 2026-12-17

- Simafri 条目补充被拒原因：2026-12-17 复核说明项目本身符合计划，只因申请域名为纯数字、难记难分享，可换可读域名重新申请；核实日期更新为 2026-12-17，四种语言同步。

- Asari AI 条目更新：活动已结束，新用户余额 $0、首个请求前至少充值 $10（官方计费文档核实），状态改已过期；2026-12-11 实测到账 $20 的历史记录保留。四种语言同步。

- Simafri 条目更新：申请 2026-12-16 被拒（Not selected），页面未给原因，核实日期更新为 2026-12-16；四种语言同步。

## 2026-12-16

- README 扩为四种语言：简体中文、English、繁體中文（粵語）、日本語，各按本地用语习惯撰写，顶部可切换；译文存 data/i18n.json。

- 首批 42 条实测记录入库：实测可领 25、陷阱避坑 3、有门槛 10、已过期 4。
- 陷阱条目：Archil（兑换强制绑卡）、Perplexity Flash（免费模型在付费门槛后）、
  HPC-AI（宣称 $2 未到账）。
- Packet.ai 免费期结束，标为已过期；Lightning AI、Inception Labs、AI21
  新注册关闭，标为已过期。
