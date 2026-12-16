#!/usr/bin/env python3
"""Build README.md, README.en.md and index.html from data/offers.json.

Single source of truth is data/offers.json. Run after every data edit:
    python3 scripts/build.py
"""
import html
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "offers.json").read_text(encoding="utf-8"))
OFFERS = DATA["offers"]
UPDATED = DATA.get("updated", "")

STATUS_ZH = {
    "verified": "✅ 实测可领",
    "trap": "🪤 陷阱避坑（宣称与实测不符）",
    "gated": "🚧 有门槛（绑卡/电话/实名/审核）",
    "expired": "⌛ 已过期 / 已关闭",
    "unverified": "❔ 未核实",
}
STATUS_EN = {
    "verified": "✅ Verified claimable",
    "trap": "🪤 Traps (claim vs reality)",
    "gated": "🚧 Gated (card / phone / identity / review)",
    "expired": "⌛ Expired / closed",
    "unverified": "❔ Unverified",
}
CARD_ZH = {"no": "否", "yes": "是", "at_redemption": "兑换时强制",
           "verification_hold": "验证扣款"}
CARD_EN = {"no": "No", "yes": "Yes", "at_redemption": "Forced at redemption",
           "verification_hold": "Verification hold"}


def esc(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def table(offers, lang):
    if lang == "zh":
        head = "| 名称 | 品类 | 官网宣称 | 实测结果 | 绑卡 | 到期/刷新 | 核实 | 坑 |\n|---|---|---|---|---|---|---|---|\n"
    else:
        head = "| Name | Category | Claimed | Verified reality | Card | Expiry / renewal | Checked | Pitfalls |\n|---|---|---|---|---|---|---|---|\n"
    rows = []
    for o in offers:
        card = (CARD_ZH if lang == "zh" else CARD_EN).get(o.get("card_required", ""), "")
        expiry = o.get("expiry") or o.get("renewal") or ""
        if o.get("expiry") and o.get("renewal"):
            expiry = f"{o['expiry']} · {o['renewal']}"
        name = (f"**[{esc(o['name'])}]({o['source_url']})**"
                if o.get("source_url") else f"**{esc(o['name'])}**")
        cells = [name, ", ".join(o["category"]),
                 esc(o.get("offer_claimed")), esc(o.get("offer_verified")),
                 card, esc(expiry), o.get("verified_date", "")]
        if lang == "zh":
            cells.append(esc("；".join(o.get("pitfalls", []))))
        else:
            cells.append(esc("; ".join(o.get("pitfalls_en", []))))
        rows.append("| " + " | ".join(cells) + " |")
    return head + "\n".join(rows) + "\n"


def readme(lang):
    counts = Counter(o["status"] for o in OFFERS)
    titles = STATUS_ZH if lang == "zh" else STATUS_EN
    if lang == "zh":
        out = [
            "# 免费额度实测数据库\n",
            "免费云 / GPU / AI API / 开发者工具额度，每条区分「官网宣称」与"
            "「账号实测到账」，专记绑卡陷阱、地区限制、电话/实名门槛、"
            "到期与签到规则。\n",
            f"共 **{len(OFFERS)}** 条 · 实测可领 {counts['verified']} · "
            f"陷阱 {counts['trap']} · 有门槛 {counts['gated']} · "
            f"已过期 {counts['expired']} · 更新于 {UPDATED}\n",
            "筛选站：[olivia-1106.github.io/verified-free-credits]"
            "(https://olivia-1106.github.io/verified-free-credits/) · 结构化数据："
            "[`data/offers.json`](data/offers.json) · 变更日志："
            "[`CHANGELOG.md`](CHANGELOG.md) · "
            "[English](README.en.md)\n",
            "> 只记录公开条款与实测结论，不提供共享 key、批量注册、"
            "多账号或风控绕过。额度随时会变，领取前以官方页面为准。\n",
        ]
    else:
        out = [
            "# Verified Free Credits\n",
            "Free cloud, GPU, AI API and dev-tool credits — every entry "
            "separates the landing-page claim from what actually lands in "
            "the account, with card traps, region limits, phone/identity "
            "gates, expiry and check-in rules.\n",
            f"**{len(OFFERS)}** entries · verified {counts['verified']} · "
            f"traps {counts['trap']} · gated {counts['gated']} · "
            f"expired {counts['expired']} · updated {UPDATED}\n",
            "Filterable site: [olivia-1106.github.io/verified-free-credits]"
            "(https://olivia-1106.github.io/verified-free-credits/) · structured "
            "data: [`data/offers.json`](data/offers.json) · changelog: "
            "[`CHANGELOG.md`](CHANGELOG.md) · [简体中文](README.md)\n",
            "> Public terms and first-hand verification only. No shared "
            "keys, bulk sign-ups, multi-accounting or risk-control "
            "bypasses. Offers change anytime; check the official page "
            "before claiming.\n",
        ]
    for status in ["verified", "trap", "gated", "expired", "unverified"]:
        group = [o for o in OFFERS if o["status"] == status]
        if group:
            out.append(f"## {titles[status]}（{len(group)}）\n" if lang == "zh"
                       else f"## {titles[status]} ({len(group)})\n")
            out.append(table(group, lang))
    if lang == "zh":
        out.append("## 许可\n\n代码 MIT；数据与文档 CC BY 4.0（转载请署名回链）。"
                   "详见 [LICENSE](LICENSE)。\n")
    else:
        out.append("## License\n\nCode: MIT. Data and documentation: "
                   "CC BY 4.0 (attribution with a link back). "
                   "See [LICENSE](LICENSE).\n")
    return "\n".join(out)


def index_html():
    data_js = json.dumps(OFFERS, ensure_ascii=False)
    cats = sorted({c for o in OFFERS for c in o["category"]})
    cat_opts = "".join(f'<option value="{c}">{c}</option>' for c in cats)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>免费额度实测数据库 · Verified Free Credits</title>
<meta name="description" content="{len(OFFERS)} 家免费云 / GPU / AI API / 开发者工具额度实测：官网宣称 vs 账号实测到账，绑卡陷阱、地区限制、到期与签到规则。">
<link rel="canonical" href="https://olivia-1106.github.io/verified-free-credits/">
<meta property="og:type" content="website">
<meta property="og:title" content="免费额度实测数据库 · Verified Free Credits">
<meta property="og:description" content="Claimed vs verified free cloud, GPU and AI credits — card traps, region limits, expiry and check-in rules.">
<meta property="og:url" content="https://olivia-1106.github.io/verified-free-credits/">
<meta name="twitter:card" content="summary">
<style>
:root {{ color-scheme: light dark; --bg:#fff; --fg:#1a1a1a; --muted:#666;
  --card:#f6f6f6; --line:#ddd; --accent:#2563eb; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#111; --fg:#eee;
  --muted:#aaa; --card:#1c1c1c; --line:#333; --accent:#60a5fa; }} }}
* {{ box-sizing: border-box; }}
body {{ margin:0; padding:24px 16px 64px; background:var(--bg); color:var(--fg);
  font-family: system-ui, -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; }}
main {{ max-width: 960px; margin: 0 auto; }}
h1 {{ font-size: 28px; margin: 0 0 8px; }}
.sub {{ color: var(--muted); margin: 0 0 20px; line-height: 1.6; }}
.filters {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:16px; }}
select, input {{ padding:8px 10px; border:1px solid var(--line); border-radius:8px;
  background:var(--card); color:var(--fg); font-size:14px; }}
input {{ flex:1; min-width:180px; }}
.count {{ color:var(--muted); font-size:14px; margin-bottom:12px; }}
.card {{ border:1px solid var(--line); border-radius:12px; padding:14px 16px;
  margin-bottom:10px; background:var(--card); }}
.card h2 {{ font-size:17px; margin:0 0 6px; display:inline; }}
.badge {{ font-size:12px; padding:2px 8px; border-radius:999px; margin-left:8px;
  border:1px solid var(--line); color:var(--muted); white-space:nowrap; }}
.meta {{ color:var(--muted); font-size:13px; margin:4px 0; }}
.claim {{ color:var(--muted); font-size:14px; margin:6px 0 2px; }}
.real {{ font-size:14px; margin:2px 0; line-height:1.55; }}
.pit {{ color:#d97706; font-size:13px; margin:6px 0 0; line-height:1.55; }}
</style>
</head>
<body>
<main>
<h1>免费额度实测数据库</h1>
<p class="sub">免费云 / GPU / AI API / 开发者工具额度：官网宣称 vs 账号实测到账，
绑卡陷阱、地区限制、到期与签到规则。更新于 {html.escape(UPDATED)}，共 {len(OFFERS)} 条。
领取前以官方页面为准。</p>
<div class="filters">
<select id="status"><option value="">全部状态</option>
<option value="verified">✅ 实测可领</option><option value="trap">🪤 陷阱避坑</option>
<option value="gated">🚧 有门槛</option><option value="expired">⌛ 已过期</option></select>
<select id="cat"><option value="">全部品类</option>{cat_opts}</select>
<select id="card"><option value="">绑卡不限</option>
<option value="no">免绑卡</option><option value="yes">要绑卡</option></select>
<input id="q" type="search" placeholder="搜索名称、模型、坑…">
</div>
<div class="count" id="count"></div>
<div id="list"></div>
</main>
<script>
const OFFERS = {data_js};
const STATUS = {{verified:"✅ 实测可领", trap:"🪤 陷阱", gated:"🚧 有门槛",
  expired:"⌛ 已过期", unverified:"❔ 未核实"}};
const CARD = {{no:"免绑卡", yes:"要绑卡", at_redemption:"兑换时强制绑卡",
  verification_hold:"验证扣款"}};
const $ = id => document.getElementById(id);
function render() {{
  const s=$("status").value, c=$("cat").value, card=$("card").value,
        q=$("q").value.trim().toLowerCase();
  const rows = OFFERS.filter(o =>
    (!s || o.status===s) && (!c || o.category.includes(c)) &&
    (!card || (card==="no" ? o.card_required==="no" : o.card_required!=="no")) &&
    (!q || JSON.stringify(o).toLowerCase().includes(q)));
  $("count").textContent = rows.length + " / " + OFFERS.length + " 条";
  $("list").innerHTML = rows.map(o => `
    <article class="card">
      <h2>${{o.source_url ? `<a href="${{o.source_url}}" target="_blank" rel="noopener">${{o.name}}</a>` : o.name}}</h2><span class="badge">${{STATUS[o.status]||o.status}}</span>
      <span class="badge">${{CARD[o.card_required]||""}}</span>
      <p class="meta">${{o.category.join(" · ")}}${{o.expiry ? " · 到期 "+o.expiry : ""}}${{o.renewal ? " · "+o.renewal : ""}} · 核实 ${{o.verified_date||""}}</p>
      <p class="claim">宣称：${{o.offer_claimed||""}}</p>
      <p class="real">实测：${{o.offer_verified||""}}</p>
      ${{(o.pitfalls||[]).length ? `<p class="pit">⚠ ${{o.pitfalls.join("；")}}</p>` : ""}}
    </article>`).join("");
}}
["status","cat","card","q"].forEach(id => $(id).addEventListener("input", render));
render();
</script>
</body>
</html>
"""


def main():
    (ROOT / "README.md").write_text(readme("zh"), encoding="utf-8")
    (ROOT / "README.en.md").write_text(readme("en"), encoding="utf-8")
    (ROOT / "index.html").write_text(index_html(), encoding="utf-8")
    print(f"built README.md, README.en.md, index.html from {len(OFFERS)} offers")


if __name__ == "__main__":
    main()
