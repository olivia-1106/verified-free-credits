#!/usr/bin/env python3
"""Build the four READMEs and index.html from data/offers.json + data/i18n.json.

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


I18N = json.loads((ROOT / "data" / "i18n.json").read_text(encoding="utf-8"))

# Four README languages, each written in its own idiom (not literal
# translations): Simplified Chinese (mainland usage), English,
# Traditional Chinese with written Cantonese (Hong Kong usage), Japanese.
LANGS = {
    "zh": {
        "file": "README.md", "label": "简体中文",
        "title": "免费额度实测数据库",
        "intro": "免费云 / GPU / AI API / 开发者工具额度，每条区分「官网宣称」与「账号实测到账」，专记绑卡陷阱、地区限制、电话/实名门槛、到期与签到规则。**本库每日更新**：新平台核实后增补，过期条目标记保留，实际看到的变更记入 CHANGELOG。本库每天检查一次，两次检查之间发生的金额或规则变化可能被漏掉，CHANGELOG 只记录实际看到的变更，不猜测中间步骤。",
        "stats": "共 **{n}** 条 · 实测可领 {v} · 陷阱 {t} · 有门槛 {g} · 已过期 {e} · 更新于 {u}",
        "site": "筛选站", "data": "结构化数据", "changelog": "变更日志",
        "note": "只记录公开条款与实测结论，不提供共享 key、批量注册、多账号或风控绕过。额度随时会变，领取前以官方页面为准。",
        "head": ["名称", "品类", "官网宣称", "实测结果", "绑卡", "到期/刷新", "核实", "坑"],
        "status": {"verified": "✅ 实测可领", "trap": "🪤 陷阱避坑（宣称与实测不符）",
                   "gated": "🚧 有门槛（绑卡/电话/实名/审核）", "expired": "⌛ 已过期 / 已关闭",
                   "unverified": "❔ 未核实"},
        "card": {"no": "否", "yes": "是", "at_redemption": "兑换时强制", "verification_hold": "验证扣款"},
        "cat": {"llm-api": "LLM API", "cloud": "云", "gpu": "GPU", "devtool": "开发者工具",
                "search": "搜索", "image": "图片", "voice": "语音", "checkin": "签到", "video": "视频",
                "coding": "编程", "api": "API"},
        "when": {"7 days from registration": "注册起 7 天", "90 days from sign-up": "注册起 90 天",
                 "daily": "每日刷新", "daily check-in": "每日签到", "monthly": "每月刷新",
                 "monthly, resets 1st UTC": "每月 1 日 UTC 重置", "weekly quota": "每周配额",
                 "2027-01-31 (offer end, claimed)": "2027-01-31（活动截止，官方宣称）",
                 "2027-01-01 08:00 HKT (beta free period end, official)": "2027-01-01 08:00 HKT（beta 免费期截止，官方口径）",
                 "no expiry (claimed)": "不过期（官方宣称）",
                 "2026-12-22 02:00 HKT (Direct model selection, announced; not shown in account)": "2026-12-22 02:00 HKT（Direct 指定模型，公告口径；账号页未显示）",
                 "daily usage credits (amount undisclosed)": "每日 usage credits（总量未公布）"},
        "license": "## 许可\n\n代码 MIT；数据与文档 CC BY 4.0（转载请署名回链）。详见 [LICENSE](LICENSE)。\n",
        "sep": "；",
    },
    "en": {
        "file": "README.en.md", "label": "English",
        "title": "Verified Free Credits",
        "intro": "Free cloud, GPU, AI API and dev-tool credits — every entry separates the landing-page claim from what actually lands in the account, with card traps, region limits, phone/identity gates, expiry and check-in rules. **Updated daily**: new offers are added as they are verified, expired ones stay listed and marked, and changes actually seen are recorded in the changelog. This database is checked once a day, so amount or rule changes that happen between checks may be missed; the changelog records only changes actually seen and does not guess at intermediate steps.",
        "stats": "**{n}** entries · verified {v} · traps {t} · gated {g} · expired {e} · updated {u}",
        "site": "Filterable site", "data": "structured data", "changelog": "changelog",
        "note": "Public terms and first-hand verification only. No shared keys, bulk sign-ups, multi-accounting or risk-control bypasses. Offers change anytime; check the official page before claiming.",
        "head": ["Name", "Category", "Claimed", "Verified reality", "Card", "Expiry / renewal", "Checked", "Pitfalls"],
        "status": {"verified": "✅ Verified claimable", "trap": "🪤 Traps (claim vs reality)",
                   "gated": "🚧 Gated (card / phone / identity / review)", "expired": "⌛ Expired / closed",
                   "unverified": "❔ Unverified"},
        "card": {"no": "No", "yes": "Yes", "at_redemption": "Forced at redemption",
                 "verification_hold": "Verification hold"},
        "cat": {},
        "when": {},
        "license": "## License\n\nCode: MIT. Data and documentation: CC BY 4.0 (attribution with a link back). See [LICENSE](LICENSE).\n",
        "sep": "; ",
    },
    "zht": {
        "file": "README.zh-TW.md", "label": "繁體中文（粵語）",
        "title": "免費額度實測資料庫",
        "intro": "免費雲端 / GPU / AI API / 開發者工具額度，每條都分清楚「官網點講」同「帳戶實際到帳」，專記綁卡陷阱、地區限制、電話/實名門檻、到期同簽到規則。唔好淨係信宣傳，要睇實測。**呢個庫每日更新**：新平台核實完就加，過期嘅會標明保留，實際見到嘅變更會記入 CHANGELOG。呢個庫每日檢查一次，兩次檢查之間發生嘅金額或者規則變化可能漏咗，CHANGELOG 只記錄實際見到嘅變更，唔會估中間步驟。",
        "stats": "共 **{n}** 條 · 實測領到 {v} · 陷阱 {t} · 有門檻 {g} · 已過期 {e} · 更新於 {u}",
        "site": "篩選站", "data": "結構化數據", "changelog": "變更記錄",
        "note": "只記公開條款同實測結果，唔提供共享 key、批量註冊、多帳戶或者繞風控。額度隨時會變，領之前以官方頁面為準。",
        "head": ["名稱", "類別", "官網宣稱", "實測結果", "綁卡", "到期/刷新", "核實", "伏位"],
        "status": {"verified": "✅ 實測領到", "trap": "🪤 陷阱避伏（講一套做一套）",
                   "gated": "🚧 有門檻（綁卡/電話/實名/審核）", "expired": "⌛ 已過期 / 已閂",
                   "unverified": "❔ 未核實"},
        "card": {"no": "唔使", "yes": "要", "at_redemption": "兌換時強制", "verification_hold": "驗證扣款"},
        "cat": {"llm-api": "LLM API", "cloud": "雲端", "gpu": "GPU", "devtool": "開發者工具",
                "search": "搜尋", "image": "圖片", "voice": "語音", "checkin": "簽到", "video": "影片",
                "coding": "編程", "api": "API"},
        "when": {"7 days from registration": "註冊起 7 日", "90 days from sign-up": "註冊起 90 日",
                 "daily": "每日刷新", "daily check-in": "每日簽到", "monthly": "每月刷新",
                 "monthly, resets 1st UTC": "每月 1 號 UTC 重置", "weekly quota": "每週配額",
                 "2027-01-31 (offer end, claimed)": "2027-01-31（活動截止，官方宣稱）",
                 "2027-01-01 08:00 HKT (beta free period end, official)": "2027-01-01 08:00 HKT（beta 免費期截止，官方口徑）",
                 "no expiry (claimed)": "唔過期（官方宣稱）",
                 "2026-12-22 02:00 HKT (Direct model selection, announced; not shown in account)": "2026-12-22 02:00 HKT（Direct 指定模型，公告口徑；帳戶頁冇顯示）",
                 "daily usage credits (amount undisclosed)": "每日 usage credits（總量未公布）"},
        "license": "## 授權\n\n程式碼 MIT；數據同文件 CC BY 4.0（轉載請署名回鏈）。詳見 [LICENSE](LICENSE)。\n",
        "sep": "；",
    },
    "ja": {
        "file": "README.ja.md", "label": "日本語",
        "title": "無料クレジット実測データベース",
        "intro": "無料のクラウド / GPU / AI API / 開発者ツール向けクレジットを、公式サイトの宣伝文句と、実際にアカウントへ付与された内容に分けて記録しています。カード登録の罠、地域制限、電話・本人確認の壁、有効期限とチェックインのルールまで含みます。**毎日更新しています**：新しい特典は確認でき次第追加し、終了したものも印を付けて残します。実際に確認した変更を CHANGELOG に記録します。このデータベースは1日1回確認するため、確認と確認の間に起きた金額やルールの変更を見逃す場合があります。CHANGELOG には実際に確認した変更のみを記録し、途中の経緯は推測しません。",
        "stats": "全 **{n}** 件 · 取得確認済み {v} · 罠 {t} · 条件あり {g} · 終了 {e} · 更新 {u}",
        "site": "絞り込みサイト", "data": "構造化データ", "changelog": "変更履歴",
        "note": "公開されている条件と実測結果のみを記録しています。キーの共有、大量登録、複数アカウント、リスク管理の回避は扱いません。特典は予告なく変わるため、取得前に公式ページをご確認ください。",
        "head": ["名前", "カテゴリ", "公式の宣伝", "実測結果", "カード", "期限 / 更新", "確認日", "注意点"],
        "status": {"verified": "✅ 取得確認済み", "trap": "🪤 罠（宣伝と実態が違う）",
                   "gated": "🚧 条件あり（カード / 電話 / 本人確認 / 審査）", "expired": "⌛ 終了 / 閉鎖",
                   "unverified": "❔ 未確認"},
        "card": {"no": "不要", "yes": "必要", "at_redemption": "引き換え時に強制",
                 "verification_hold": "認証のための一時請求"},
        "cat": {"llm-api": "LLM API", "cloud": "クラウド", "gpu": "GPU", "devtool": "開発者ツール",
                "search": "検索", "image": "画像", "voice": "音声", "checkin": "チェックイン", "video": "動画",
                "coding": "コーディング", "api": "API"},
        "when": {"7 days from registration": "登録から7日", "90 days from sign-up": "登録から90日",
                 "daily": "毎日更新", "daily check-in": "毎日チェックイン", "monthly": "毎月更新",
                 "monthly, resets 1st UTC": "毎月1日 UTC にリセット", "weekly quota": "週次枠",
                 "2027-01-31 (offer end, claimed)": "2027-01-31（特典終了、公式発表）",
                 "2027-01-01 08:00 HKT (beta free period end, official)": "2027-01-01 08:00 HKT（beta無料期間の終了、公式発表）",
                 "no expiry (claimed)": "無期限（公式発表）",
                 "2026-12-22 02:00 HKT (Direct model selection, announced; not shown in account)": "2026-12-22 02:00 HKT（Directでのモデル指定、公式発表。アカウント画面に表示なし）",
                 "daily usage credits (amount undisclosed)": "毎日のusage credits（総量は未公表）"},
        "license": "## ライセンス\n\nコードは MIT、データとドキュメントは CC BY 4.0（出典リンク付きで再利用可）。詳細は [LICENSE](LICENSE) をご覧ください。\n",
        "sep": "；",
    },
}


def esc(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def localized(o, lang):
    """(claimed, verified, pitfalls) in the requested language."""
    if lang == "en":
        return o.get("offer_claimed"), o.get("offer_verified"), o.get("pitfalls_en", [])
    entry = I18N.get(lang, {}).get(o["id"])
    if entry:
        pitfalls = entry[2] if len(entry) > 2 else o.get("pitfalls", [])
        return entry[0], entry[1], pitfalls
    return o.get("offer_claimed"), o.get("offer_verified"), o.get("pitfalls", [])


def table(offers, lang):
    cfg = LANGS[lang]
    head = "| " + " | ".join(cfg["head"]) + " |\n|" + "---|" * len(cfg["head"]) + "\n"
    rows = []
    for o in offers:
        claimed, verified, pitfalls = localized(o, lang)
        when = [cfg["when"].get(o[k], o[k]) for k in ("expiry", "renewal") if o.get(k)]
        name = (f"**[{esc(o['name'])}]({o['source_url']})**"
                if o.get("source_url") else f"**{esc(o['name'])}**")
        cells = [name,
                 ", ".join(cfg["cat"].get(c, c) for c in o["category"]),
                 esc(claimed), esc(verified),
                 cfg["card"].get(o.get("card_required", ""), ""),
                 esc(" · ".join(when)), o.get("verified_date", ""),
                 esc(cfg["sep"].join(pitfalls))]
        rows.append("| " + " | ".join(cells) + " |")
    return head + "\n".join(rows) + "\n"


def readme(lang):
    cfg = LANGS[lang]
    counts = Counter(o["status"] for o in OFFERS)
    switcher = " · ".join(
        f"**{c['label']}**" if code == lang else f"[{c['label']}]({c['file']})"
        for code, c in LANGS.items())
    out = [
        f"# {cfg['title']}\n",
        switcher + "\n",
        cfg["intro"] + "\n",
        cfg["stats"].format(n=len(OFFERS), v=counts["verified"], t=counts["trap"],
                             g=counts["gated"], e=counts["expired"], u=UPDATED) + "\n",
        f"{cfg['site']}：[olivia-1106.github.io/verified-free-credits]"
        "(https://olivia-1106.github.io/verified-free-credits/) · "
        f"{cfg['data']}：[`data/offers.json`](data/offers.json) · "
        f"{cfg['changelog']}：[`CHANGELOG.md`](CHANGELOG.md)\n"
        if lang != "en" else
        f"{cfg['site']}: [olivia-1106.github.io/verified-free-credits]"
        "(https://olivia-1106.github.io/verified-free-credits/) · "
        f"{cfg['data']}: [`data/offers.json`](data/offers.json) · "
        f"{cfg['changelog']}: [`CHANGELOG.md`](CHANGELOG.md)\n",
        f"> {cfg['note']}\n",
    ]
    for status in ["verified", "trap", "gated", "expired", "unverified"]:
        group = [o for o in OFFERS if o["status"] == status]
        if group:
            out.append(f"## {cfg['status'][status]}（{len(group)}）\n"
                       if lang != "en" else
                       f"## {cfg['status'][status]} ({len(group)})\n")
            out.append(table(group, lang))
    out.append(cfg["license"])
    return "\n".join(out)


def index_html():
    data_js = json.dumps(OFFERS, ensure_ascii=False)
    cats = sorted({c for o in OFFERS for c in o["category"]})
    cat_opts = "".join(f'<option value="{c}">{c}</option>' for c in cats)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Verified Free Credits — claimed vs actually credited</title>
<meta name="description" content="{len(OFFERS)} free cloud, GPU, AI API and dev-tool offers checked by signing up: landing-page claims vs what actually lands in the account, card traps, region limits, expiry and check-in rules. **Updated daily**: new offers are added as they are verified, expired ones stay listed and marked, and changes actually seen are recorded in the changelog.">
<link rel="canonical" href="https://olivia-1106.github.io/verified-free-credits/">
<meta property="og:type" content="website">
<meta property="og:title" content="Verified Free Credits — claimed vs actually credited">
<meta property="og:description" content="Claimed vs verified free cloud, GPU and AI credits — card traps, region limits, expiry and check-in rules. **Updated daily**: new offers are added as they are verified, expired ones stay listed and marked, and changes actually seen are recorded in the changelog.">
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
<h1>Verified Free Credits</h1>
<p class="sub">Free cloud, GPU, AI API and dev-tool credits, checked by actually
signing up: landing-page claims vs what lands in the account, card traps,
region limits, expiry and check-in rules. Updated {html.escape(UPDATED)},
{len(OFFERS)} offers. Always confirm on the official page before claiming. <strong>Updated daily</strong> — new offers are added as they are verified, expired ones stay listed and marked.<br>
<a href="https://github.com/olivia-1106/verified-free-credits">GitHub repo</a> ·
<a href="https://github.com/olivia-1106/verified-free-credits/blob/main/README.en.md">Full table (English)</a> ·
<a href="https://github.com/olivia-1106/verified-free-credits/blob/main/README.md">简体中文</a> ·
<a href="https://github.com/olivia-1106/verified-free-credits/blob/main/README.zh-TW.md">繁體中文（粵語）</a> ·
<a href="https://github.com/olivia-1106/verified-free-credits/blob/main/README.ja.md">日本語</a></p>
<div class="filters">
<select id="status"><option value="">All statuses</option>
<option value="verified">✅ Verified claimable</option><option value="trap">🪤 Traps</option>
<option value="gated">🚧 Gated</option><option value="expired">⌛ Expired</option></select>
<select id="cat"><option value="">All categories</option>{cat_opts}</select>
<select id="card"><option value="">Card: any</option>
<option value="no">No card</option><option value="yes">Card required</option></select>
<input id="q" type="search" placeholder="Search name, model, pitfall…">
</div>
<div class="count" id="count"></div>
<div id="list"></div>
</main>
<script>
const OFFERS = {data_js};
const STATUS = {{verified:"✅ Verified", trap:"🪤 Trap", gated:"🚧 Gated",
  expired:"⌛ Expired", unverified:"❔ Unverified"}};
const CARD = {{no:"No card", yes:"Card required", at_redemption:"Card forced at redemption",
  verification_hold:"Verification hold"}};
const $ = id => document.getElementById(id);
function render() {{
  const s=$("status").value, c=$("cat").value, card=$("card").value,
        q=$("q").value.trim().toLowerCase();
  const rows = OFFERS.filter(o =>
    (!s || o.status===s) && (!c || o.category.includes(c)) &&
    (!card || (card==="no" ? o.card_required==="no" : o.card_required!=="no")) &&
    (!q || JSON.stringify(o).toLowerCase().includes(q)));
  $("count").textContent = rows.length + " / " + OFFERS.length + " offers";
  $("list").innerHTML = rows.map(o => `
    <article class="card">
      <h2>${{o.source_url ? `<a href="${{o.source_url}}" target="_blank" rel="noopener">${{o.name}}</a>` : o.name}}</h2><span class="badge">${{STATUS[o.status]||o.status}}</span>
      <span class="badge">${{CARD[o.card_required]||""}}</span>
      <p class="meta">${{o.category.join(" · ")}}${{o.expiry ? " · expires "+o.expiry : ""}}${{o.renewal ? " · "+o.renewal : ""}} · verified ${{o.verified_date||""}}</p>
      <p class="claim">Claimed: ${{o.offer_claimed||""}}</p>
      <p class="real">Verified: ${{o.offer_verified||""}}</p>
      ${{(o.pitfalls_en||o.pitfalls||[]).length ? `<p class="pit">⚠ ${{(o.pitfalls_en||o.pitfalls).join("; ")}}</p>` : ""}}
    </article>`).join("");
}}
["status","cat","card","q"].forEach(id => $(id).addEventListener("input", render));
render();
</script>
</body>
</html>
"""


def main():
    for lang, cfg in LANGS.items():
        (ROOT / cfg["file"]).write_text(readme(lang), encoding="utf-8")
    (ROOT / "index.html").write_text(index_html(), encoding="utf-8")
    print(f"built 4 READMEs + index.html from {len(OFFERS)} offers")


if __name__ == "__main__":
    main()
