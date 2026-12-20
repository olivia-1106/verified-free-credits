# 变更日志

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
