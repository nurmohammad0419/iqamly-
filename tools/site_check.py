#!/usr/bin/env python3
"""Two reports about the site, written as Markdown (Bangla) for a GitHub issue.

  python3 tools/site_check.py links report.md     outside links on the built pages that no longer open
  python3 tools/site_check.py old report.md       guides last checked more than OLD_DAYS ago

Run by .github/workflows/site-check.yml. Standard library only; changes nothing on the site.
Prints the number of things to look at. Exits with an error only if the check itself breaks.
"""
import collections, concurrent.futures, datetime, html, http.client, json, re, socket, ssl, sys, time
import urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://iqamly.com"
OLD_DAYS = 60
# share buttons and app-only addresses: they answer scripts differently from people
SKIP = {"wa.me", "whatsapp.com", "www.facebook.com", "www.tiktok.com", "www.youtube.com", "youtu.be"}
UA = "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36"
LINK = re.compile(r'<a\b[^>]*?\bhref="(https?://[^"]+)"')


def collect(site):
    """{outside url: [pages that link to it]}"""
    found = collections.defaultdict(set)
    for f in site.rglob("*.html"):
        page = "/" + f.relative_to(site).as_posix().removesuffix("index.html")
        for h in LINK.findall(f.read_text(encoding="utf-8")):
            u = html.unescape(h).split("#")[0]
            host = urllib.parse.urlsplit(u).hostname or ""
            if host not in SKIP and host != "iqamly.com":
                found[u].add(page)
    return {u: sorted(p) for u, p in found.items()}


def classify(code):
    """404 and 410 mean the page is gone; any other error may only be the site refusing a script."""
    if code in (404, 410):
        return "broken"
    return "ok" if 200 <= code < 400 else "look"


def fetch(url):
    # addresses may hold Arabic letters or spaces: escape those, keep what is already escaped
    safe = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")
    req = urllib.request.Request(safe, headers={"User-Agent": UA, "Accept": "text/html,*/*", "Accept-Language": "en,ar;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return classify(r.status), f"HTTP {r.status}"
    except urllib.error.HTTPError as e:
        return classify(e.code), f"HTTP {e.code}"
    except urllib.error.URLError as e:
        if isinstance(e.reason, socket.gaierror):
            return "broken", "ঠিকানাটাই পাওয়া যায়নি (DNS)"
        if isinstance(e.reason, ssl.SSLError):
            return "look", "নিরাপত্তা সনদে (SSL) সমস্যা"
        return "look", "সংযোগ হয়নি"
    except (OSError, http.client.HTTPException, ValueError):
        return "look", "সংযোগ হয়নি বা সময় শেষ"


def check(url):
    res = fetch(url)
    if res[0] != "ok":
        time.sleep(5)
        res = fetch(url)
    return url, res


def links_report(results, pages):
    out = []
    for kind, title in (("broken", "## ❌ ভাঙা লিংক — ঠিক করতে হবে"),
                        ("look", "## 👀 হাতে খুলে দেখুন\n\nসাইটগুলো হয়তো ঠিকই আছে, শুধু বটকে ঢুকতে দেয়নি। ফোনে একবার খুলে দেখুন।")):
        rows = sorted((u, why) for u, (k, why) in results.items() if k == kind)
        if rows:
            out += [title, ""]
            for u, why in rows:
                p = pages[u]
                more = f" (+{len(p) - 3})" if len(p) > 3 else ""
                out.append(f"- {u} — {why}  \n  পাতা: " + ", ".join(f"[{x}]({DOMAIN}{x})" for x in p[:3]) + more)
            out.append("")
    return "\n".join(out)


def old_guides(guides, today):
    """[(days, slug, title, langs)] — oldest first, one row per guide"""
    rows = {}
    for lang, g in guides:
        try:
            days = (today - datetime.date.fromisoformat(g.get("last_checked") or "")).days
        except ValueError:
            days = 9999
        if days > OLD_DAYS:
            r = rows.setdefault(g["slug"], [days, g["title"], []])
            r[0] = max(r[0], days)
            r[2].append(lang)
            if lang == "bn":
                r[1] = g["title"]
    return sorted(((d, s, t, sorted(l)) for s, (d, t, l) in rows.items()), key=lambda r: (-r[0], r[1]))


def main(mode, out):
    if mode == "links":
        pages = collect(ROOT / "site")
        if not pages:
            sys.exit("no outside links found: is site/ built?")
        with concurrent.futures.ThreadPoolExecutor(8) as ex:
            results = dict(ex.map(check, pages))
        n = collections.Counter(k for k, _ in results.values())
        if not n["ok"]:
            sys.exit("no link opened at all: the network is the problem, not the links")
        todo = n["broken"] + n["look"]
        head = f"{len(pages)}টা লিংক দেখা হয়েছে: ✅ {n['ok']} ঠিক, ❌ {n['broken']} ভাঙা, 👀 {n['look']} হাতে দেখার।\n\n"
        body = head + links_report(results, pages)
    elif mode == "old":
        guides = [(f.parent.name, json.loads(f.read_text(encoding="utf-8"))) for f in (ROOT / "src/guides").glob("*/*.json")]
        rows = old_guides(guides, datetime.date.today())
        todo = len(rows)
        body = f"{todo}টা গাইড {OLD_DAYS} দিনের বেশি আগে চেক করা। ফি ও নিয়ম অফিসিয়াল পাতার সাথে মিলিয়ে `last_checked` তারিখ বদলান।\n\n"
        for d, s, t, l in rows:
            age = "তারিখ নেই" if d == 9999 else f"{d} দিন"
            body += f"- [ ] [{t}]({DOMAIN}/{l[0]}/guides/{s}/) — {age} ({', '.join(l)})\n"
    else:
        sys.exit(__doc__)
    Path(out).write_text(body[:60000], encoding="utf-8")   # GitHub's limit for an issue is 65536
    print(todo)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
