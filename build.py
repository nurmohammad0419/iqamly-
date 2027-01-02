#!/usr/bin/env python3
"""Build the Iqamly website into site/.

Content lives in src/:
  src/i18n/<lang>.json        words of the interface for one language
  src/guides/<lang>/*.json    one file per guide
Static files (css, js, logo) live in static/ and are copied as they are.

Run:  python3 build.py
Then push. Cloudflare publishes site/ (see wrangler.jsonc).

To add a language (for example Bangla):
  1. copy src/i18n/en.json to src/i18n/bn.json and translate the values
  2. copy src/guides/en/ to src/guides/bn/ and translate the guides
  3. add "bn" to LANGS below and run the build again
"""
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "site"
DOMAIN = "https://iqamly.com"
LANGS = ["en", "bn"]  # add "bn", "ur", "hi", "ne", "tl" ... when translated
# "light" languages: only the most-needed guides are translated so far (home + guides list + these guides)
LIGHT_GUIDES = ("check-huroob check-iqama-expiry check-exit-reentry-visa check-final-exit check-traffic-violations check-sims-on-iqama "
                "login-absher open-absher-account setup-nafath qiwa-contract qiwa-accept-transfer check-gosi labor-complaint "
                "pay-iqama-renewal-fee check-court-case claim-end-of-service "
                "pay-dependent-fee extend-exit-reentry-visa get-driving-license pay-traffic-fines family-visit-visa shopping-deals-saudi international-driving-permit "
                "labor-rights-basics employer-kept-passport summer-midday-work-ban change-iqama-profession change-job-without-employer-approval "
                "emergency-numbers-hospital health-insurance-coverage-complaint public-transport-saudi rules-to-avoid-fines permanent-family-visa expat-death-repatriation "
                "new-in-saudi-first-90-days request-own-exit-reentry-visa leaving-saudi-checklist report-lost-passport object-traffic-fine sick-leave-sehhaty buy-sim-online "
                "update-resident-photo book-driving-school-appointment book-fahas national-address check-personal-details check-passport digital-documents check-health-insurance check-driving-license vehicle-ownership absher-appointment").split()
# guides for one country's people: shown only in that language (and English), never on the other light sites
INDIA_GUIDES = ["india-passport-renewal-saudi", "india-embassy-appointment", "india-emigrate-ecr", "aadhaar-for-nri", "send-money-india"]
PAK_GUIDES = ["pakistan-passport-renewal-saudi", "pakistan-embassy-appointment", "nicop-pak-id", "roshan-digital-account", "send-money-pakistan"]
COUNTRY_GUIDES = {"hi": INDIA_GUIDES, "ur": PAK_GUIDES}
LIGHT = {"hi": LIGHT_GUIDES + INDIA_GUIDES, "ur": LIGHT_GUIDES + PAK_GUIDES}
ALL_LANGS = LANGS + list(LIGHT)


def has_page(l, path):
    """Does language l have this page? Full languages have every page; light ones only home, guides list and their guides."""
    if l in LANGS:
        m_ = re.fullmatch(r"guides/([\w-]+)/", path)   # a guide only some full languages have (India / Pakistan guides: English only)
        return not (m_ and (SRC / "guides" / "en" / f"{m_[1]}.json").exists() and not (SRC / "guides" / l / f"{m_[1]}.json").exists())
    if l not in LIGHT: return False
    return path in ("", "guides/", "tools/letter-maker/", "tools/remit-rates/", "tools/emergency-numbers/") or any(path == f"guides/{s_}/" for s_ in tuple(LIGHT[l]) + tuple(LIGHT_REF))


def full_lang(lang):
    """Pages a light language doesn't have link to the English ones."""
    return lang if lang in LANGS else "en"
# Cloudflare Web Analytics (visit counts, no cookies). Paste the token from
# Cloudflare dashboard → Analytics & Logs → Web Analytics → Add a site → the "token" in the snippet.
# Leave empty to turn it off.
CF_ANALYTICS_TOKEN = ""
LANG_LABELS = {"en": "English", "bn": "বাংলা", "hi": "हिन्दी", "ur": "اردو",
               "ne": "नेपाली", "tl": "Tagalog", "ml": "മലയാളം", "id": "Indonesia", "ar": "العربية"}

e = html.escape


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def analytics():
    if not CF_ANALYTICS_TOKEN:
        return ""
    beacon = e(json.dumps({"token": CF_ANALYTICS_TOKEN}))
    return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="{beacon}"></script>'


LASTMOD = {}
import datetime as _dt, subprocess as _sp
YEAR = str(_dt.date.today().year)
TODAY = _dt.date.today().isoformat()
_GD = {}


def gdate(*paths):
    """Last git commit date (YYYY-MM-DD) of the newest of these files; today if git has none."""
    best = ""
    for p in paths:
        p = str(p)
        if p not in _GD:
            try: _GD[p] = _sp.run(["git", "log", "-1", "--format=%cs", "--", p], capture_output=True, text=True, timeout=20).stdout.strip()
            except Exception: _GD[p] = ""
        best = max(best, _GD[p])
    return best or TODAY


def isodate(x):
    return x if isinstance(x, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", x) else ""


def sm_url(u):
    """Sitemap entry with last-modified date and language alternates."""
    out = f"<url><loc>{u}</loc>"
    if LASTMOD.get(u): out += f"<lastmod>{LASTMOD[u]}</lastmod>"
    m = re.match(rf"{re.escape(DOMAIN)}/({'|'.join(ALL_LANGS)})/(.*)$", u)
    if m:
        out += "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{DOMAIN}/{l}/{m.group(2)}"/>' for l in ALL_LANGS if has_page(l, m.group(2)))
        out += f'<xhtml:link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/{m.group(2)}"/>'
    return out + "</url>\n"


def og_card(lang, slug, title, icon):
    """1200x630 share/search image for a guide (Facebook, WhatsApp, Google). Cached by title."""
    from PIL import Image, ImageDraw, ImageFont
    import hashlib
    rel = f"og/{lang}/{slug}-{hashlib.md5(title.encode()).hexdigest()[:6]}.png"
    dst = ROOT / "static" / rel  # kept in static/ so it is built once
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        for old in dst.parent.glob(f"{slug}-*.png"): old.unlink()
        W, H = 1200, 630
        im = Image.new("RGB", (W, H), (238, 247, 244)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, -60, W, 430), 60, fill=(15, 118, 110))
        fdir = ROOT / "tools" / "fonts"
        bn = lambda w, s: ImageFont.truetype(str(fdir / f"NotoSansBengali-{w}.ttf"), s)
        inter = lambda w, s: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s) if Path(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf").exists() else bn(w if w != "ExtraBold" else "Bold", s)
        d.rounded_rectangle((64, 52, 124, 112), 14, fill=(255, 255, 255)); d.text((94, 83), "i", font=inter("Bold", 42), fill=(15, 118, 110), anchor="mm")
        d.text((140, 82), "Iqamly", font=inter("Bold", 40), fill=(255, 255, 255), anchor="lm")
        f = bn("Bold", 60) if lang == "bn" else inter("Bold", 62)
        words, lines = title.split(), [""]
        for w_ in words:
            tt = (lines[-1] + " " + w_).strip()
            if d.textlength(tt, font=f) <= W - 128: lines[-1] = tt
            else: lines.append(w_)
        if len(lines) > 3:
            lines = lines[:3]; lines[2] = lines[2].rstrip(".,") + "…"
        y = 150 if len(lines) < 3 else 135
        for l in lines: d.text((64, y), l, font=f, fill=(255, 255, 255)); y += 82
        d.rounded_rectangle((64, 480, 1136, 570), 24, fill=(11, 61, 58))
        cta = "ধাপে ধাপে ছবিসহ গাইড, একদম ফ্রি" if lang == "bn" else "Step-by-step guide with pictures · Free"
        d.text((96, 525), cta, font=bn("SemiBold", 34) if lang == "bn" else inter("SemiBold", 34), fill=(255, 255, 255), anchor="lm")
        d.text((1104, 525), "iqamly.com", font=inter("Bold", 36), fill=(252, 211, 77), anchor="rm")
        im.save(dst, optimize=True)
    (OUT / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy(dst, OUT / rel)
    return f"{DOMAIN}/{rel}"


# Google AdSense (Dec 28 2026; the same account as dailypdflife.com; static/ads.txt carries the ID too).
# Set ADSENSE = "" to take every ad off the site. Where the ads go is chosen in AdSense (Auto ads).
ADSENSE = "ca-pub-3528972294042151"
# No ads where a reader is in trouble, handles a password or OTP, types personal details, or could take a fake agent's ad for our advice
NO_ADS = {"404", "about/", "privacy/", "help/", "tools/letter-maker/", "tools/reminders/", "tools/emergency-numbers/"} | {f"guides/{x}/" for x in (
    "emergency-what-to-do", "helplines-directory", "emergency-numbers-hospital", "expat-death-repatriation", "check-huroob", "check-court-case",
    "labor-complaint", "employer-kept-passport", "report-scam-kollona-amn", "health-insurance-coverage-complaint", "bangladesh-special-exit",
    "open-absher-account", "login-absher", "reset-absher-password", "change-absher-mobile-number", "setup-nafath", "visa-check-fake-visa")}


def adsense(path):
    """The account tag on every page; the ad script only where ads are fine, and never inside the Android app
    (AdSense is not allowed in apps; the app opens the site with ?source=app)."""
    if not ADSENSE: return ""
    tag = f'<meta name="google-adsense-account" content="{ADSENSE}">'
    if path in NO_ADS: return tag
    return tag + ('\n<script>(function(){var a=!!window.Capacitor||/[?&]source=app(&|$)/.test(location.search);'
                  'try{if(a)localStorage.setItem("iq-app","1");a=a||localStorage.getItem("iq-app")==="1"}catch(_){}'
                  'if(a)return;var s=document.createElement("script");s.async=true;s.crossOrigin="anonymous";'
                  f's.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}";document.head.appendChild(s)}})();</script>')


def layout(t, lang, title, body, path, active="", desc="", image="", jsonld=None, seo_title=None):
    desc = desc or t["tagline"]
    image = image or f"{DOMAIN}/assets/og-default.png"
    page_url = f"{DOMAIN}/{lang}/{path}"
    jsonld = list(jsonld or [])
    if path == "":      # home: the site and who runs it
        jsonld += [{"@context": "https://schema.org", "@type": "WebSite", "name": "Iqamly", "url": DOMAIN, "inLanguage": lang,
                    "potentialAction": {"@type": "SearchAction", "target": f"{DOMAIN}/{lang}/?q={{search_term_string}}",
                                        "query-input": "required name=search_term_string"}},
                   {"@context": "https://schema.org", "@type": "Organization", "name": "Iqamly", "url": DOMAIN,
                    "logo": f"{DOMAIN}/assets/apple-touch-icon.png", "sameAs": ["https://www.youtube.com/@iqamly", "https://www.youtube.com/@iqamlyhindiurdu"] + [SITE[k] for k in ("facebook_page", "tiktok_page") if SITE.get(k)]}]
    elif path.startswith("tools/") and path != "tools/":
        jsonld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": title, "description": desc, "url": page_url,
                       "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": lang,
                       "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"},
                       "publisher": {"@type": "Organization", "name": "Iqamly", "url": DOMAIN}})
    fl = full_lang(lang)   # tools/news/about live in a full language
    og_type = "article" if re.match(r"(guides|news)/.+", path) else "website"
    ld = ("".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)) if jsonld else ""
    nav = "".join(
        f'<a href="/{lang if slug == "guides" else fl}/{slug}/" class="{"on" if active == slug else ""}">{e(t[key])}</a>'
        for slug, key in [("guides", "nav_guides"), ("tools", "nav_tools"), ("news", "nav_news"), ("about", "nav_about")]
    )
    alternates = "".join(
        f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{l}/{path}">' for l in ALL_LANGS if has_page(l, path)
    ) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/{path}">'
    sw_path = "" if path == "404" else path
    head_links = '<meta name="robots" content="noindex">' if path == "404" else f'<link rel="canonical" href="{DOMAIN}/{lang}/{path}">\n{alternates}'
    sw = lambda ls: "".join(f'<a class="langsw" href="/{l}/{sw_path}" hreflang="{l}" lang="{l}">{LANG_LABELS[l]}</a>' for l in ls)
    switch_all = sw([l for l in ALL_LANGS if l != lang and has_page(l, sw_path)])           # footer: every language that has this page
    # header: one small "🌐 language ▾" button that opens a list of every language, so Hindi and Urdu are easy to find
    menu_items = "".join(
        f'<a href="/{l}/{sw_path if has_page(l, sw_path) else ""}" hreflang="{l}" lang="{l}"{" class=on aria-current=true" if l == lang else ""}>{LANG_LABELS[l]}</a>'
        for l in ALL_LANGS)
    switch = (f'<details class="langmenu"><summary aria-label="{e(t["languages_title"])}">🌐 <span>{LANG_LABELS[lang]}</span> ▾</summary>'
              f'<div class="langlist">{menu_items}</div></details>')
    full_title = f"{t['tagline']} - {t['site_name']}" if title == t["site_name"] else f"{seo_title or title} - {t['site_name']}"
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
{head_links}
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{ {'bn': 'bn_BD', 'hi': 'hi_IN', 'ur': 'ur_PK'}.get(lang, 'en_US') }">
<meta property="og:url" content="{DOMAIN}/{lang}/{path}">
<meta property="og:site_name" content="Iqamly">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(full_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#0f766e">{ld}
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Iqamly">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
<meta name="color-scheme" content="light dark">
<script>try{{var th=localStorage.getItem("iq-theme");if(th)document.documentElement.dataset.theme=th;}}catch(_){{}}</script>
{adsense(path)}
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="/{lang}/"><img src="/assets/logo.svg" alt="">{e(t['site_name'])}</a>
<nav class="nav"><a class="navem{" on" if path == "guides/emergency-what-to-do/" else ""}" href="/{lang}/guides/emergency-what-to-do/" title="{e(t['em_more'])}">🚨 <span class="eml">{e(t['em_btn'])}</span><span class="ems">{e(t['em_btn_short'])}</span></a><a class="navhisab{" on" if active == "hisab" else ""}" href="/hisab/#{lang}">💰 <span class="hl">{e(t['nav_hisab'])}</span><span class="hs">{e(t['nav_hisab_short'])}</span></a>{nav}{switch}<button class="themebtn" type="button" aria-label="{e(t['theme_toggle'])}" title="{e(t['theme_toggle'])}"><span class="i-moon">🌙</span><span class="i-sun">☀️</span></button></nav>
</div></header>
<main>
{body}
</main>
<nav class="tabbar" aria-label="menu">
<a href="/{lang}/" class="{"on" if active == "" and path == "" else ""}"><span>🏠</span>{e(t['nav_home'])}</a>
<a href="/{lang}/guides/" class="{"on" if active == "guides" else ""}"><span>📘</span>{e(t['nav_guides'])}</a>
<a href="/hisab/#{lang}"><span>💰</span>{e(t['nav_hisab'])}</a>
<a href="/{fl}/tools/" class="{"on" if active == "tools" else ""}"><span>🧮</span>{e(t['nav_tools'])}</a>
<a href="/{fl}/news/" class="{"on" if active == "news" else ""}"><span>📰</span>{e(t['nav_news'])}</a>
</nav>
<button class="totop" type="button" aria-label="top">↑</button>
<footer><div class="fcrenel"></div><div class="wrap fgrid">
<div><a class="logo flogo" href="/{lang}/"><img src="/assets/logo.svg" alt="">{e(t['site_name'])}</a>
<p class="ftag">{e(t['tagline'])}</p><p class="fdis">{e(t['footer_disclaimer'])}</p>{community(t, "footer")}</div>
<div><b>{e(t['nav_guides'])}</b><a href="/{lang}/guides/">{e(t['all_guides'])}</a><a href="/{fl}/tools/">{e(t['nav_tools'])}</a><a href="/{fl}/news/">{e(t['nav_news'])}</a><a href="{t.get("yt_channel", YT_CHANNEL)}" target="_blank" rel="noopener">▶ YouTube</a><a href="{PDF_URL}" target="_blank" rel="noopener">📄 {e(t['pdf_short'])}</a><a href="{TRAVEL_URL}" target="_blank" rel="noopener">🕌 {e(t['travel_short'])}</a></div>
<div><b>Iqamly</b><a href="/{fl}/about/">{e(t['footer_about'])}</a><a href="/{fl}/privacy/">{e(t['footer_privacy'])}</a>{switch_all}</div>
</div><div class="wrap fbottom">© 2026 Iqamly · 🔒 {e(t['trust_password'])}</div></footer>
<script src="/assets/app.js?v={ASSET_V}" defer></script>
{analytics()}
</body>
</html>
"""


import re


def rich(text):
    """Escape text, then turn [label](/path/) into a link."""
    def link(m):
        label, url = m.group(1), m.group(2)
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        return f'<a href="{url}"{ext}>{label}</a>'
    t = re.sub(r"\[([^\]]+)\]\(((?:/|https://)[^)\s]*)\)", link, e(text))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def plain(text):
    """Text without **bold** marks and [link](/url) syntax, for alt text and search data."""
    t = re.sub(r"\[([^\]]+)\]\([^)\s]*\)", r"\1", text or "")
    return t.replace("**", "")


HERO_ART = """<svg viewBox="0 0 260 300" xmlns="http://www.w3.org/2000/svg"><rect x="55" y="10" width="150" height="280" rx="26" fill="#0b1220"/><rect x="63" y="20" width="134" height="260" rx="20" fill="#f4f7f9"/><rect x="108" y="27" width="44" height="7" rx="3.5" fill="#0b1220"/><rect x="75" y="52" width="110" height="68" rx="12" fill="#0f766e"/><circle cx="98" cy="80" r="12" fill="#fff" opacity=".85"/><rect x="117" y="70" width="54" height="7" rx="3.5" fill="#fff" opacity=".8"/><rect x="117" y="84" width="38" height="7" rx="3.5" fill="#fff" opacity=".55"/><rect x="83" y="102" width="70" height="6" rx="3" fill="#f59e0b"/><rect x="75" y="134" width="110" height="34" rx="10" fill="#fff" stroke="#e3e8ef"/><circle cx="91" cy="151" r="7" fill="#e7f5f3"/><rect x="104" y="147" width="62" height="7" rx="3.5" fill="#cbd5e1"/><rect x="75" y="176" width="110" height="34" rx="10" fill="#fff" stroke="#f59e0b" stroke-width="2.5"/><circle cx="91" cy="193" r="7" fill="#fff4dc"/><rect x="104" y="189" width="56" height="7" rx="3.5" fill="#94a3b8"/><rect x="75" y="218" width="110" height="34" rx="10" fill="#fff" stroke="#e3e8ef"/><circle cx="91" cy="235" r="7" fill="#e7f5f3"/><rect x="104" y="231" width="48" height="7" rx="3.5" fill="#cbd5e1"/><circle cx="206" cy="78" r="26" fill="#22c55e"/><path d="M194 78l8 8 16-17" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="46" cy="200" r="22" fill="#f59e0b"/><path d="M38 200h16M46 192v16" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>"""


CATS = [
    ("start", "🚀", ["new-in-saudi-first-90-days", "get-sim-card", "buy-sim-online", "open-absher-account", "setup-nafath", "login-absher", "reset-absher-password", "change-absher-mobile-number", "tawakkalna-app", "national-address", "check-sims-on-iqama"]),
    ("absher", "🪪", ["check-iqama-expiry", "check-passport", "check-personal-details", "update-passport-info", "check-exit-reentry-visa", "request-own-exit-reentry-visa", "check-final-exit", "leaving-saudi-checklist", "digital-documents",
                     "update-resident-photo", "check-health-insurance", "absher-appointment", "report-lost-iqama", "report-lost-passport", "pay-iqama-renewal-fee", "pay-dependent-fee", "family-exit-reentry-visa", "extend-exit-reentry-visa", "newborn-birth-registration-iqama"]),
    ("work", "💼", ["check-huroob", "check-court-case", "check-company-nitaqat", "qiwa-contract", "qiwa-accept-transfer", "qiwa-employment-certificate", "check-gosi", "labor-complaint", "check-professional-verification", "balady-health-certificate", "musaned-domestic-worker", "check-salary-wage-protection", "claim-end-of-service", "sick-leave-sehhaty", "labor-rights-basics", "employer-kept-passport", "summer-midday-work-ban", "change-iqama-profession", "change-job-without-employer-approval"]),
    ("vehicle", "🚗", ["get-driving-license", "book-driving-school-appointment", "prepare-driving-computer-test", "check-driving-license", "renew-driving-license", "check-traffic-violations", "check-vehicle-insurance", "pay-traffic-fines", "object-traffic-fine", "najm-accident-report", "vehicle-ownership", "vehicle-driving-authorization", "international-driving-permit", "book-fahas", "renew-istimara"]),
    ("bd", "🇧🇩", ["bangladesh-epassport-apply", "bangladesh-embassy-appointment", "bangladesh-special-exit", "bmet-card-check", "remittance-incentive", "bangladesh-nid-from-abroad", "bangladesh-birth-registration-abroad", "embassy-power-of-attorney", "probashi-kallyan-bank-loan", "probash-pension-scheme"]),
    ("in", "🇮🇳", INDIA_GUIDES),
    ("pk", "🇵🇰", PAK_GUIDES),
    ("life", "🏠", ["family-visit-visa", "extend-family-visit-visa", "open-bank-wallet-account", "nusuk-umrah-permit", "hajj-for-residents", "ejar-rent-contract", "sehhaty-appointment", "report-scam-kollona-amn", "pay-electricity-bill", "pay-mobile-internet-bill", "shopping-deals-saudi", "emergency-numbers-hospital", "health-insurance-coverage-complaint", "public-transport-saudi", "rules-to-avoid-fines", "permanent-family-visa", "expat-death-repatriation"]),
]
# "Find my guide" (help page): situations mapped to guides in order
HELP = [("help_new", "👋", ["new-in-saudi-first-90-days", "get-sim-card", "setup-nafath", "open-absher-account", "login-absher", "tawakkalna-app", "national-address", "check-health-insurance", "ejar-rent-contract"]),
        ("help_gohome", "✈️", ["check-iqama-expiry", "check-court-case", "check-huroob", "bangladesh-special-exit", "check-final-exit"]),
        ("help_huroob", "⚠️", ["check-huroob", "check-court-case", "labor-complaint", "bangladesh-special-exit", "bmet-card-check", "remittance-incentive", "bangladesh-nid-from-abroad"]),
        ("help_salary", "💰", ["qiwa-contract", "check-gosi", "qiwa-employment-certificate", "labor-complaint", "musaned-domestic-worker", "report-scam-kollona-amn"]),
        ("help_jobchange", "🔁", ["qiwa-contract", "check-huroob", "check-company-nitaqat", "qiwa-accept-transfer", "qiwa-employment-certificate"]),
        ("help_vacation", "🧳", ["check-passport", "check-court-case", "check-traffic-violations", "check-vehicle-insurance", "pay-traffic-fines", "request-own-exit-reentry-visa", "check-exit-reentry-visa"]),
        ("help_passport", "🛂", ["check-passport", "bangladesh-epassport-apply", "bangladesh-embassy-appointment", "update-passport-info"]),
        ("help_car", "🚗", ["get-driving-license", "book-driving-school-appointment", "check-traffic-violations", "check-vehicle-insurance", "pay-traffic-fines", "renew-driving-license", "book-fahas", "renew-istimara", "najm-accident-report", "vehicle-ownership"]),
        ("help_lost", "🔎", ["report-lost-iqama", "report-lost-passport", "absher-appointment", "bangladesh-embassy-appointment"]),
        ("help_family", "👨‍👩‍👧", ["family-visit-visa", "nusuk-umrah-permit"])]
HOME_SITS = [("help_salary", "💰"), ("help_huroob", "⚠️"), ("help_gohome", "✈️"), ("help_jobchange", "🔁"), ("help_vacation", "🧳"), ("help_lost", "🔎")]
POPULAR = ["check-huroob", "check-iqama-expiry", "check-traffic-violations", "bangladesh-epassport-apply", "check-exit-reentry-visa", "check-sims-on-iqama"]
# short names for the "most needed" buttons, so they are not cut off on a phone
POP_SHORT = {"bn": {"check-huroob": "হুরুব আছে কিনা দেখুন", "check-iqama-expiry": "ইকামার মেয়াদ দেখুন",
                    "check-traffic-violations": "ট্রাফিক জরিমানা দেখুন", "bangladesh-epassport-apply": "ই-পাসপোর্টের আবেদন",
                    "check-exit-reentry-visa": "এক্সিট রি-এন্ট্রি ভিসা দেখুন", "check-sims-on-iqama": "ইকামায় কোন সিম আছে"},
             "en": {"check-huroob": "Check for huroob", "check-iqama-expiry": "Check iqama expiry",
                    "check-traffic-violations": "Check traffic fines", "bangladesh-epassport-apply": "Bangladesh e-passport",
                    "check-exit-reentry-visa": "Check exit re-entry visa", "check-sims-on-iqama": "SIMs on your iqama"}}
BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
BN_MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dg(x, lang):
    """Numbers in Bangla digits on Bangla pages."""
    return str(x).translate(BN_DIGITS) if lang == "bn" else str(x)


def nice_date(iso, lang):
    """2026-11-29 -> ২৯ নভেম্বর ২০২৬ / 29 Nov 2026. Only real dates from the guide file; nothing is made up."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})$", str(iso or ""))
    if not m:
        return ""
    y, mo, d = int(m[1]), int(m[2]), int(m[3])
    return dg(f"{d} {BN_MONTHS[mo - 1]} {y}", lang) if lang == "bn" else f"{d} {EN_MONTHS[mo - 1]} {y}"


def yt_id(v):
    """Accept a YouTube id or any YouTube link."""
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([\w-]{11})", v or "")
    return m.group(1) if m else (v if re.fullmatch(r"[\w-]{11}", v or "") else "")


YT_CHANNEL = "https://www.youtube.com/@iqamly?sub_confirmation=1"
YT_HIUR = "https://www.youtube.com/@iqamlyhindiurdu?sub_confirmation=1"
TRAVEL_URL = "https://gospotguide.com/"   # sister site: travel guide to historical and tourist spots
PDF_URL = "https://dailypdflife.com/"      # sister site: free PDF, photo and document tools


SITE = json.loads((Path(__file__).parent / "src" / "site.json").read_text(encoding="utf-8"))


def community(t, where="guide"):
    """WhatsApp / Telegram channel join buttons — only shown when the links are set in src/site.json."""
    wa, tg = SITE.get("whatsapp_channel", "").strip(), SITE.get("telegram_channel", "").strip()
    fb, tt = (t.get("fb_page") or SITE.get("facebook_page", "")).strip(), SITE.get("tiktok_page", "").strip()
    if not (wa or tg or fb or tt): return ""
    b = ((f'<a class="btn cbtn cwa" href="{e(wa)}" target="_blank" rel="noopener">🟢 {e(t["comm_wa"])}</a>' if wa else "")
         + (f'<a class="btn cbtn ctg" href="{e(tg)}" target="_blank" rel="noopener">✈️ {e(t["comm_tg"])}</a>' if tg else "")
         + (f'<a class="btn cbtn cfb" href="{e(fb)}" target="_blank" rel="noopener">📘 {e(t["comm_fb"])}</a>' if fb else "")
         + (f'<a class="btn cbtn ctt" href="{e(tt)}" target="_blank" rel="noopener">🎵 {e(t["comm_tt"])}</a>' if tt else ""))
    if where == "footer": return f'<div class="fcomm">{b}</div>'
    return f'<section class="comm"><h2>🔔 {e(t["comm_title"])}</h2><p>{e(t["comm_text"])}</p><div class="cbtns">{b}</div></section>'


def yt_sub(t):
    return (f'<a class="ytsub" href="{t.get("yt_channel", YT_CHANNEL)}" target="_blank" rel="noopener"><span class="ytsub-ic" aria-hidden="true">▶</span>'
            f'<span><b>{e(t["yt_sub_title"])}</b><small>{e(t["yt_sub_text"])}</small></span><span class="ytsub-btn">{e(t["yt_sub_btn"])}</span></a>')


# DailyPdfLife tools that help with a guide (photos, scans, PDFs). Every tool here works on the reader's phone (nothing uploaded).
# key: (path on dailypdflife.com, icon, {lang: label})
PDF_TOOLS = {
    "kb": ("image-to-kb", "🗜️", {"bn": "ছবি KB-তে ছোট করুন", "en": "Resize photo to KB", "hi": "फ़ोटो को KB में छोटा करें", "ur": "تصویر کو KB میں چھوٹا کریں"}),
    "photo": ("passport-photo", "🧑", {"bn": "পাসপোর্ট সাইজ ছবি", "en": "Passport-size photo", "hi": "पासपोर्ट साइज़ फ़ोटो", "ur": "پاسپورٹ سائز تصویر"}),
    "bdphoto": ("photo-signature-resizer", "✍️", {"bn": "বাংলাদেশি ফর্মের ছবি ও সই", "en": "Photo & signature for Bangladesh forms", "hi": "बांग्लादेशी फ़ॉर्म के लिए फ़ोटो और साइन", "ur": "بنگلہ دیشی فارم کے لیے تصویر اور دستخط"}),
    "copy": ("document-copy", "🪪", {"bn": "ইকামা ও পাসপোর্টের কপি", "en": "Iqama & passport copy", "hi": "इक़ामा और पासपोर्ट की कॉपी", "ur": "اقامہ اور پاسپورٹ کی کاپی"}),
    "scan": ("scan-to-pdf", "📄", {"bn": "কাগজ স্ক্যান করে PDF", "en": "Scan papers to PDF", "hi": "कागज़ स्कैन करके PDF", "ur": "کاغذات اسکین کر کے PDF"}),
    "heic": ("heic-to-jpg", "🍏", {"bn": "iPhone-এর ছবি JPG করুন", "en": "iPhone photo to JPG", "hi": "iPhone फ़ोटो को JPG करें", "ur": "iPhone تصویر کو JPG کریں"}),
    "jpg2pdf": ("merge-and-jpg#jpg", "📸", {"bn": "ছবি থেকে PDF", "en": "Photos to PDF", "hi": "फ़ोटो से PDF", "ur": "تصویروں سے PDF"}),
    "merge": ("merge-and-jpg#merge", "📎", {"bn": "PDF জোড়া দিন", "en": "Merge PDFs", "hi": "PDF जोड़ें", "ur": "PDF جوڑیں"}),
    "compress": ("split-and-compress#compress", "📉", {"bn": "PDF ছোট করুন", "en": "Compress PDF", "hi": "PDF छोटा करें", "ur": "PDF چھوٹا کریں"}),
    "pdf2jpg": ("pdf-to-jpg", "🖼️", {"bn": "PDF থেকে ছবি", "en": "PDF to image", "hi": "PDF से फ़ोटो", "ur": "PDF سے تصویر"}),
    "sign": ("sign-pdf", "🖊️", {"bn": "PDF-এ সই করুন", "en": "Sign a PDF", "hi": "PDF पर साइन करें", "ur": "PDF پر دستخط کریں"}),
}
# the box of tools at the end of a guide
PDF_FOR = {"update-resident-photo": ["photo", "heic", "kb"], "bangladesh-epassport-apply": ["bdphoto", "jpg2pdf", "kb"],
           "bangladesh-embassy-appointment": ["copy", "photo", "jpg2pdf"], "family-visit-visa": ["scan", "kb", "merge", "compress"],
           "get-driving-license": ["photo", "copy", "kb"], "renew-driving-license": ["photo", "kb"], "international-driving-permit": ["photo", "copy", "kb"], "book-driving-school-appointment": ["photo", "kb"],
           "report-lost-iqama": ["photo", "jpg2pdf", "kb"], "report-scam-kollona-amn": ["kb"], "check-vehicle-insurance": ["jpg2pdf", "kb"],
           "bangladesh-special-exit": ["copy", "jpg2pdf", "kb"], "qiwa-employment-certificate": ["pdf2jpg", "compress"],
           "check-gosi": ["pdf2jpg", "compress"], "ejar-rent-contract": ["pdf2jpg", "compress", "merge"], "bmet-card-check": ["pdf2jpg"],
           "book-fahas": ["pdf2jpg"], "bangladesh-nid-from-abroad": ["copy", "bdphoto", "scan", "kb"],
           "newborn-birth-registration-iqama": ["photo", "jpg2pdf"], "extend-family-visit-visa": ["jpg2pdf"],
           "bangladesh-birth-registration-abroad": ["copy", "bdphoto", "scan", "kb"], "embassy-power-of-attorney": ["copy", "photo", "merge"],
           "india-passport-renewal-saudi": ["copy", "photo", "kb"], "india-embassy-appointment": ["copy", "photo", "jpg2pdf"],
           "nicop-pak-id": ["scan", "kb", "jpg2pdf"], "claim-end-of-service": ["scan", "copy", "merge"], "labor-complaint": ["scan", "merge"],
           "pakistan-passport-renewal-saudi": ["copy"], "pakistan-embassy-appointment": ["copy"], "probashi-kallyan-bank-loan": ["copy", "photo"],
           "roshan-digital-account": ["scan", "kb", "compress"], "update-passport-info": ["copy"], "india-emigrate-ecr": ["copy"]}
# one short line at the exact place a guide needs it: "need" = under the "You need" list, a number = inside that step
PDF_HINTS = {
    "update-resident-photo": {"need": ["photo", "heic"]},
    "bangladesh-birth-registration-abroad": {"need": ["copy"], 4: ["scan", "bdphoto"]},
    "bangladesh-embassy-appointment": {6: ["copy"]},
    "bangladesh-nid-from-abroad": {"need": ["copy"], 2: ["scan", "bdphoto"]},
    "bangladesh-special-exit": {"need": ["copy"]},
    "claim-end-of-service": {"need": ["scan", "copy"]},
    "embassy-power-of-attorney": {"need": ["copy", "photo"]},
    "family-visit-visa": {4: ["scan", "kb"]},
    "get-driving-license": {"need": ["photo", "copy"]},
    "international-driving-permit": {"need": ["photo", "copy"]},
    "india-embassy-appointment": {"need": ["copy", "photo"]},
    "india-passport-renewal-saudi": {"need": ["copy", "photo"]},
    "india-emigrate-ecr": {4: ["copy"]},
    "labor-complaint": {1: ["scan"]},
    "newborn-birth-registration-iqama": {"need": ["photo"]},
    "nicop-pak-id": {6: ["scan", "kb"]},
    "pakistan-embassy-appointment": {"need": ["copy"]},
    "pakistan-passport-renewal-saudi": {"need": ["copy"]},
    "probashi-kallyan-bank-loan": {"need": ["copy", "photo"]},
    "report-lost-iqama": {"need": ["photo"]},
    "roshan-digital-account": {3: ["scan", "kb"]},
    "update-passport-info": {3: ["copy"]},
}


def pdf_link(k, lang, cls=""):
    path, ic, lab = PDF_TOOLS[k]
    return f'<a{cls} href="{PDF_URL}{path}" target="_blank" rel="noopener">{ic} {e(lab.get(lang, lab["en"]))} ↗</a>'


def pdf_hint(g, where, t, lang):
    keys = PDF_HINTS.get(g["slug"], {}).get(where)
    if not keys: return ""
    return f'<span class="ptip">🛠️ {e(t["pdf_tip"])} ' + " · ".join(pdf_link(k, lang) for k in keys) + "</span>"


def pdf_tools_html(g, t, lang):
    keys = PDF_FOR.get(g["slug"])
    if not keys: return ""
    links = "".join(pdf_link(k, lang) for k in keys)
    return f'<section class="related pdftools"><h2>📄 {e(t["pdf_box_title"])}</h2><p class="meta">{e(t["pdf_box_text"])}</p><div class="pop">{links}</div></section>'


RELATED = {   # hand-picked links; the rest comes from the same category
    "book-driving-school-appointment": ["tool:driving-test", "prepare-driving-computer-test", "check-traffic-violations"],
    "prepare-driving-computer-test": ["tool:driving-test", "book-driving-school-appointment"],
    "international-driving-permit": ["renew-driving-license", "check-traffic-violations", "get-driving-license"],
    "balady-health-certificate": ["tool:health-test"],
    "check-professional-verification": ["tool:svp-test"],
    "remittance-incentive": ["tool:riyal-rate", "hisab", "bmet-card-check"],
    "pay-dependent-fee": ["tool:dependent-fee"],
    "shopping-deals-saudi": ["report-scam-kollona-amn", "hisab", "open-bank-wallet-account"],
    "buy-sim-online": ["sim-balance-recharge-codes", "check-sims-on-iqama", "internet-apn-settings"],
    "get-sim-card": ["buy-sim-online", "sim-balance-recharge-codes", "internet-apn-settings"],
    "remittance-incentive": ["tool:riyal-rate", "remittance-apps-comparison", "hisab"],
    "check-final-exit": ["leaving-saudi-checklist", "tool:end-of-service", "claim-end-of-service"],
    "india-passport-renewal-saudi": ["india-embassy-appointment", "india-emigrate-ecr", "update-passport-info"],
    "pakistan-passport-renewal-saudi": ["pakistan-embassy-appointment", "nicop-pak-id", "update-passport-info"],
    "roshan-digital-account": ["nicop-pak-id", "tool:remit-rates"],
    "claim-end-of-service": ["tool:end-of-service", "tool:leave-salary", "labor-complaint", "worker-rights"],
    "labor-complaint": ["claim-end-of-service", "worker-rights"],
    "probashi-kallyan-bank-loan": ["welfare-board-benefits", "bmet-card-check"],
    "bangladesh-birth-registration-abroad": ["newborn-birth-registration-iqama", "bangladesh-epassport-apply", "bangladesh-embassy-appointment"],
    "newborn-birth-registration-iqama": ["bangladesh-birth-registration-abroad"],
    "embassy-power-of-attorney": ["bangladesh-embassy-appointment"],
    "qiwa-accept-transfer": ["apply-jobs-online-cv", "saudi-job-search-guide"],
    "qiwa-contract": ["apply-jobs-online-cv"],
    "bmet-card-check": ["visa-check-fake-visa"],
    "najm-accident-report": ["emergency-what-to-do"],
    "report-lost-iqama": ["emergency-what-to-do"],
    "family-visit-visa": ["visa-check-fake-visa", "extend-family-visit-visa"],
    "check-exit-reentry-visa": ["request-own-exit-reentry-visa", "extend-exit-reentry-visa"],
    "request-own-exit-reentry-visa": ["check-exit-reentry-visa", "airport-travel-checklist", "extend-exit-reentry-visa"],
    "leaving-saudi-checklist": ["check-final-exit", "tool:end-of-service", "claim-end-of-service"],
    "report-lost-passport": ["report-lost-iqama", "bangladesh-epassport-apply", "emergency-what-to-do"],
    "object-traffic-fine": ["traffic-fines-chart", "check-traffic-violations", "pay-traffic-fines"],
    "sick-leave-sehhaty": ["sehhaty-appointment", "worker-rights", "health-insurance-coverage-complaint"],
    "probash-pension-scheme": ["welfare-board-benefits", "remittance-incentive"],
    "check-salary-wage-protection": ["labor-complaint", "tool:overtime", "worker-rights"],
    "open-bank-wallet-account": ["remittance-apps-comparison", "hisab"],
}
TOOL_HINTS = [("driving", "tool:driving-test"), ("balady", "tool:health-test"), ("health-cert", "tool:health-test"),
              ("professional", "tool:svp-test"), ("svp", "tool:svp-test"), ("final-exit", "tool:end-of-service"), ("dependent", "tool:dependent-fee"), ("remittance", "tool:riyal-rate"),
              ("end-of-service", "tool:end-of-service"), ("salary", "tool:overtime"), ("remittance", "hisab"), ("expiry", "tool:reminders")]


def related_html(g, by, t, lang):
    """'Related guides & tools' links under a guide."""
    slug = g["slug"]; items = list(RELATED.get(slug, []))
    for k, v in TOOL_HINTS:
        if k in slug and v not in items: items.append(v)
    cat = next((c for c in CATS if slug in c[2]), None)
    if cat:
        sib = cat[2]; i = sib.index(slug)
        for x in sib[i + 1:] + sib[:i]:
            if len([y for y in items if not y.startswith(("tool:", "hisab"))]) >= 3: break
            if x in by and x not in items: items.append(x)
    tools = {s_: (ic, tk) for s_, ic, tk, _ in TOOLS}
    out = []
    for it in items[:6]:
        fl = full_lang(lang)
        if it == "hisab": out.append(f'<a href="/hisab/#{lang}">💰 {e(t["hisab_title"])}</a>')
        elif it.startswith("tool:") and it[5:] in tools:
            ic, tk = tools[it[5:]]; out.append(f'<a href="/{fl}/tools/{it[5:]}/">{ic} {e(t[tk])}</a>')
        elif it in by: out.append(f'<a href="/{lang}/guides/{it}/">{by[it]["icon"]} {e(by[it]["title"])}</a>')
        elif it in REFP and lang in REFP[it]: out.append(f'<a href="/{lang}/guides/{it}/">{REFP[it]["icon"]} {e(REFP[it][lang]["title"])}</a>')
    return f'<section class="related"><h2>🔗 {e(t["related_title"])}</h2><div class="pop">{"".join(out)}</div></section>' if out else ""


def video_html(g, t):
    vid = yt_id(g.get("youtubeVideoId") or g.get("video", ""))
    if not vid:
        return ""
    return (f'<div class="vbox"><h2>▶️ {e(t["video_title"])}</h2>'
            f'<button class="ytlite" type="button" data-id="{vid}" aria-label="{e(t["video_play"])}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy"><span class="ytplay">▶</span></button>'
            f'<p class="meta">{e(t["video_note"])}</p></div>')


def card(g, lang, t=None):
    """One guide in a list: a short row (small icon + title), so a phone shows many guides at once."""
    ok = f'<span class="gok" title="{e(t["with_photos"])}">✓</span>' if t and g.get("verified") else ""
    return (f'<a class="gl" href="/{lang}/guides/{g["slug"]}/" title="{e(g["summary"])}"><span class="ic">{g["icon"]}</span>'
            f'<span class="gt">{e(g["title"])}</span>{ok}</a>')


def ref_row(slug, icon, title, summary, lang, cls=""):
    return (f'<a class="gl{cls}" href="/{lang}/guides/{slug}/" title="{e(summary)}"><span class="ic">{icon}</span>'
            f'<span class="gt">{e(title)}</span></a>')


# ---- home page (2027 redesign): short hero, emergency card, 4 big problems, quick checks ----
HOME_TOP = ["help_gohome", "help_huroob", "help_salary", "help_vacation"]   # most-viewed situations (visitor data, Dec 2026)
HOME_REST = ["help_jobchange", "help_lost", "help_new", "help_passport", "help_car", "help_family"]
HOME_CHECKS = [("check-huroob", "q_huroob", "alert"), ("check-iqama-expiry", "q_iqama", "id"),
               ("check-traffic-violations", "q_traffic", "car"), ("check-exit-reentry-visa", "q_exit", "cal")]
HOME_TOOLS2 = ["hisab", "visa-iqama-cost", "end-of-service", "cv-maker"]
ICONS = {
    "plane": "M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z", "alert": "M12 3l10 18H2L12 3zM12 10v4M12 17.5v.5",
    "wallet": "M3 7h18v12H3zM3 7l3-4h12l3 4M16 13h2", "bag": "M4 8h16v12H4zM9 8V5h6v3M4 13h16",
    "swap": "M4 7h13l-3-3M20 17H7l3 3", "lost": "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5M8.5 11h5",
    "person": "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 20a8 8 0 0 1 16 0", "passport": "M6 3h12v18H6zM12 8a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM9 17h6",
    "car": "M5 16h14M6 16l1.5-6h9L18 16M5 16v3M19 16v3",
    "family": "M8 7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM16 7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM3 21v-6a5 5 0 0 1 10 0M11 21v-6a5 5 0 0 1 10 0",
    "id": "M3 6h18v12H3zM7 10h4M7 14h6M15 10h3v4h-3z", "cal": "M4 6h16v14H4zM4 10h16M8 3v5M16 3v5",
    "phone": "M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A17 17 0 0 1 4 5a1 1 0 0 1 1-1z",
    "check": "M5 12l4.5 4.5L19 7", "lock": "M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3",
    "shield": "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM8.5 12l2.5 2.5 4.5-5",
    "chev": "M9 6l6 6-6 6", "down": "M6 9l6 6 6-6"}
SIT_ICON = {"help_gohome": "plane", "help_huroob": "alert", "help_salary": "wallet", "help_vacation": "bag", "help_jobchange": "swap",
            "help_lost": "lost", "help_new": "person", "help_passport": "passport", "help_car": "car", "help_family": "family"}


def svg(name, size=24, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[name]}"/></svg>')


def em_card(t, lang):
    """Emergency numbers, small: one line with a 911 call button on a phone; the other numbers open on tap."""
    n = lambda num, lab: f'<a href="tel:{num}"><b dir="ltr">{num}</b><span>{e(lab)}</span></a>'
    return (f'<aside class="emcard" aria-label="{e(t["em_btn"])}">'
            f'<div class="emhead"><span class="emi">{svg("phone", 20)}</span><span class="emt"><b>{e(t["em_q"])}</b><small>{e(t["em_free"])}</small></span></div>'
            f'<a class="em911" href="tel:911"><b dir="ltr">911</b> {e(t["em_call911"])}</a>'
            f'<button class="emtog" type="button" aria-expanded="false" aria-controls="emx" aria-label="{e(t["em_others"])}">'
            f'<span class="emtl">{e(("، " if t.get("dir") == "rtl" else ", ").join([t["em_amb"], t["em_fire"], t["em_police"]]))}</span>{svg("down", 18)}</button>'
            f'<div class="emx" id="emx">{n("997", t["em_amb"])}{n("998", t["em_fire"])}{n("999", t["em_police"])}</div>'
            f'<a class="emlink" href="/{lang}/tools/emergency-numbers/">📍 {e(EM_TX[lang]["emn_title"])} →</a>'
            f'<a class="emlink" href="/{lang}/guides/emergency-what-to-do/">{e(t["em_more"])} →</a></aside>'
            '<script>(function(){var a=document.querySelector(".emcard"),b=a&&a.querySelector(".emtog");'
            'if(b)b.addEventListener("click",function(){var o=a.classList.toggle("open");b.setAttribute("aria-expanded",o?"true":"false")})})();</script>')


def hero2(t, lang, search_html):
    """Short hero: greeting, headline, one line, big search and three small trust chips; the emergency card beside it."""
    chips = (f'<ul class="hchips"><li>{svg("check", 15)}{e(t["stat_free"])}</li><li>{svg("lock", 15)}{e(t["trust_pw_short"])}</li>'
             f'<li>{svg("shield", 15)}{e(t["trust_src_short"])}</li></ul>')
    return (f'<div class="wrap hero2"><div class="herocard"><p class="hello">{e(t["hero_hello"])}</p>'
            f'<h1>{e(t["hero_a"])} <mark>{e(t["hero_b"])}</mark></h1><p class="sub">{e(t["hero_short"])}</p>'
            f'{search_html}{chips}</div>{em_card(t, lang)}</div>')


def home_problems(t, lang):
    """'What is your problem?': the 4 most-used situations big, the other 6 under 'See more'."""
    cnt = {k: len(sl) for k, ic, sl in HELP}
    big = "".join(
        f'<a class="pcard{" amb" if i % 2 else ""}" href="/{lang}/help/#{k}"><span class="pi">{svg(SIT_ICON[k])}</span>'
        f'<span class="pt"><b>{e(t[k])}</b><small>{e(t["sitsub_" + k[5:]])}</small>'
        f'<em>{dg(cnt.get(k, 0), lang)}{e(t["sit_guides"])}</em></span>{svg("chev", 18, "chev")}</a>'
        for i, k in enumerate(HOME_TOP))
    rest = "".join(f'<a href="/{lang}/help/#{k}">{svg(SIT_ICON[k], 20)}<span>{e(t[k])}</span></a>' for k in HOME_REST)
    return (f'<section class="probs"><h2>{e(t["sit_title"])}</h2><p class="psub">{e(t["sit_sub"])}</p>'
            f'<div class="pgrid">{big}</div>'
            f'<details class="pmore"><summary><span class="pm1">{e(t["sit_more_btn"])} ({dg(len(HOME_REST), lang)})</span>'
            f'<span class="pm2">{e(t["sit_less_btn"])}</span>{svg("down", 16)}</summary>'
            f'<div class="prest">{rest}</div><a class="pall" href="/{lang}/help/">{e(t["sit_all"])} →</a></details></section>')


def home_checks(t, lang, by):
    tiles = "".join(f'<a href="/{lang}/guides/{sl}/" title="{e(by[sl]["title"])}">{svg(ic, 22)}<span>{e(t[k])}</span></a>'
                    for sl, k, ic in HOME_CHECKS if sl in by)
    return f'<section class="qchecks"><h2>{e(t["quick_title"])}</h2><div class="qgrid">{tiles}</div></section>'


def cat_sections(guides, t, lang, limit=None, tiles=False, first=(), refs_chip="", tiles_only=False):
    """Guides grouped by topic. tiles=True (home): a grid of topics on top; else sticky chips to jump."""
    by = {g["slug"]: g for g in guides}
    cats = sorted(CATS, key=lambda c: 0 if c[0] in first else 1)
    used, chips, tl, secs = set(), [], [], []
    for key, ic, slugs in cats:
        gs = [by[x] for x in slugs if x in by]
        used.update(x["slug"] for x in gs)
        if not gs:
            continue
        name = t.get("cat_" + key) or t.get("country_title", "")
        chips.append(f'<a href="#c-{key}">{ic} {e(name)}</a>')
        tl.append(f'<a href="/{lang}/guides/#c-{key}"><span class="ti">{ic}</span><b>{e(name)} <small>({dg(len(gs), lang)})</small></b></a>')
        shown = gs[:limit] if limit else gs
        more = (f'<a class="seeall" href="/{lang}/guides/#c-{key}">{e(t["see_all"])} ({dg(len(gs), lang)}) →</a>'
                if limit and len(gs) > limit else "")
        secs.append(f'<section id="c-{key}" class="cat"><h2><span class="cic">{ic}</span>{e(name)}'
                    f'<small>{dg(len(gs), lang)}</small></h2><div class="glist">{"".join(card(x, lang, t) for x in shown)}</div>{more}</section>')
    rest = [g for g in guides if g["slug"] not in used]
    if rest:
        secs.append(f'<section class="cat"><h2>{e(t["guides_title"])}</h2><div class="glist">{"".join(card(x, lang, t) for x in rest)}</div></section>')
    if tiles_only:   # home: only the topic tiles, no guide lists
        return (f'<section class="topicsec"><div class="h2row"><h2>{e(t["topics_title"])}</h2>'
                f'<a class="h2link" href="/{lang}/guides/">{e(t["see_all"])} ({dg(len(guides), lang)}) →</a></div>'
                f'<div class="topics">{"".join(tl)}</div></section>')
    if tiles:
        top = (f'<section class="topicsec"><h2><span class="cic">📚</span>{e(t["topics_title"])}<small>{dg(len(guides), lang)}</small></h2>'
               f'<div class="topics">{"".join(tl)}</div></section>')
    else:
        top = f'<div class="chips">{"".join(chips)}{refs_chip}</div>'
    return top + "".join(secs)


import hashlib
ASSET_V = hashlib.md5(b"".join(open(f"static/assets/{n}", "rb").read() for n in
                               ("style.css", "app.js", "calc.js", "dtest-signs.js", "dtest-q.js", "dtest.js", "htest-q.js", "svp-q.js"))).hexdigest()[:8]

HT_CFG = json.dumps('{"bank": "BHQ", "n": 30, "min": 30, "pass1": 21, "pass2": 24, "cats": [["food", {"bn": "খাদ্য নিরাপত্তা", "en": "Food safety"}], ["personal", {"bn": "ব্যক্তিগত পরিচ্ছন্নতা", "en": "Personal hygiene"}], ["clean", {"bn": "পরিষ্কার ও পোকামাকড়", "en": "Cleaning & pests"}], ["salon", {"bn": "সেলুন ও লন্ড্রি", "en": "Salon & laundry"}]], "ui": {"bn": {"examD": "৩০টা প্রশ্ন · ৩০ মিনিট · শেষে ফলাফল", "passNote": "আসল পরীক্ষার প্রশ্নসংখ্যা আর পাস মার্ক শহর বা কোর্সভেদে আলাদা হতে পারে। এখানে ৩০টার মধ্যে ২৪+ পেলে প্রস্তুত ধরুন।", "note": "এই প্রশ্নগুলো খাদ্য নিরাপত্তা আর পরিচ্ছন্নতার সাধারণ নিয়ম দেখে Iqamly নিজে লিখেছে — এগুলো বলদিয়ার অফিসিয়াল পরীক্ষার প্রশ্ন নয়। অফিসিয়াল শিক্ষা উপকরণ Balady-র হেলথ সার্টিফিকেট সার্ভিসের পাতায় পাবেন।"}, "en": {"examD": "30 questions · 30 minutes · result at the end", "passNote": "The number of questions and pass mark of the real test can differ by city or course. Here, aim for 24+ out of 30.", "note": "These questions were written by Iqamly from general food-safety and hygiene rules — they are not Balady\'s official test questions. The official learning material is on Balady\'s health-certificate service page."}}}' and json.loads('{"bank": "BHQ", "n": 30, "min": 30, "pass1": 21, "pass2": 24, "cats": [["food", {"bn": "খাদ্য নিরাপত্তা", "en": "Food safety"}], ["personal", {"bn": "ব্যক্তিগত পরিচ্ছন্নতা", "en": "Personal hygiene"}], ["clean", {"bn": "পরিষ্কার ও পোকামাকড়", "en": "Cleaning & pests"}], ["salon", {"bn": "সেলুন ও লন্ড্রি", "en": "Salon & laundry"}]], "ui": {"bn": {"examD": "৩০টা প্রশ্ন · ৩০ মিনিট · শেষে ফলাফল", "passNote": "আসল পরীক্ষার প্রশ্নসংখ্যা আর পাস মার্ক শহর বা কোর্সভেদে আলাদা হতে পারে। এখানে ৩০টার মধ্যে ২৪+ পেলে প্রস্তুত ধরুন।", "note": "এই প্রশ্নগুলো খাদ্য নিরাপত্তা আর পরিচ্ছন্নতার সাধারণ নিয়ম দেখে Iqamly নিজে লিখেছে — এগুলো বলদিয়ার অফিসিয়াল পরীক্ষার প্রশ্ন নয়। অফিসিয়াল শিক্ষা উপকরণ Balady-র হেলথ সার্টিফিকেট সার্ভিসের পাতায় পাবেন।"}, "en": {"examD": "30 questions · 30 minutes · result at the end", "passNote": "The number of questions and pass mark of the real test can differ by city or course. Here, aim for 24+ out of 30.", "note": "These questions were written by Iqamly from general food-safety and hygiene rules — they are not Balady\'s official test questions. The official learning material is on Balady\'s health-certificate service page."}}}'), ensure_ascii=False).replace("</", "<\\/")

SV_CFG = json.dumps(json.loads('{"bank": "SVQ", "n": 30, "min": 30, "pass1": 15, "pass2": 21, "common": "safety", "cats": [["plumber", {"bn": "🔧 প্লাম্বার", "en": "🔧 Plumber"}], ["electric", {"bn": "⚡ ইলেকট্রিশিয়ান", "en": "⚡ Electrician"}], ["hvac", {"bn": "❄️ এসি টেকনিশিয়ান", "en": "❄️ AC technician"}], ["safety", {"bn": "🦺 সেফটি (সব ট্রেড)", "en": "🦺 Safety (all trades)"}]], "ui": {"bn": {"all": "সব ট্রেড", "examD": "৩০টা প্রশ্ন · ৩০ মিনিট — আগে ওপরে আপনার ট্রেড বেছে নিন", "choose": "পরীক্ষার ভাষা বেছে নিন", "passNote": "রিপোর্ট অনুযায়ী থিওরি পরীক্ষায় পাস মার্ক প্রায় ৫০%, তবে বদলাতে পারে। নিরাপদ থাকতে এখানে ৭০% (৩০-এ ২১+) লক্ষ্য রাখুন। প্র্যাকটিক্যাল পরীক্ষাও আলাদা পাস করতে হয়।", "note": "এই প্রশ্নগুলো ট্রেডের সাধারণ জ্ঞান দেখে Iqamly নিজে লিখেছে — এগুলো তাকামুলের অফিসিয়াল প্রশ্ন নয়। ভুল পেলে জানাবেন।"}, "en": {"all": "All trades", "examD": "30 questions · 30 minutes — pick your trade above first", "passNote": "The theory pass mark is reported to be about 50%, but it can change. Aim for 70% (21+ of 30) here to be safe. The practical test must be passed too.", "note": "These questions were written by Iqamly from general trade knowledge — they are not Takamol\'s official questions. Tell us if you find a mistake."}}}'), ensure_ascii=False).replace("</", "<\\/")

from tools_daily import build_daily_tools, DAILY_TOOLS, TX as DAILY_TX, home_rates
from refpages import build_refpages, P as REFP, LIGHT_REF
from tools_new import build_new_tools, NEW_TOOLS, TX as NEW_TX
from tools_letter import build_letter_tool, letter_card, TX as LT_TX
from tools_emergency import build_emergency, TX as EM_TX
TOOLS = [("driving-test", "🚦", "tool_dt_title", "tool_dt_desc"),
         ("health-test", "🧑‍🍳", "tool_ht_title", "tool_ht_desc"),
         ("svp-test", "🔧", "tool_sv_title", "tool_sv_desc"),
         ("emergency-numbers", "🆘", "emn_title", "emn_desc"),
         *DAILY_TOOLS,
         *NEW_TOOLS,
         ("letter-maker", "✉️", "lt_card", "lt_card_desc"),
         ("end-of-service", "🧮", "tool_eos_title", "tool_eos_desc"),
         ("overtime", "⏱️", "tool_ot_title", "tool_ot_desc"),
         ("hijri-date", "📅", "tool_hijri_title", "tool_hijri_desc"),
         ("reminders", "⏰", "tool_rem_title", "tool_rem_desc")]


TOOL_GROUPS = [("tg_money", "💸", ["hisab", "remit-rates", "zakat"]),
               ("tg_iqama", "🪪", ["visa-iqama-cost", "dependent-fee", "reminders", "hijri-date"]),
               ("tg_pay", "💼", ["end-of-service", "overtime", "leave-salary"]),
               ("tg_test", "📝", ["driving-test", "health-test", "svp-test"]),
               ("tg_daily", "🧰", ["emergency-numbers", "letter-maker", "cv-maker", "prayer-times", "arabic-phrases", "pdf", "travel"])]
HOME_TOOLS = ["hisab", "visa-iqama-cost", "end-of-service", "remit-rates", "driving-test", "cv-maker"]
HIDDEN_TOOLS = {"riyal-rate"}  # its calculator is offered from the remit-rates card and page


def tool_card_map(t, lang):
    hisab = (f'<a class="card hisabcard" href="/hisab/#{lang}"><span class="ic">💰</span>'
             f'<span class="cbody"><h3>{e(t["hisab_title"])}</h3><p>{e(t["hisab_desc"])}</p></span></a>')
    travel = (f'<a class="card" href="{TRAVEL_URL}" target="_blank" rel="noopener"><span class="ic">🕌</span>'
              f'<span class="cbody"><h3>{e(t["travel_title"])} ↗</h3><p>{e(t["travel_desc"])}</p></span></a>')
    pdf = (f'<a class="card" href="{PDF_URL}" target="_blank" rel="noopener"><span class="ic">📄</span>'
           f'<span class="cbody"><h3>{e(t["pdf_title"])} ↗</h3><p>{e(t["pdf_desc"])}</p></span></a>')
    m = {"hisab": hisab, "pdf": pdf, "travel": travel}
    for slug, ic, tk, dk in TOOLS:
        if slug in HIDDEN_TOOLS:
            continue
        desc = t[dk] + (" " + t["rr_card_more"] if slug == "remit-rates" else "")
        m[slug] = (f'<a class="card" href="/{lang}/tools/{slug}/"><span class="ic">{ic}</span>'
                   f'<span class="cbody"><h3>{e(t[tk])}</h3><p>{e(desc)}</p></span></a>')
    return m


def tool_cards(t, lang, only=None):
    m = tool_card_map(t, lang)
    return "".join(m[k] for k in only if k in m) if only else "".join(m.values())


def tool_groups(t, lang):
    m = tool_card_map(t, lang)
    used, out = set(), []
    for key, ic, slugs in TOOL_GROUPS:
        cards = [m[x] for x in slugs if x in m]
        used.update(slugs)
        if key == "tg_daily":
            cards += [v for k, v in m.items() if k not in used and k not in slugs]
        out.append(f'<section class="cat"><h2><span class="cic">{ic}</span>{e(t[key])}<small>{dg(len(cards), lang)}</small></h2>'
                   f'<div class="grid">{"".join(cards)}</div></section>')
    return "".join(out)


def lang_chips(lang):
    soon = ["bn", "hi", "ur", "ne", "tl"]
    chips = [f'<a href="/{l}/" class="{"on" if l == lang else ""}" lang="{l}">{LANG_LABELS[l]}</a>' for l in ALL_LANGS]
    chips += [f"<span>{LANG_LABELS[l]}</span>" for l in soon if l not in ALL_LANGS]
    return '<div class="langs">' + "".join(chips) + "</div>"


def guide_pages(guides, by, t, lang, base, pages):
    """One page per guide."""
    for g in guides:
        url = f"{DOMAIN}/{lang}/guides/{g['slug']}/"
        needs = "".join(f"<li>{rich(n)}</li>" for n in g["needs"])
        def step(s, i):
            # a step is either text, or {"text": ..., "img": "check-iqama-expiry/1.webp"} (image in static/guides/)
            tip = pdf_hint(g, i, t, lang) if isinstance(i, int) else ""
            if isinstance(s, str):
                return f"<li>{rich(s)}{tip}</li>"
            src = s.get("img") or (f"{g['slug']}/{i}.svg" if s.get("art") else "")
            img = (f'<img class="shot" src="/guides/{e(src)}" alt="{e(plain(s["text"]))}" loading="lazy">'
                   if src else "")
            return f'<li id="step{i}">{rich(s["text"])}{tip}{img}</li>'
        steps = "".join(step(s, i) for i, s in enumerate(g["steps"], 1))
        problems = "".join(f"<details><summary>{e(p['q'])}</summary><p>{rich(p['a'])}</p></details>" for p in g.get("problems", []))
        badge_txt = {"app": "📱 " + t["ch_app"], "web": "🌐 " + t["ch_web"], "store": "🏬 " + t["ch_store"]}
        badges = "".join(f'<span class="badge">{e(badge_txt[c])}</span>' for c in g.get("channels", []))
        badges = f'<p class="badges">{badges}</p>' if badges else ""
        web = g.get("web_steps")
        web_html = (f'<h2>🌐 {e(t["in_browser"])}</h2><ol class="steps">'
                    + "".join(step(s, f"web{i}") for i, s in enumerate(web, 1)) + "</ol>") if web else ""
        has_art = any(isinstance(s, dict) and s.get("art") and not s.get("img") for s in g["steps"] + (g.get("web_steps") or []))
        draft = "" if g.get("verified") else f'<p class="gnote">ℹ️ {e(t["art_note"] if has_art else t["draft_note"])}</p>'
        cdate = nice_date(g.get("last_checked"), lang)
        if not cdate:
            checked_top = ""
        elif g.get("verified"):
            checked_top = f'<p class="checked">✓ {e(t["last_checked"])}: {e(cdate)} · <a href="{e(g["source"])}" rel="noopener" target="_blank">{e(t["source"])}</a></p>'
        else:
            checked_top = f'<p class="checked upd">{e(t["last_updated"])}: {e(cdate)}</p>'
        clabel = t["last_checked"] if g.get("verified") else t["last_updated"]
        checked = f' · {e(clabel)}: {e(cdate)}' if cdate else ""
        wa = "https://wa.me/?text=" + html.escape(g["title"] + " — " + url).replace(" ", "%20")
        nsteps = len(g["steps"]) + len(g.get("web_steps") or [])
        body = f"""<div class="wrap"><nav class="crumb"><a href="/{lang}/">{e(t['nav_home'])}</a> › <a href="/{lang}/guides/">{e(t['nav_guides'])}</a></nav><article class="page guide">
<header class="ghead"><span class="gic">{g['icon']}</span><div><h1>{e(g['title'])}</h1>
<p class="lead">{e(g['summary'])}</p></div></header>
<ul class="facts mini"><li><b>{e(t['where'])}:</b> {e(g['where'])}</li><li><b>{e(t['time'])}:</b> {dg(g['time'], lang)} {e(t['minutes'])}</li><li><b>{e(t['fee'])}:</b> {e(g['fee'])}</li><li><b>{e(t['steps_n'])}:</b> {dg(nsteps, lang)}</li></ul>
{checked_top}{badges}
<div class="actbar" data-lang="{lang}" data-novoice="{e(t['tts_novoice'])}" data-stop="{e(t['tts_stop'])}" data-all="{e(t['tts_all'])}" data-step="{e(t['tts_step'])}"><button class="btn btn-soft tts-all" type="button" hidden>{e(t['tts_all'])}</button><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">🟢 {e(t['share_top'])}</a><button class="btn btn-soft nshare" type="button" data-title="{e(g['title'])}" data-url="{url}" hidden>↗ {e(t['share_more'])}</button></div><p class="ttsmsg" hidden></p>
{video_html(g, t)}
<h2>{e(t['you_need'])}</h2><ul>{needs}</ul>{pdf_hint(g, 'need', t, lang)}
<h2>{e(t['steps'])}</h2><ol class="steps">{steps}</ol>{web_html}
{draft}<p class="safety">🔒 {e(t['safety'])}</p>
{f"<h2>{e(t['problems'])}</h2>{problems}" if problems else ""}
{pdf_tools_html(g, t, lang)}
{related_html(g, by, t, lang)}
{community(t)}
{yt_sub(t)}
<p class="meta">{e(t['source'])}: <a href="{e(g['source'])}" rel="noopener" target="_blank">{e(g['source'])}</a>{checked}</p>
<div class="feedback" data-guide="{e(g['slug'])}" data-lang="{lang}" data-thanks="{e(t['thanks'])}" data-noq="{e(t['fb_no_q'])}" data-warn="{e(t['fb_warn'])}" data-send="{e(t['fb_send'])}"><strong>{e(t['helpful_q'])}</strong>
<button class="btn btn-soft" data-helpful="yes">👍 {e(t['yes'])}</button><button class="btn btn-soft" data-helpful="no">👎 {e(t['no'])}</button>
<a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{e(t['share'])}</a></div>
<p><a href="/{lang}/guides/">← {e(t['back'])}</a></p>
</article></div>"""
        path = f"guides/{g['slug']}/"
        img = (og_card(lang, g["slug"], g["title"], g["icon"]) if lang in ("en", "bn")   # share image fonts: Bangla/English only
               else og_card("en", g["slug"], load(SRC / "guides" / "en" / f"{g['slug']}.json")["title"], g["icon"]))
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["summary"],
               "inLanguage": lang, "image": img, "url": url, "dateModified": g.get("last_checked") or None,
               "author": {"@type": "Organization", "name": "Iqamly", "url": DOMAIN},
               "publisher": {"@type": "Organization", "name": "Iqamly", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/apple-touch-icon.png"}}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": t["nav_home"], "item": f"{DOMAIN}/{lang}/"},
                  {"@type": "ListItem", "position": 2, "name": t["nav_guides"], "item": f"{DOMAIN}/{lang}/guides/"},
                  {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]}]
        def _st(x): return x if isinstance(x, dict) else {"text": x}
        ld.append({"@context": "https://schema.org", "@type": "HowTo", "name": g["title"], "description": g["summary"], "inLanguage": lang,
                   "totalTime": f"PT{int(g.get('time') or 5)}M", "image": img, "step": [
                       dict({"@type": "HowToStep", "position": k, "name": plain(_st(x)["text"])[:110], "text": plain(_st(x)["text"]), "url": f"{url}#step{k}"},
                            **({"image": f"{DOMAIN}/guides/{_st(x)['img']}"} if _st(x).get("img") else {}))
                       for k, x in enumerate(g["steps"], 1)],
                   "supply": [{"@type": "HowToSupply", "name": plain(n_)} for n_ in g.get("needs", [])][:10]})
        if g.get("problems"):
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": plain(q["a"])}} for q in g["problems"]]})
        LASTMOD[f"{DOMAIN}/{lang}/{path}"] = isodate(g.get("last_checked")) or gdate(SRC / "guides" / lang / f"{g['slug']}.json")
        seo = g["title"] if YEAR in g["title"] or YEAR.translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")) in g["title"] else f"{g['title']} ({YEAR})"
        # optional: seo_title / seo_desc are what Google shows; the page itself keeps title and summary
        write(base / path / "index.html", layout(t, lang, g["title"], body, path, "guides", g.get("seo_desc") or g["summary"], img, ld, seo_title=g.get("seo_title") or seo))
        pages.append(path)


def build_lang(lang):
    t = load(SRC / "i18n" / f"{lang}.json")
    t.update({k: v for k, v in DAILY_TX[lang].items() if isinstance(v, str)})
    t.update({k: v for k, v in NEW_TX[lang].items() if isinstance(v, str)})
    t.update(LT_TX[lang])
    t.update(EM_TX[lang])
    guides = sorted((load(p) for p in (SRC / "guides" / lang).glob("*.json")), key=lambda g: g["order"])
    base = OUT / lang
    pages = []

    # search index
    write(base / "guides.json", json.dumps(
        [{"title": g["title"], "summary": g["summary"], "where": g["where"], "icon": g["icon"],
          "url": f"/{lang}/guides/{g['slug']}/"} for g in guides], ensure_ascii=False))

    # reference pages (tables, directories, checklists)
    refs = build_refpages(t, lang, base, pages, layout, e, write, DOMAIN, {g["slug"]: g for g in guides}, None)
    for slug_, ic_, ti_, su_ in refs:
        LASTMOD[f"{DOMAIN}/{lang}/guides/{slug_}/"] = gdate("refpages.py")
    ref_cards = "".join(ref_row(s_, ic_, ti_, su_, lang) for s_, ic_, ti_, su_ in refs)
    gj = json.loads((base / "guides.json").read_text(encoding="utf-8"))
    gj += [{"title": ti_, "summary": su_, "where": "", "icon": ic_, "url": f"/{lang}/guides/{s_}/"} for s_, ic_, ti_, su_ in refs]
    # tools are searchable too, and every entry carries English keywords (slug + English title) so "iqama" finds Bangla pages
    gj += [{"title": t[tk], "summary": t[dk], "where": "", "icon": ic, "url": f"/{lang}/tools/{sl}/"} for sl, ic, tk, dk in TOOLS]
    gj.append({"title": t["hisab_title"], "summary": t["hisab_desc"], "where": "", "icon": "💰", "url": f"/hisab/#{lang}", "k": "hisab money account"})
    en_t = load(SRC / "i18n" / "en.json"); en_t.update({k: v for k, v in DAILY_TX["en"].items() if isinstance(v, str)}); en_t.update({k: v for k, v in NEW_TX["en"].items() if isinstance(v, str)}); en_t.update(LT_TX["en"]); en_t.update(EM_TX["en"])
    en_title = {f"/guides/{g['slug']}/": g["title"] for g in (load(p) for p in (SRC / "guides" / "en").glob("*.json"))}
    en_title.update({f"/guides/{s_}/": REFP[s_]["en"].get("title", "") for s_ in REFP if "en" in REFP[s_]})
    en_title.update({f"/tools/{sl}/": en_t.get(tk, "") for sl, ic, tk, dk in TOOLS})
    for g in gj:
        path = g["url"].split(f"/{lang}", 1)[-1]
        g["k"] = (g.get("k", "") + " " + path.replace("/", " ").replace("-", " ") + " " + en_title.get(path, "")).strip().lower()
    for g in gj:   # main page for a word ("p") and extra search words ("k") of the reference pages
        rp = REFP.get(g["url"].rstrip("/").rsplit("/", 1)[-1], {})
        if rp.get("k"): g["k"] = (g.get("k", "") + " " + rp["k"]).strip()
        if rp.get("p"): g["p"] = rp["p"].lower()
    write(base / "guides.json", json.dumps(gj, ensure_ascii=False))
    ref_sec = f'<section id="refs" class="cat"><h2><span class="cic">📌</span>{e(t["ref_title"])}<small>{dg(len(refs), lang)}</small></h2><div class="glist">{ref_cards}</div></section>'
    ref_chip = f'<a href="#refs">📌 {e(t["ref_title"])}</a>'
    ref_home = (f'<section><h2><span class="cic">📌</span>{e(t["ref_title"])}</h2><div class="glist">'
                + "".join(ref_row(s_, ic_, ti_, su_, lang) for s_, ic_, ti_, su_ in refs[:4])
                + f'</div><a class="seeall" href="/{lang}/guides/#refs">{e(t["see_all"])} ({dg(len(refs), lang)}) →</a></section>')

    # home
    by = {g["slug"]: g for g in guides}
    search_html = (f'<form class="search" role="search" onsubmit="return false"><input id="search" type="search" autocomplete="off" placeholder="{e(t["search_placeholder"])}" '
                   f'data-empty="{e(t["search_empty"])}" data-req="{e(t["req_btn"])}" data-reqdone="{e(t["req_done"])}" aria-label="{e(t["search_placeholder"])}">'
                   f'<button type="submit" id="searchbtn">{e(t["search_btn"])}</button><ul id="results" class="results"></ul></form>')
    body = f"""{hero2(t, lang, search_html)}
<div class="wrap home2">
{home_problems(t, lang)}
<div class="hrow">{home_checks(t, lang, by)}{home_rates(lang, e, compact=True)}</div>
<div class="hrow">{cat_sections(guides, t, lang, tiles_only=True)}
<section class="htools"><div class="h2row"><h2>{e(t['pop_tools'])}</h2><a class="h2link" href="/{lang}/tools/">{e(t['all_tools'])} →</a></div><div class="grid">{tool_cards(t, lang, HOME_TOOLS2)}</div></section></div>
<section class="pwa" hidden><div><h2><span class="cic">📲</span>{e(t['pwa_title'])}</h2><p>{e(t['pwa_text'])}</p><p class="pwa-ios" hidden>{e(t['pwa_ios'])}</p></div><button class="btn btn-main pwa-btn" type="button" data-done="{e(t['pwa_done'])}" hidden>{e(t['pwa_btn'])}</button></section>
</div>"""
    write(base / "index.html", layout(t, lang, t["site_name"], body, ""))
    pages.append("")

    # guides list
    body = f"""{em_strip(t, lang)}<div class="wrap"><div class="page"><h1>{e(t['guides_title'])}</h1><p class="lead">{e(t['guides_intro'])}</p>
<form class="search pagesearch" role="search" onsubmit="return false"><input id="search" type="search" autocomplete="off" placeholder="{e(t['search_placeholder'])}" data-empty="{e(t['search_empty'])}" data-req="{e(t['req_btn'])}" data-reqdone="{e(t['req_done'])}" aria-label="{e(t['search_placeholder'])}"><button type="submit" id="searchbtn">{e(t['search_btn'])}</button><ul id="results" class="results"></ul></form>
{cat_sections(guides, t, lang, refs_chip=ref_chip)}{ref_sec}</div></div>"""
    write(base / "guides" / "index.html", layout(t, lang, t["guides_title"], body, "guides/", "guides"))
    pages.append("guides/")

    # each guide
    guide_pages(guides, by, t, lang, base, pages)

    # tools
    body = f"""<div class="wrap"><div class="page"><h1>{e(t['tools_page_title'])}</h1>
{tool_groups(t, lang)}</div></div>"""
    write(base / "tools" / "index.html", layout(t, lang, t["tools_page_title"], body, "tools/", "tools"))
    pages.append("tools/")

    strings = {k: t[k] for k in t if k.startswith("eos_")}
    body = f"""<div class="wrap"><div class="page">
<h1>🧮 {e(t['tool_eos_title'])}</h1><p class="lead">{e(t['eos_intro'])}</p>
<form class="form" id="eos">
<label>{e(t['eos_wage'])}<input id="wage" type="number" min="0" step="1" inputmode="decimal" required><small>{e(t['eos_wage_help'])}</small></label>
<label>{e(t['eos_start'])}<input id="start" type="date" required></label>
<label>{e(t['eos_end'])}<input id="end" type="date" required></label>
<label>{e(t['eos_reason'])}<select id="reason"><option value="end">{e(t['eos_r_end'])}</option><option value="resign">{e(t['eos_r_resign'])}</option></select></label>
<button class="btn btn-main" type="submit">{e(t['eos_calc'])}</button>
</form>
<div class="result" id="out"></div>
<p class="meta">{e(t['eos_rule'])}</p>
<p class="draft">{e(t['eos_warn'])} <a href="https://www.hrsd.gov.sa" target="_blank" rel="noopener">hrsd.gov.sa</a></p>
</div></div>
<script src="/assets/calc.js?v={ASSET_V}"></script>
<script>
(function(){{
var T={json.dumps(strings, ensure_ascii=False)};
var f=document.getElementById('eos'),out=document.getElementById('out');
f.addEventListener('submit',function(ev){{
  ev.preventDefault();
  var w=parseFloat(document.getElementById('wage').value),
      s=new Date(document.getElementById('start').value),
      d=new Date(document.getElementById('end').value),
      r=document.getElementById('reason').value;
  out.style.display='block';
  if(!(w>0)||isNaN(s)||isNaN(d)||d<=s){{out.textContent=T.eos_invalid;return;}}
  var c=IqCalc.endOfService({{wage:w,start:s,end:d,reason:r}});
  var years=c.years,full=c.full,pay=c.pay,
      why={{zero:T.eos_zero_resign,third:T.eos_third,twoThirds:T.eos_two_third,full:T.eos_full_resign}}[c.rule]||'';
  var fmt=function(n){{return Math.round(n).toLocaleString('en-US')+' SAR';}};
  out.innerHTML='<div>'+T.eos_result+'</div><div class="big">'+fmt(pay)+'</div>'+
    '<div>'+T.eos_service+': '+years.toFixed(2)+' '+T.eos_years+'</div>'+
    (r==='resign'?'<div>'+T.eos_full+': '+fmt(full)+'</div><div>'+why+'</div>':'');
}});
}})();
</script>"""
    write(base / "tools" / "end-of-service" / "index.html",
          layout(t, lang, t["tool_eos_title"], body, "tools/end-of-service/", "tools", t["tool_eos_desc"]))
    pages.append("tools/end-of-service/")

    # overtime calculator (Article 107)
    ot = {k: t[k] for k in t if k.startswith("ot_")}
    body = f"""<div class="wrap"><div class="page">
<h1>⏱️ {e(t['tool_ot_title'])}</h1><p class="lead">{e(t['ot_intro'])}</p>
<form class="form" id="ot">
<label>{e(t['ot_basic'])}<input id="basic" type="number" min="0" inputmode="decimal" required></label>
<label>{e(t['ot_total'])}<input id="total" type="number" min="0" inputmode="decimal" required><small>{e(t['ot_total_help'])}</small></label>
<label>{e(t['ot_hours_day'])}<input id="hday" type="number" min="1" max="12" value="8" inputmode="decimal" required></label>
<label>{e(t['ot_hours'])}<input id="hours" type="number" min="0" inputmode="decimal" required></label>
<button class="btn btn-main" type="submit">{e(t['ot_calc'])}</button>
</form>
<div class="result" id="out"></div>
<p class="meta">{e(t['ot_note'])}</p>
</div></div>
<script src="/assets/calc.js?v={ASSET_V}"></script>
<script>
(function(){{
var T={json.dumps(ot, ensure_ascii=False)};
var out=document.getElementById('out');
document.getElementById('ot').addEventListener('submit',function(ev){{
  ev.preventDefault();
  var b=parseFloat(document.getElementById('basic').value),w=parseFloat(document.getElementById('total').value),
      hd=parseFloat(document.getElementById('hday').value),h=parseFloat(document.getElementById('hours').value);
  out.style.display='block';
  if(!(b>0)||!(w>0)||!(hd>0)||!(h>0)){{out.textContent=T.ot_invalid;return;}}
  var c=IqCalc.overtimePay({{basic:b,total:w,hoursPerDay:hd,hours:h}}),perHour=c.perHour;
  var fmt=function(n){{return n.toLocaleString('en-US',{{maximumFractionDigits:2}})+' SAR';}};
  out.innerHTML='<div>'+T.ot_result+'</div><div class="big">'+fmt(c.pay)+'</div><div>'+T.ot_per_hour+': '+fmt(perHour)+'</div>';
}});
}})();
</script>"""
    write(base / "tools" / "overtime" / "index.html",
          layout(t, lang, t["tool_ot_title"], body, "tools/overtime/", "tools", t["tool_ot_desc"]))
    pages.append("tools/overtime/")

    # Hijri <-> Gregorian converter (Umm al-Qura, built into the browser)
    hj = {k: t[k] for k in t if k.startswith("hijri_")}
    body = f"""<div class="wrap"><div class="page">
<h1>📅 {e(t['tool_hijri_title'])}</h1><p class="lead">{e(t['hijri_intro'])}</p>
<form class="form" id="g2h">
<label>{e(t['hijri_g'])}<input id="gdate" type="date" required></label>
<button class="btn btn-main" type="submit">{e(t['hijri_to_h'])}</button>
</form>
<div class="result" id="out1"></div>
<hr style="margin:28px 0;border:0;border-top:1px solid var(--line)">
<form class="form" id="h2g">
<label>{e(t['hijri_h'])}<span style="display:flex;gap:8px"><input id="hd" type="number" min="1" max="30" placeholder="15" required><input id="hm" type="number" min="1" max="12" placeholder="9" required><input id="hy" type="number" min="1300" max="1600" placeholder="1448" required></span></label>
<button class="btn btn-main" type="submit">{e(t['hijri_to_g'])}</button>
</form>
<div class="result" id="out2"></div>
</div></div>
<script>
(function(){{
var T={json.dumps(hj, ensure_ascii=False)};
var fmtH=new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}});
var numH=new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{{day:'numeric',month:'numeric',year:'numeric',timeZone:'UTC'}});
var fmtG=new Intl.DateTimeFormat('en-GB',{{day:'numeric',month:'long',year:'numeric',weekday:'long',timeZone:'UTC'}});
function parts(d){{var o={{}};numH.formatToParts(d).forEach(function(p){{o[p.type]=parseInt(p.value,10);}});return o;}}
function show(el,txt){{el.style.display='block';el.innerHTML=txt;}}
document.getElementById('g2h').addEventListener('submit',function(ev){{
  ev.preventDefault();var v=document.getElementById('gdate').value,o=document.getElementById('out1');
  if(!v){{show(o,T.hijri_invalid);return;}}
  var d=new Date(v+'T00:00:00Z');show(o,'<div class="big">'+fmtH.format(d)+'</div>');
}});
document.getElementById('h2g').addEventListener('submit',function(ev){{
  ev.preventDefault();var o=document.getElementById('out2');
  var dd=parseInt(document.getElementById('hd').value,10),mm=parseInt(document.getElementById('hm').value,10),yy=parseInt(document.getElementById('hy').value,10);
  var guess=Date.UTC(622,6,16)+((yy-1)*354.367+(mm-1)*29.53+dd-1)*86400000;
  for(var i=-45;i<=45;i++){{var d=new Date(guess+i*86400000),p=parts(d);
    if(p.year===yy&&p.month===mm&&p.day===dd){{show(o,'<div class="big">'+fmtG.format(d)+'</div>');return;}}}}
  show(o,T.hijri_invalid);
}});
}})();
</script>"""
    write(base / "tools" / "hijri-date" / "index.html",
          layout(t, lang, t["tool_hijri_title"], body, "tools/hijri-date/", "tools", t["tool_hijri_desc"]))
    pages.append("tools/hijri-date/")

    # "Find my guide" — situations mapped to guides in order
    items = ""
    for key, ic, slugs in HELP:
        lis = "".join(f'<li><a href="/{lang}/guides/{x}/">{by[x]["icon"]} {e(by[x]["title"])}</a></li>' for x in slugs if x in by)
        items += f'<details class="sit" id="{key}"><summary><span class="sic">{ic}</span>{e(t[key])}</summary><ol class="path">{lis}</ol></details>'
    body = f"""<div class="wrap"><div class="page"><h1>🧭 {e(t['help_title'])}</h1><p class="lead">{e(t['help_intro'])}</p>{items}</div></div>"""
    write(base / "help" / "index.html", layout(t, lang, t["help_title"], body, "help/", "guides", t["help_desc"]))
    pages.append("help/")

    # Expiry reminders (saved only in this browser)
    rm = {k: t[k] for k in t if k.startswith("rem_")}
    docs = [("iqama", "rem_iqama", "check-iqama-expiry"), ("passport", "rem_passport", "check-passport"),
            ("license", "rem_license", "check-driving-license"), ("istimara", "rem_istimara", "renew-istimara")]
    rows = "".join(f"""<div class="remrow" data-k="{k}"><div class="remhead"><b>{e(t[lk])}</b><span class="remout"></span></div>
<input class="gd" type="date" aria-label="{e(t[lk])}"><span class="hd" hidden><input class="h-d" type="number" min="1" max="30" placeholder="{e(t['rem_day'])}"><input class="h-m" type="number" min="1" max="12" placeholder="{e(t['rem_month'])}"><input class="h-y" type="number" min="1440" max="1500" placeholder="{e(t['rem_year'])}"></span>
<button class="btn btn-soft remcal" type="button" hidden>{e(t['rem_cal'])}</button></div>""" for k, lk, _ in docs)
    links = " · ".join(f'<a href="/{lang}/guides/{g}/">{e(t[lk])}</a>' for _, lk, g in docs)
    body = f"""<div class="wrap"><div class="page">
<h1>⏰ {e(t['tool_rem_title'])}</h1><p class="lead">{e(t['rem_intro'])}</p>
<label class="hjt"><input type="checkbox" id="hj"> {e(t['rem_hijri'])}</label>
<div class="rems">{rows}</div>
<p class="meta">{e(t['rem_note'])} {links}</p>
<button class="btn btn-soft" type="button" id="remclear">{e(t['rem_clear'])}</button>
</div></div>
<script>
(function(){{
var T={json.dumps(rm, ensure_ascii=False)},KEY='iq-rem';
var numH=new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{{day:'numeric',month:'numeric',year:'numeric',timeZone:'UTC'}});
var fmtG=new Intl.DateTimeFormat('{'bn-BD' if lang=='bn' else 'en-GB'}',{{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}});
function parts(d){{var o={{}};numH.formatToParts(d).forEach(function(p){{o[p.type]=parseInt(p.value,10);}});return o;}}
function h2g(dd,mm,yy){{var guess=Date.UTC(622,6,16)+((yy-1)*354.367+(mm-1)*29.53+dd-1)*86400000;
  for(var i=-45;i<=45;i++){{var d=new Date(guess+i*86400000),p=parts(d);if(p.year===yy&&p.month===mm&&p.day===dd)return d;}}return null;}}
function load(){{try{{return JSON.parse(localStorage.getItem(KEY)||'{{}}');}}catch(_){{return {{}};}}}}
function save(o){{try{{localStorage.setItem(KEY,JSON.stringify(o));}}catch(_){{}}}}
var data=load(),hj=document.getElementById('hj');
hj.checked=!!data._hijri;
function today(){{var n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate());}}
function ymd(d){{return d.toISOString().slice(0,10);}}
function render(row){{
  var k=row.dataset.k,out=row.querySelector('.remout'),cal=row.querySelector('.remcal'),v=data[k];
  row.querySelector('.gd').hidden=hj.checked;row.querySelector('.hd').hidden=!hj.checked;
  out.className='remout';out.textContent='';cal.hidden=true;if(!v)return;
  var d=new Date(v+'T00:00:00Z'),left=Math.round((d-today())/86400000);
  out.textContent=left<0?T.rem_expired:left===0?T.rem_today:left+' '+T.rem_days;
  out.classList.add(left<30?'bad':left<90?'warn':'ok');
  out.title=fmtG.format(d);cal.hidden=false;
}}
document.querySelectorAll('.remrow').forEach(function(row){{
  var k=row.dataset.k,gd=row.querySelector('.gd'),h=row.querySelectorAll('.hd input');
  if(data[k]){{gd.value=data[k];var p=parts(new Date(data[k]+'T00:00:00Z'));h[0].value=p.day;h[1].value=p.month;h[2].value=p.year;}}
  function setv(v){{if(v)data[k]=v;else delete data[k];save(data);render(row);}}
  gd.addEventListener('change',function(){{setv(gd.value);}});
  Array.prototype.forEach.call(h,function(inp){{inp.addEventListener('change',function(){{
    var dd=+h[0].value,mm=+h[1].value,yy=+h[2].value;if(!(dd&&mm&&yy))return;
    var d=h2g(dd,mm,yy);if(!d){{row.querySelector('.remout').textContent=T.rem_invalid;return;}}setv(ymd(d));gd.value=data[k];}});}});
  row.querySelector('.remcal').addEventListener('click',function(){{
    var name=row.querySelector('b').textContent,d=data[k].replace(/-/g,''),nx=new Date(Date.parse(data[k])+86400000).toISOString().slice(0,10).replace(/-/g,'');
    var ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Iqamly//EN','BEGIN:VEVENT','UID:iqamly-'+k+'-'+d,'DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z',
      'DTSTART;VALUE=DATE:'+d,'DTEND;VALUE=DATE:'+nx,'SUMMARY:'+name+' '+T.rem_cal_title,
      'BEGIN:VALARM','TRIGGER:-P30D','ACTION:DISPLAY','DESCRIPTION:'+name,'END:VALARM',
      'BEGIN:VALARM','TRIGGER:-P7D','ACTION:DISPLAY','DESCRIPTION:'+name,'END:VALARM','END:VEVENT','END:VCALENDAR'].join('\\r\\n');
    var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([ics],{{type:'text/calendar'}}));a.download='iqamly-'+k+'.ics';
    document.body.appendChild(a);a.click();setTimeout(function(){{a.remove();}},1000);
  }});
  render(row);
}});
hj.addEventListener('change',function(){{data._hijri=hj.checked;save(data);document.querySelectorAll('.remrow').forEach(render);}});
document.getElementById('remclear').addEventListener('click',function(){{data={{}};save(data);
  document.querySelectorAll('.remrow input').forEach(function(i){{i.value='';}});document.querySelectorAll('.remrow').forEach(render);}});
}})();
</script>"""
    write(base / "tools" / "reminders" / "index.html",
          layout(t, lang, t["tool_rem_title"], body, "tools/reminders/", "tools", t["tool_rem_desc"]))
    pages.append("tools/reminders/")

    # driving computer-test simulator (questions + app in static/assets/dtest*.js)
    body = f"""<div class="wrap"><div class="page"><h1>🚦 {e(t['tool_dt_title'])}</h1><p>{e(t['tool_dt_intro'])}</p>
<div id="dt"><p class="meta">…</p></div>
<p class="meta"><a href="/{lang}/guides/get-driving-license/">{e(t['tool_dt_title'])} → {'ড্রাইভিং লাইসেন্সের পুরো গাইড' if lang == 'bn' else 'Full driving licence guide'}</a></p>
</div></div>
<script src="/assets/dtest-signs.js?v={ASSET_V}" defer></script><script src="/assets/dtest-q.js?v={ASSET_V}" defer></script><script src="/assets/dtest.js?v={ASSET_V}" defer></script>"""
    write(base / "tools" / "driving-test" / "index.html",
          layout(t, lang, t["tool_dt_title"], body, "tools/driving-test/", "tools", t["tool_dt_desc"]))
    pages.append("tools/driving-test/")

    # Balady health-education test practice (same engine, other question bank)
    body = f"""<div class="wrap"><div class="page"><h1>🧑‍🍳 {e(t['tool_ht_title'])}</h1><p>{e(t['tool_ht_intro'])}</p>
<div id="dt"><p class="meta">…</p></div>
<p class="meta"><a href="/{lang}/guides/balady-health-certificate/">{'হেলথ সার্টিফিকেট করার পুরো গাইড' if lang == 'bn' else 'Full guide: get the health certificate'}</a></p>
</div></div>
<script>window.DTCFG={HT_CFG};</script>
<script src="/assets/htest-q.js?v={ASSET_V}" defer></script><script src="/assets/dtest.js?v={ASSET_V}" defer></script>"""
    write(base / "tools" / "health-test" / "index.html",
          layout(t, lang, t["tool_ht_title"], body, "tools/health-test/", "tools", t["tool_ht_desc"]))
    pages.append("tools/health-test/")

    # SVP / Takamol skill test practice (same engine)
    body = f"""<div class="wrap"><div class="page"><h1>🔧 {e(t['tool_sv_title'])}</h1><p>{e(t['tool_sv_intro'])}</p>
<div id="dt"><p class="meta">…</p></div>
<p class="meta"><a href="/{lang}/guides/check-professional-verification/">{'আপনার SVP রেজাল্ট কীভাবে দেখবেন' if lang == 'bn' else 'How to check your SVP result'}</a></p>
</div></div>
<script>window.DTCFG={SV_CFG};</script>
<script src="/assets/svp-q.js?v={ASSET_V}" defer></script><script src="/assets/dtest.js?v={ASSET_V}" defer></script>"""
    write(base / "tools" / "svp-test" / "index.html",
          layout(t, lang, t["tool_sv_title"], body, "tools/svp-test/", "tools", t["tool_sv_desc"]))
    pages.append("tools/svp-test/")
    build_daily_tools(t, lang, base, pages, layout, e, write, asset_v=ASSET_V)
    build_new_tools(t, lang, base, pages, layout, e, write)
    build_letter_tool(t, lang, base, pages, layout, e, write, has_page)
    build_emergency(t, lang, base, pages, layout, e, write)

    # news
    BN_D = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
    MON = {"en": "January February March April May June July August September October November December".split(),
           "bn": "জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর".split()}
    def nday(iso):
        y, m, d = iso.split("-"); s_ = f"{int(d)} {MON[lang][int(m) - 1]} {y}"
        return s_.translate(BN_D) if lang == "bn" else s_
    NT = {"bn": {"src": "সূত্র", "back": "← সব খবর", "img": "আসল নোটিশটি বড় করে দেখুন", "official": "অফিসিয়াল ওয়েবসাইট", "upd": "প্রকাশ"},
          "en": {"src": "Source", "back": "← All news", "img": "Open the original notice", "official": "Official websites", "upd": "Published"}}[lang]
    news = sorted((load(p) for p in (SRC / "news" / lang).glob("*.json")), key=lambda n: n["date"], reverse=True) if (SRC / "news" / lang).exists() else []
    for n in news:
        parts = []
        for b in n["blocks"]:
            if "p" in b: parts.append("<p>" + rich(b["p"]).replace("\n", "<br>") + "</p>")
            elif "h" in b: parts.append(f"<h2>{e(b['h'])}</h2>")
            elif "note" in b: parts.append(f'<p class="note">{rich(b["note"])}</p>')
            elif "table" in b:
                tb = b["table"]
                parts.append('<div class="ntable"><table><thead><tr>' + "".join(f"<th>{e(h)}</th>" for h in tb["head"]) + "</tr></thead><tbody>"
                             + "".join("<tr>" + "".join(f'<td{" class=nw" if re.match(r"(BG|বিজি) ", c) else ""}>{e(c)}</td>' for c in r) + "</tr>" for r in tb["rows"]) + "</tbody></table></div>")
        img = f'<a class="nimg" href="{n["image"]}" target="_blank" rel="noopener"><img src="{n["image"]}" alt="{e(n["title"])}" loading="lazy"><span>{e(NT["img"])} ↗</span></a>' if n.get("image") else ""
        srcs = " · ".join((f'<a href="{u}" target="_blank" rel="noopener">{e(nm)}</a>' if u else e(nm)) for nm, u in n.get("sources", []))
        body = f"""<div class="wrap"><article class="page news"><p class="ndate">{e(NT['upd'])}: {nday(n['date'])}</p><h1>{e(n['title'])}</h1>
<p class="lead">{e(n['summary'])}</p>{"".join(parts)}{img}
<p class="meta">{e(NT['src'])}: {srcs}</p>{yt_sub(t)}<p><a class="btn" href="/{lang}/news/">{e(NT['back'])}</a></p></article></div>"""
        ld = [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": n["title"], "description": n["summary"],
               "datePublished": n["date"], "dateModified": n["date"], "inLanguage": lang,
               "image": [DOMAIN + n.get("og", n.get("image", ""))], "mainEntityOfPage": f"{DOMAIN}/{lang}/news/{n['slug']}/",
               "publisher": {"@type": "Organization", "name": "Iqamly", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/logo.svg"}}}]
        write(base / "news" / n["slug"] / "index.html",
              layout(t, lang, n["title"], body, f"news/{n['slug']}/", "news", n["summary"], DOMAIN + n["og"] if n.get("og") else "", ld))
        LASTMOD[f"{DOMAIN}/{lang}/news/{n['slug']}/"] = isodate(n.get("date")) or TODAY
        pages.append(f"news/{n['slug']}/")
    cards = "".join(f'<a class="card ncard" href="/{lang}/news/{n["slug"]}/"><div class="ic">📰</div><div><p class="ndate">{nday(n["date"])}</p><h3>{e(n["title"])}</h3><p>{e(n["summary"])}</p></div></a>' for n in news)
    body = f"""<div class="wrap"><div class="page"><h1>{e(t['news_title'])}</h1><p class="note">{e(t['news_soon'])}</p>
<div class="nlist">{cards}</div>
<h2>{e(NT['official'])}</h2>
<ul><li><a href="https://www.hrsd.gov.sa" target="_blank" rel="noopener">Ministry of Human Resources (HRSD)</a></li>
<li><a href="https://www.absher.sa" target="_blank" rel="noopener">Absher</a></li>
<li><a href="https://www.qiwa.sa" target="_blank" rel="noopener">Qiwa</a></li>
<li><a href="https://www.my.gov.sa" target="_blank" rel="noopener">Saudi national portal (my.gov.sa)</a></li></ul></div></div>"""
    write(base / "news" / "index.html", layout(t, lang, t["news_title"], body, "news/", "news"))
    pages.append("news/")

    # about + privacy (English text; translate with the language files later)
    about = f"""<div class="wrap"><div class="page"><h1>{e(t['about_title'])}</h1>
<p>{e(t['about_p1'])}</p>
<p><strong>{e(t['about_promise'])}</strong> {e(t['about_p2'])}</p>
<p>{e(t['about_p3'])}</p>
{lang_chips(lang)}</div></div>"""
    write(base / "about" / "index.html", layout(t, lang, t["about_title"], about, "about/", "about"))
    secs = "".join(f"<h2>{e(h)}</h2>" + ("".join(f"<p>{rich(x)}</p>" for x in ps) if len(ps) == 1 else "<ul>" + "".join(f"<li>{rich(x)}</li>" for x in ps) + "</ul>")
                   for h, ps in t.get("privacy_sections", []))
    privacy = f"""<div class="wrap"><div class="page"><h1>{e(t['privacy_title'])}</h1>
<p><small>{e(t.get('privacy_updated', ''))}</small></p>
{secs or "<p>" + e(t['privacy_p1']) + "</p>"}</div></div>"""
    write(base / "privacy" / "index.html", layout(t, lang, t["privacy_title"], privacy, "privacy/"))
    pages += ["about/", "privacy/"]
    return t, pages


def em_strip(t, lang):
    """Red bar with the free emergency numbers, on top of the home page and the guides list."""
    n = lambda num, lab: f'<a href="tel:{num}"><b dir="ltr">{num}</b>{" " + e(lab) if lab else ""}</a>'
    return (f'<div class="emstrip" role="region" aria-label="{e(t["em_btn"])}"><div class="wrap emin">'
            f'<span class="emq">🚨 {e(t["em_q"])} {e(t["em_call"])}</span>'
            f'<span class="emnums">{n("911", "")}{n("997", t["em_amb"])}{n("998", t["em_fire"])}{n("999", t["em_police"])}</span>'
            f'<span class="emfree">{e(t["em_free"])}</span>'
            f'<a class="emmore" href="/{lang}/guides/emergency-what-to-do/">{e(t["em_more"])} →</a></div></div>')


def build_light(lang):
    """A light language: home, guides list and the translated guides. Everything else links to English."""
    t = load(SRC / "i18n" / "en.json")
    t.update({k: v for k, v in DAILY_TX["en"].items() if isinstance(v, str)})
    t.update({k: v for k, v in NEW_TX["en"].items() if isinstance(v, str)})
    t.update(load(SRC / "i18n" / f"{lang}.json"))
    t.update(LT_TX[lang])
    t.update(EM_TX[lang])
    t["yt_channel"], t["fb_page"] = YT_HIUR, SITE.get("facebook_page_hiur", "")   # hi and ur readers get the Hindi-Urdu channel and Page
    guides = sorted((load(SRC / "guides" / lang / f"{s_}.json") for s_ in LIGHT[lang]), key=lambda g: g["order"])
    by = {g["slug"]: g for g in guides}
    base = OUT / lang
    pages = []
    en_title = {s_: load(SRC / "guides" / "en" / f"{s_}.json")["title"] for s_ in LIGHT[lang]}
    refs = build_refpages(t, lang, base, pages, layout, e, write, DOMAIN, by, None)
    gj = [{"title": g["title"], "summary": g["summary"], "where": g["where"], "icon": g["icon"], "url": f"/{lang}/guides/{g['slug']}/",
           "k": (g["slug"].replace("-", " ") + " " + en_title[g["slug"]]).lower()} for g in guides]
    gj += [{"title": ti_, "summary": su_, "where": "", "icon": ic_, "url": f"/{lang}/guides/{s_}/",
            "k": re.sub(r"\s*(and )?bangladesh\w*( missions)?", "", (s_.replace("-", " ") + " " + REFP[s_]["en"].get("title", "") + " emergency").lower())}
           for s_, ic_, ti_, su_ in refs]
    for g in gj:   # main page for a word ("p") and extra search words ("k") of the reference pages
        rp = REFP.get(g["url"].rstrip("/").rsplit("/", 1)[-1], {})
        if rp.get("k"): g["k"] = (g.get("k", "") + " " + rp["k"]).strip()
        if rp.get("p"): g["p"] = rp["p"].lower()
    rx = DAILY_TX[lang]
    gj.append({"title": rx["rr_title"], "summary": rx["rr_intro"], "where": "", "icon": "💸", "url": f"/{lang}/tools/remit-rates/",
               "k": "riyal rate today sar to inr pkr npr bdt rupee gold price sona sone ka bhav exchange rate remittance", "p": "riyal rate"})
    gj.append({"title": t["emn_title"], "summary": t["emn_desc"], "where": "", "icon": "🆘", "url": f"/{lang}/tools/emergency-numbers/",
               "k": "emergency numbers nearest hospital police ambulance fire location whatsapp"})
    write(base / "guides.json", json.dumps(gj, ensure_ascii=False))
    search = (f'<form class="search{{cls}}" role="search" onsubmit="return false"><input id="search" type="search" autocomplete="off" placeholder="{e(t["search_placeholder"])}" '
              f'data-empty="{e(t["search_empty"])}" data-req="{e(t["req_btn"])}" data-reqdone="{e(t["req_done"])}" aria-label="{e(t["search_placeholder"])}">'
              f'<button type="submit" id="searchbtn">{e(t["search_btn"])}</button><ul id="results" class="results"></ul></form>')
    mine = COUNTRY_GUIDES.get(lang, [])
    first = [k for k, ic, sl in CATS if mine and sl is mine]
    ref_rows = "".join(ref_row(s_, ic_, ti_, su_, lang, " em") for s_, ic_, ti_, su_ in refs)
    ref_sec = (f'<section id="refs" class="cat"><h2><span class="cic">🚨</span>{e(t["ref_title"])}</h2><div class="glist">{ref_rows}</div></section>') if refs else ""
    ref_chip = f'<a href="#refs">🚨 {e(t["ref_title"])}</a>' if refs else ""
    more = (f'<section class="lightmore"><h2><span class="cic">🌐</span>{e(t["light_more_title"])}</h2><p>{e(t["light_more_text"])}</p>'
            f'<p><a class="btn btn-main" href="/en/guides/">{e(t["light_more_btn"])} →</a></p></section>').replace("{n}", str(len(guides)))
    body = f"""{hero2(t, lang, search.replace("{cls}", ""))}
<div class="wrap home2">
{home_rates(lang, e, compact=True)}
{cat_sections(guides, t, lang, tiles=True, first=first)}
{ref_sec}
<section class="cat"><h2><span class="cic">🧰</span>{e(t['lt_home_h'])}</h2><div class="grid">{letter_card(t, lang, e)}</div></section>
{more}
{community(t)}
<section><h2><span class="cic">🌐</span>{e(t['languages_title'])}</h2><p>{e(t['languages_text'])}</p>{lang_chips(lang)}</section>
</div>"""
    write(base / "index.html", layout(t, lang, t["site_name"], body, ""))
    pages.append("")
    body = f"""{em_strip(t, lang)}<div class="wrap"><div class="page"><h1>{e(t['guides_title'])}</h1><p class="lead">{e(t['guides_intro'])}</p>
{search.replace("{cls}", " pagesearch")}
{cat_sections(guides, t, lang, first=first, refs_chip=ref_chip)}{ref_sec}{more}</div></div>"""
    write(base / "guides" / "index.html", layout(t, lang, t["guides_title"], body, "guides/", "guides", t["guides_intro"]))
    pages.append("guides/")
    guide_pages(guides, by, t, lang, base, pages)
    build_letter_tool(t, lang, base, pages, layout, e, write, has_page)
    build_daily_tools(t, lang, base, pages, layout, e, write)
    build_emergency(t, lang, base, pages, layout, e, write)
    return t, pages


def main():
    import gen_art
    gen_art.main()
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    urls = []
    for lang in LANGS:
        t, pages = build_lang(lang)
        urls += [f"{DOMAIN}/{lang}/{p}" for p in pages]
    for lang in LIGHT:
        t, pages = build_light(lang)
        urls += [f"{DOMAIN}/{lang}/{p}" for p in pages]

    t = load(SRC / "i18n" / "en.json")
    # root: send visitors to their language (English for now)
    write(OUT / "index.html", f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{e(t['site_name'])} — {e(t['tagline'])}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{DOMAIN}/en/">
<meta http-equiv="refresh" content="0; url=en/">
<script>var l=(navigator.language||'en').slice(0,2),ok={json.dumps(ALL_LANGS)};location.replace((ok.indexOf(l)>-1?l:'en')+'/');</script>
</head><body><a href="/en/">{e(t['site_name'])}</a></body></html>""")
    tb = load(SRC / "i18n" / "bn.json")
    nf_body = "".join(f'<div lang="{l}"><h1>{e(x["notfound_title"])}</h1><p>{e(x["notfound_text"])}</p>'
                      f'<p><a class="btn btn-main" href="/{l}/">{e(x["nav_home"] if "nav_home" in x else x["site_name"])}</a> '
                      f'<a class="btn" href="/{l}/guides/">{e(x["nav_guides"])}</a></p></div>' for l, x in (("bn", tb), ("en", t)))
    write(OUT / "404.html", layout(t, "en", t["notfound_title"], f'<div class="wrap"><div class="page">{nf_body}</div></div>', "404"))
    TOOL_SRC = {"driving-test": ["static/assets/dtest-q.js", "static/assets/dtest.js"], "health-test": ["static/assets/htest-q.js"],
                "svp-test": ["static/assets/svp-q.js"], **{d[0]: ["tools_daily.py"] for d in DAILY_TOOLS}, **{d[0]: ["tools_new.py"] for d in NEW_TOOLS}, "letter-maker": ["tools_letter.py"], "emergency-numbers": ["tools_emergency.py"]}
    for u in urls:
        if LASTMOD.get(u): continue
        m_ = re.match(rf"{re.escape(DOMAIN)}/(\w+)/(.*)$", u); lg, pth = m_.group(1), m_.group(2)
        tl = re.match(r"tools/([\w-]+)/", pth)
        srcs = TOOL_SRC.get(tl.group(1), ["build.py"]) if tl else [SRC / "i18n" / f"{lg}.json"]
        LASTMOD[u] = gdate(*srcs, SRC / "i18n" / f"{lg}.json")
    LASTMOD[f"{DOMAIN}/hisab/"] = gdate("static/hisab/index.html")
    write(OUT / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "".join(sm_url(u) for u in urls + [f"{DOMAIN}/hisab/"]) + "</urlset>\n")
    write(OUT / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    man = {"id": "/", "name": "Iqamly — Saudi e-services guide", "short_name": "Iqamly", "description": t["tagline"],
           "start_url": "/bn/?source=pwa", "scope": "/", "lang": "bn", "dir": "ltr", "display": "standalone", "orientation": "portrait",
           "background_color": "#0b3b2e", "theme_color": "#0f766e", "categories": ["utilities", "productivity", "education"],
           "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                     {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                     {"src": "/assets/icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
                     {"src": "/assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
                     {"src": "/assets/logo.svg", "sizes": "any", "type": "image/svg+xml"}],
           "shortcuts": [{"name": "গাইড · Guides", "url": "/bn/guides/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]},
                         {"name": "টুল · Tools", "url": "/bn/tools/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]},
                         {"name": "হিসাব খাতা · Money", "url": "/hisab/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]},
                         {"name": "খবর · News", "url": "/bn/news/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]}]}
    for name in ("manifest.webmanifest", "manifest.json"):
        write(OUT / name, json.dumps(man, ensure_ascii=False, indent=2))
    tb = load(SRC / "i18n" / "bn.json")
    write(OUT / "offline.html", f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Offline | Iqamly</title><meta name="robots" content="noindex"><link rel="stylesheet" href="assets/style.css"></head><body><div class="wrap"><div class="page" style="margin-top:40px">
<h1>📴 {e(t['offline_title'])}</h1><p>{e(t['offline_text'])}</p><hr><h2 lang="bn">{e(tb['offline_title'])}</h2><p lang="bn">{e(tb['offline_text'])}</p>
<p><a class="btn btn-main" href="javascript:history.back()">←</a></p></div></div></body></html>""")
    # Studio's "🎬 এই গাইডের Short বানান" list: Bangla guides with at least 2 step pictures, in the order the video bot's
    # guide_short.py picks them (real screenshots first, then drawings; site order inside). Same picture rule as the bot.
    sg = []
    for f in sorted((SRC / "guides" / "bn").glob("*.json")):
        g = load(f)
        pics = []
        for i, st in enumerate(g.get("steps", []), 1):
            if not isinstance(st, dict): continue
            pp = ROOT / "static" / "guides" / st["img"] if st.get("img") else ROOT / "static" / "guides" / g["slug"] / f"{i}.svg" if st.get("art") else None
            if pp and pp.exists(): pics.append(pp.suffix != ".svg")
        if len(pics) >= 2: sg.append({"slug": g["slug"], "title": g["title"], "real": sum(pics), "order": g.get("order", 999)})
    sg.sort(key=lambda x: (-x["real"] // 3, x["order"], x["slug"]))
    # bundled into the worker (worker/studio.js imports it), so it is not a public file
    write(ROOT / "worker" / "guides.gen.json", json.dumps([{"slug": x["slug"], "title": x["title"]} for x in sg], ensure_ascii=False, indent=0) + "\n")
    # the guides that can become a Hindi-Urdu Short (every translated one; the bot makes text cards for steps without a picture)
    hg = []
    for f in sorted((SRC / "guides" / "hi").glob("*.json")):
        b_ = SRC / "guides" / "bn" / f.name
        g = load(b_ if b_.exists() else f)
        hg.append((next((i for i, x in enumerate(sg) if x["slug"] == g["slug"]), 999), g.get("order", 999), g["slug"], g["title"]))
    write(ROOT / "worker" / "guides-hiur.gen.json", json.dumps([{"slug": s_, "title": ti_} for _, _, s_, ti_ in sorted(hg)], ensure_ascii=False, indent=0) + "\n")
    print(f"Built {len(urls)} pages into {OUT}")


if __name__ == "__main__":
    main()
