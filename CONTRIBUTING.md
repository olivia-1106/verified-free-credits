# 投稿与纠错

欢迎 PR 新增条目或纠错。数据唯一源是 `data/offers.json`，改完运行
`python3 scripts/build.py` 重新生成 README 与筛选站。

## 收录标准

1. **实测优先**：进账号控制台看到额度到账（`verification_method: account`），
   或免注册服务实际调用成功（`live_api_test`），才可标 `verified`；
   只看官网的标 `unverified` 或在 `verification_method` 写 `official_docs`。
2. **宣称与实测分开写**：`offer_claimed` 是官网口径，
   `offer_verified` 是账号里实际看到的；两者不符的标 `trap` 并写清坑。
3. **必填字段**：`id`、`name`、`category`、`status`、`card_required`、
   `verified_date`、`verification_method`。
4. **地区与门槛**：绑卡、电话、实名、地区限制（尤其香港/大陆）如实标注。
5. **失效不删**：过期或关闭的改 `status: expired` 并在 CHANGELOG 记一笔。

## 红线

- 不提交个人邮箱、账号 ID、API key、个人余额等隐私信息；
  截图证据请先打码。
- 不收共享 key、批量注册、多账号薅额度、风控绕过类内容。
- 不带 affiliate/推广链接；官方链接用裸链接。
