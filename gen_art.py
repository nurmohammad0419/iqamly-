#!/usr/bin/env python3
"""Draw simple phone illustrations for guide steps into static/guides/<slug>/<n>.svg.

These are clean drawings, not real screenshots: no government logos, no personal data.
Each guide step that has "art" in its JSON gets a picture. Kinds:
  store   - app store page, Install button marked
  login   - two fields + Log in button marked
  otp     - SMS code boxes + Verify button marked
  card    - ID card, one row marked (field: label of the marked row)
  menu    - list of options, one marked (items: [...], pick: index)
  convert - Hijri date -> Gregorian date
  pay     - amount + Pay button marked
Run: python3 gen_art.py  (build.py runs it too)
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
TEAL, INK, MUTED, LINE, AMBER, BG = "#0f766e", "#0f172a", "#64748b", "#e2e8f0", "#f59e0b", "#f8fafc"
e = html.escape


def mark(x, y, w, h):
    """Amber ring around the thing to tap + a small tap dot."""
    return (f'<rect x="{x-5}" y="{y-5}" width="{w+10}" height="{h+10}" rx="12" fill="none" stroke="{AMBER}" stroke-width="3.5"/>'
            f'<circle cx="{x+w-10}" cy="{y+h+6}" r="11" fill="{AMBER}" opacity=".9"/><circle cx="{x+w-10}" cy="{y+h+6}" r="4" fill="#fff"/>')


def field(x, y, w, label, value=""):
    return (f'<text x="{x}" y="{y-6}" font-size="11" fill="{MUTED}">{e(label)}</text>'
            f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
            f'<text x="{x+12}" y="{y+22}" font-size="13" fill="{INK}">{e(value)}</text>')


def button(x, y, w, label, marked=True):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="10" fill="{TEAL}"/>'
         f'<text x="{x+w/2}" y="{y+24}" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">{e(label)}</text>')
    return s + (mark(x, y, w, 38) if marked else "")


def screen(kind, a):
    x0, w = 30, 220
    if kind == "store":
        return (f'<rect x="{x0}" y="90" width="56" height="56" rx="14" fill="{TEAL}"/>'
                f'<text x="{x0+70}" y="112" font-size="15" font-weight="700" fill="{INK}">{e(a.get("name","Official app"))}</text>'
                f'<text x="{x0+70}" y="132" font-size="12" fill="{MUTED}">{e(a.get("by","Official government app"))}</text>'
                + button(x0, 170, w, "Install") +
                f'<rect x="{x0}" y="236" width="{w}" height="130" rx="10" fill="{LINE}" opacity=".6"/>')
    if kind == "login":
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">Log in</text>'
                + field(x0, 132, w, a.get("user", "Iqama number"), "2•••••••••")
                + field(x0, 196, w, "Password", "••••••••")
                + button(x0, 256, w, "Log in"))
    if kind == "otp":
        boxes = "".join(f'<rect x="{x0+i*57}" y="150" width="47" height="52" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                        f'<text x="{x0+i*57+23.5}" y="183" font-size="20" fill="{INK}" text-anchor="middle">•</text>' for i in range(4))
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">Verification code</text>'
                f'<text x="{x0}" y="124" font-size="12" fill="{MUTED}">Enter the code sent by SMS</text>'
                + boxes + button(x0, 230, w, "Verify"))
    if kind == "card":
        rows = a.get("rows", ["Name", "ID number", "Expiry date"])
        pick = a.get("pick", len(rows) - 1)
        out = (f'<rect x="{x0}" y="86" width="{w}" height="{60 + 34*len(rows)}" rx="14" fill="{TEAL}"/>'
               f'<text x="{x0+16}" y="114" font-size="14" font-weight="700" fill="#fff">{e(a.get("title","Digital ID"))}</text>'
               f'<rect x="{x0+w-58}" y="98" width="42" height="48" rx="6" fill="#fff" opacity=".35"/>')
        for i, r in enumerate(rows):
            y = 140 + 34 * i
            out += (f'<text x="{x0+16}" y="{y+16}" font-size="12" fill="#fff" opacity=".85">{e(r)}</text>'
                    f'<rect x="{x0+110}" y="{y+5}" width="70" height="9" rx="4" fill="#fff" opacity=".6"/>')
            if i == pick:
                out += mark(x0 + 8, y, w - 16, 22)
        return out
    if kind == "menu":
        items, pick = a.get("items", []), a.get("pick", 0)
        out = f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">{e(a.get("title","Services"))}</text>'
        for i, it in enumerate(items):
            y = 120 + 50 * i
            out += (f'<rect x="{x0}" y="{y}" width="{w}" height="40" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                    f'<circle cx="{x0+22}" cy="{y+20}" r="9" fill="{TEAL}" opacity=".18"/>'
                    f'<text x="{x0+42}" y="{y+25}" font-size="13" fill="{INK}">{e(it)}</text>'
                    f'<text x="{x0+w-16}" y="{y+25}" font-size="14" fill="{MUTED}">›</text>')
            if i == pick:
                out += mark(x0, y, w, 40)
        return out
    if kind == "convert":
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">Date converter</text>'
                + field(x0, 136, w, "Hijri date", a.get("hijri", "15 / 09 / 1448"))
                + f'<text x="{x0+w/2}" y="200" font-size="22" fill="{TEAL}" text-anchor="middle">↓</text>'
                + field(x0, 222, w, "Gregorian date", a.get("greg", "")) + mark(x0, 222, w, 34))
    if kind == "pay":
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">{e(a.get("title","Payment"))}</text>'
                f'<rect x="{x0}" y="118" width="{w}" height="86" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                f'<text x="{x0+16}" y="146" font-size="12" fill="{MUTED}">{e(a.get("label","Amount due"))}</text>'
                f'<text x="{x0+16}" y="182" font-size="24" font-weight="800" fill="{INK}">••• SAR</text>'
                + button(x0, 226, w, a.get("button", "Pay")))
    raise ValueError(kind)


def phone(kind, a, app):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 420" font-family="Inter,Segoe UI,Roboto,sans-serif">
<rect x="4" y="4" width="272" height="412" rx="34" fill="{INK}"/>
<rect x="14" y="14" width="252" height="392" rx="26" fill="{BG}"/>
<rect x="110" y="22" width="60" height="8" rx="4" fill="{INK}"/>
<rect x="14" y="40" width="252" height="34" fill="#fff"/>
<text x="140" y="62" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">{e(app)}</text>
<line x1="14" y1="74" x2="266" y2="74" stroke="{LINE}"/>
{screen(kind, a)}
<text x="140" y="392" font-size="10" fill="{MUTED}" text-anchor="middle">Illustration — the real screen may look different</text>
</svg>"""


def main():
    n = 0
    for p in (ROOT / "src" / "guides" / "en").glob("*.json"):
        g = json.loads(p.read_text(encoding="utf-8"))
        for i, s in enumerate(g["steps"], 1):
            if isinstance(s, dict) and s.get("art"):
                a = s["art"]
                out = ROOT / "static" / "guides" / g["slug"] / f"{i}.svg"
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(phone(a["kind"], a, a.get("app", g["where"])), encoding="utf-8")
                n += 1
    print(f"Drew {n} step pictures")


if __name__ == "__main__":
    main()
