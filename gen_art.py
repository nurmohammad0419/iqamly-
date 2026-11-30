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
    if kind == "register":
        out = f'<text x="{x0}" y="98" font-size="16" font-weight="700" fill="{INK}">{e(a.get("title","New user registration"))}</text>'
        for i, lab in enumerate(a.get("fields", ["Iqama number", "Date of birth", "Mobile number", "Email"])):
            out += field(x0, 124 + 50 * i, w, lab)
        y = 124 + 50 * len(a.get("fields", [0, 0, 0, 0]))
        return out + button(x0, y, w, a.get("button", "Register"))
    if kind == "pin":
        dots = "".join(f'<circle cx="{x0+22+i*35}" cy="170" r="10" fill="{TEAL if i < 6 else LINE}"/>' for i in range(6))
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">Create your PIN</text>'
                f'<text x="{x0}" y="124" font-size="12" fill="{MUTED}">6 digits — keep it secret</text>'
                + dots + mark(x0, 152, w, 36) + button(x0, 236, w, "Confirm", False))
    if kind == "face":
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">Face verification</text>'
                f'<text x="{x0}" y="122" font-size="12" fill="{MUTED}">Good light · no glasses · no cap</text>'
                f'<ellipse cx="140" cy="230" rx="68" ry="88" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="10 7"/>'
                f'<circle cx="140" cy="215" r="34" fill="{LINE}"/><path d="M92 300c8-34 28-48 48-48s40 14 48 48" fill="{LINE}"/>'
                + mark(68, 138, 144, 184))
    if kind == "pay":
        return (f'<text x="{x0}" y="100" font-size="17" font-weight="700" fill="{INK}">{e(a.get("title","Payment"))}</text>'
                f'<rect x="{x0}" y="118" width="{w}" height="86" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                f'<text x="{x0+16}" y="146" font-size="12" fill="{MUTED}">{e(a.get("label","Amount due"))}</text>'
                f'<text x="{x0+16}" y="182" font-size="24" font-weight="800" fill="{INK}">••• SAR</text>'
                + button(x0, 226, w, a.get("button", "Pay")))
    if kind == "result":
        rows, pick = a.get("rows", []), a.get("pick", -1)
        out = (f'<text x="{x0}" y="100" font-size="16" font-weight="700" fill="{INK}">{e(a.get("title","Result"))}</text>'
               f'<rect x="{x0}" y="114" width="{w}" height="{20 + 44*len(rows)}" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        for i, (lab, val) in enumerate(rows):
            y = 124 + 44 * i
            out += (f'<text x="{x0+14}" y="{y+15}" font-size="11" fill="{MUTED}">{e(lab)}</text>'
                    f'<text x="{x0+14}" y="{y+33}" font-size="13" font-weight="600" fill="{INK}">{e(val)}</text>')
            if i < len(rows) - 1:
                out += f'<line x1="{x0+10}" y1="{y+42}" x2="{x0+w-10}" y2="{y+42}" stroke="{LINE}"/>'
            if i == pick:
                out += mark(x0 + 6, y + 1, w - 12, 38)
        if a.get("button"):
            out += button(x0, 134 + 44 * len(rows), w, a["button"])
        return out
    raise ValueError(kind)


def icon(name, x, y):
    """Small flat drawings for real-world steps. (x, y) = top-left of a 120x120 box."""
    T, I, L, A = TEAL, INK, LINE, AMBER
    if name == "counter":
        return (f'<rect x="{x}" y="{y+50}" width="120" height="60" rx="8" fill="{T}"/>'
                f'<rect x="{x+10}" y="{y}" width="100" height="34" rx="6" fill="#fff" stroke="{T}" stroke-width="3"/>'
                f'<text x="{x+60}" y="{y+23}" font-size="13" font-weight="700" fill="{T}" text-anchor="middle">SIM</text>'
                f'<circle cx="{x+60}" cy="{y+40}" r="8" fill="{A}"/>')
    if name == "passport":
        return (f'<rect x="{x+20}" y="{y}" width="80" height="110" rx="8" fill="{T}"/>'
                f'<circle cx="{x+60}" cy="{y+42}" r="18" fill="none" stroke="#fff" stroke-width="3"/>'
                f'<rect x="{x+35}" y="{y+76}" width="50" height="6" rx="3" fill="#fff"/><rect x="{x+42}" y="{y+88}" width="36" height="6" rx="3" fill="#fff" opacity=".7"/>')
    if name == "iqama":
        return (f'<rect x="{x}" y="{y+20}" width="120" height="76" rx="10" fill="{T}"/>'
                f'<circle cx="{x+30}" cy="{y+52}" r="13" fill="#fff" opacity=".85"/>'
                f'<rect x="{x+54}" y="{y+42}" width="52" height="7" rx="3" fill="#fff"/><rect x="{x+54}" y="{y+58}" width="38" height="7" rx="3" fill="{A}"/>')
    if name == "finger":
        rings = "".join(f'<path d="M{x+60-r} {y+70} a{r} {r+8} 0 0 1 {2*r} 0" fill="none" stroke="{T}" stroke-width="4" stroke-linecap="round"/>' for r in (12, 24, 36, 48))
        return f'<rect x="{x}" y="{y+70}" width="120" height="40" rx="8" fill="{I}"/><rect x="{x+28}" y="{y+76}" width="64" height="10" rx="4" fill="{A}"/>' + rings
    if name == "sim":
        return (f'<path d="M{x+25} {y} h55 l25 25 v85 h-80 z" fill="{T}"/>'
                f'<rect x="{x+42}" y="{y+42}" width="40" height="46" rx="6" fill="{A}"/><path d="M{x+42} {y+58}h40M{x+42} {y+72}h40M{x+62} {y+42}v46" stroke="{T}" stroke-width="2"/>')
    if name == "store_ok":
        return (f'<rect x="{x}" y="{y+30}" width="120" height="80" rx="6" fill="#fff" stroke="{T}" stroke-width="3"/>'
                f'<path d="M{x-4} {y+30} l14 -26 h100 l14 26 z" fill="{T}"/><rect x="{x+46}" y="{y+62}" width="28" height="48" fill="{T}" opacity=".25"/>'
                f'<circle cx="{x+104}" cy="{y+16}" r="16" fill="#16a34a"/><path d="M{x+96} {y+16} l6 6 l10 -12" fill="none" stroke="#fff" stroke-width="4"/>')
    if name == "shop_no":
        return (f'<rect x="{x}" y="{y+30}" width="120" height="80" rx="6" fill="#fff" stroke="{L}" stroke-width="3"/>'
                f'<rect x="{x}" y="{y+14}" width="120" height="18" fill="{L}"/>'
                f'<circle cx="{x+104}" cy="{y+16}" r="16" fill="#dc2626"/><path d="M{x+97} {y+9} l14 14 M{x+111} {y+9} l-14 14" stroke="#fff" stroke-width="4"/>')
    if name == "arrow":
        return f'<path d="M{x+10} {y+60} h90 m-22 -20 l22 20 l-22 20" fill="none" stroke="{A}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    if name == "phone_ok":
        return (f'<rect x="{x+30}" y="{y}" width="60" height="110" rx="12" fill="{I}"/><rect x="{x+36}" y="{y+10}" width="48" height="86" rx="6" fill="#fff"/>'
                f'<circle cx="{x+60}" cy="{y+53}" r="18" fill="#16a34a"/><path d="M{x+51} {y+53} l6 6 l12 -13" fill="none" stroke="#fff" stroke-width="4"/>')
    if name == "kiosk":
        return (f'<rect x="{x+25}" y="{y}" width="70" height="110" rx="10" fill="{T}"/><rect x="{x+33}" y="{y+10}" width="54" height="40" rx="4" fill="#fff"/>'
                f'<rect x="{x+40}" y="{y+62}" width="40" height="8" rx="4" fill="{A}"/>')
    if name == "bank":
        return (f'<path d="M{x} {y+34} L{x+60} {y} L{x+120} {y+34} z" fill="{T}"/>'
                + "".join(f'<rect x="{x+12+k*26}" y="{y+40}" width="14" height="52" fill="{T}" opacity=".8"/>' for k in range(4))
                + f'<rect x="{x}" y="{y+96}" width="120" height="14" fill="{T}"/>')
    if name == "office":
        return (f'<rect x="{x+10}" y="{y+20}" width="100" height="90" rx="4" fill="#fff" stroke="{T}" stroke-width="3"/>'
                + "".join(f'<rect x="{x+22+(k%3)*28}" y="{y+34+(k//3)*24}" width="18" height="14" fill="{T}" opacity=".5"/>' for k in range(6))
                + f'<rect x="{x+48}" y="{y+84}" width="24" height="26" fill="{T}"/>')
    raise ValueError(name)


def scene_svg(a):
    """A card with up to 3 drawings in a row, each with a short label, plus a caption."""
    items = a["items"]
    n = len(items)
    W = 300
    gap = (W - 120 * n) / (n + 1) if n < 3 else 0
    out = ""
    for k, it in enumerate(items):
        x = gap + k * (120 + gap) if n < 3 else k * 100 - 10 + 0
        scale = 1 if n < 3 else 0.75
        cx = x + 60
        out += f'<g transform="translate({cx},{40}) scale({scale}) translate({-cx},{-40})">{icon(it["icon"], x, 40)}</g>'
        if it.get("label"):
            out += f'<text x="{cx}" y="{40 + 120*scale + 22}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">{e(it["label"])}</text>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 230" font-family="Inter,Segoe UI,Roboto,sans-serif">
<rect width="{W}" height="230" rx="18" fill="{BG}" stroke="{LINE}"/>
<text x="{W/2}" y="26" font-size="13" font-weight="700" fill="{TEAL}" text-anchor="middle">{e(a.get("title",""))}</text>
{out}
<text x="{W/2}" y="218" font-size="10" fill="{MUTED}" text-anchor="middle">Illustration</text>
</svg>"""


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
                svg = scene_svg(a) if a["kind"] == "scene" else phone(a["kind"], a, a.get("app", g["where"]))
                out.write_text(svg, encoding="utf-8")
                n += 1
    print(f"Drew {n} step pictures")


if __name__ == "__main__":
    main()
