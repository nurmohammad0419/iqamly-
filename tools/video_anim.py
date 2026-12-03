#!/usr/bin/env python3
"""Iqamly video bot — "screen recording" style.

Looks like a real phone recording: the phone fills the video, a touch dot moves to
the button marked with the amber ring, taps it, and the next screen slides in.
Long screenshots scroll like a real phone.

  python3 tools/video_anim.py check-huroob             # Bangla, tall (Shorts) + wide (YouTube)
  python3 tools/video_anim.py check-huroob --lang en
  python3 tools/video_anim.py --all                     # every guide with real screenshots
  python3 tools/video_anim.py check-huroob --music bg.mp3

Voice (optional): tools/voice/<lang>/<slug>/0.mp3 (intro), 1.mp3 … (steps), end.mp3
(m4a/mp3/wav/ogg). voice_script.txt is written next to the video: paste each line
into an AI voice tool or read it yourself, and save with the file name shown.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from video_bot import TXT, plain, find_voice, audio_len, run, SRC, STATIC, OUT, DOMAIN  # noqa: E402

FPS = 30
FONTS = ROOT / "tools" / "fonts"
INTER = "/usr/share/fonts/opentype/inter/Inter-{w}.otf"
TEAL, TEAL_D, AMBER = (15, 118, 110), (11, 79, 74), (245, 158, 11)


# ---------- text with Bangla + Latin fonts ----------
_fc = {}
def fnt(script, size, bold=True):
    k = (script, size, bold)
    if k not in _fc:
        if script == "bn":
            _fc[k] = ImageFont.truetype(str(FONTS / f"NotoSansBengali-{'Bold' if bold else 'SemiBold'}.ttf"), size,
                                        layout_engine=ImageFont.Layout.RAQM)
        else:
            _fc[k] = ImageFont.truetype(INTER.format(w="Bold" if bold else "SemiBold"), size)
    return _fc[k]

BN_RE = re.compile(r"[ঀ-৿।॥]+")

def runs(word):
    out, i = [], 0
    for m in BN_RE.finditer(word):
        if m.start() > i: out.append(("la", word[i:m.start()]))
        out.append(("bn", m.group())); i = m.end()
    if i < len(word): out.append(("la", word[i:]))
    return out

def wlen(word, size, bold):
    return sum(fnt(s, size, bold).getlength(t) for s, t in runs(word))

def wrap(text, size, width, bold=True):
    lines, cur, cw = [], [], 0
    sp = fnt("la", size, bold).getlength(" ")
    for w in text.split():
        L = wlen(w, size, bold)
        if cur and cw + sp + L > width:
            lines.append(cur); cur, cw = [w], L
        else:
            cw = cw + (sp if cur else 0) + L; cur.append(w)
    if cur: lines.append(cur)
    return lines

def draw_lines(d, xy, lines, size, fill, bold=True, lh=1.5, center_w=None):
    x0, y = xy
    sp = fnt("la", size, bold).getlength(" ")
    for ln in lines:
        lw = sum(wlen(w, size, bold) for w in ln) + sp * (len(ln) - 1)
        x = x0 + ((center_w - lw) / 2 if center_w else 0)
        for w in ln:
            for s, t in runs(w):
                d.text((x, y), t, font=fnt(s, size, bold), fill=fill, anchor="ls" if False else None)
                x += fnt(s, size, bold).getlength(t)
            x += sp
        y += size * lh
    return y

def clean_caption(t):
    t = plain(t).replace("⋯", "...").replace("…", "...")
    t = re.sub(r"[؀-ۿ]+", "", t)            # Arabic is on the screenshot itself
    t = re.sub(r"\(\s*[,—–-]?\s*\)", "", t).replace("( —", "(").replace("()", "")
    return re.sub(r"\s+", " ", t).strip()

def fit_text(text, width, max_h, sizes=(46, 42, 38, 34, 30, 27, 24), bold=True):
    for s in sizes:
        lines = wrap(text, s, width, bold)
        if len(lines) * s * 1.5 <= max_h:
            return s, lines
    s = sizes[-1]
    return s, wrap(text, s, width, bold)


# ---------- amber ring detection ----------
def find_rings(img):
    a = np.asarray(img.convert("RGB")).astype(int)
    m = (abs(a[..., 0] - 245) < 40) & (abs(a[..., 1] - 158) < 45) & (a[..., 2] < 90)
    rows = np.where(m.sum(1) > 2)[0]
    if len(rows) == 0: return []
    groups, start, prev = [], rows[0], rows[0]
    for r in rows[1:]:
        if r - prev > 12:
            groups.append((start, prev)); start = r
        prev = r
    groups.append((start, prev))
    boxes = []
    for y0, y1 in groups:
        if y1 - y0 < 18: continue
        cols = np.where(m[y0:y1 + 1].sum(0) > 0)[0]
        if len(cols) < 10: continue
        boxes.append((int(cols[0]), int(y0), int(cols[-1]), int(y1)))
    return boxes


def ease(t): return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, t)))


# ---------- layout ----------
LAYOUT = {
    "tall": dict(W=1080, H=1920, sw=660, sh=1430, px=None, py=330, cap=(50, 60, 980, 250)),
    "wide": dict(W=1920, H=1080, sw=440, sh=953, px=330, py=None, cap=(820, 0, 1000, 0)),
}

def make_bg(L):
    W, H = L["W"], L["H"]
    g = np.linspace(0, 1, H)[:, None]
    base = (np.array(TEAL_D)[None, None, :] * (1 - g[..., None]) + np.array(TEAL)[None, None, :] * g[..., None])
    bg = Image.fromarray(np.repeat(base, W, axis=1).astype("uint8"))
    d = ImageDraw.Draw(bg, "RGBA")
    for i in range(0, W + 200, 160):
        for j in range(0, H + 200, 160):
            cx, cy = i + (80 if (j // 160) % 2 else 0), j
            pts = [(cx + 28 * math.cos(k * math.pi / 4 + math.pi / 8) * (1 if k % 2 == 0 else .55),
                    cy + 28 * math.sin(k * math.pi / 4 + math.pi / 8) * (1 if k % 2 == 0 else .55)) for k in range(8)]
            d.polygon(pts, outline=(255, 255, 255, 22))
    return bg

def phone_frame(L):
    sw, sh = L["sw"], L["sh"]
    bez, r = 22, 70
    fr = Image.new("RGBA", (sw + bez * 2, sh + bez * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(fr)
    d.rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), r, fill=(12, 16, 28, 255))
    d.rounded_rectangle((bez, bez, bez + sw - 1, bez + sh - 1), r - 18, fill=(0, 0, 0, 0))
    # dynamic island
    iw = int(sw * 0.3); d.rounded_rectangle(((fr.width - iw) // 2, bez + 14, (fr.width + iw) // 2, bez + 48), 17, fill=(0, 0, 0, 255))
    mask = Image.new("L", (sw, sh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, sw - 1, sh - 1), r - 18, fill=255)
    shadow = Image.new("RGBA", (fr.width + 80, fr.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((40, 50, 40 + fr.width, 50 + fr.height), r, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    return fr, mask, shadow, bez


def screen_from(img_path, sw, sh, art=False):
    im = Image.open(img_path).convert("RGB")
    sc = sw / im.width
    big = im.resize((sw, max(1, int(im.height * sc))), Image.LANCZOS)
    rings = [tuple(int(v * sc) for v in b) for b in find_rings(im)]
    if big.height < sh:      # short crop: centre it on a matching background
        edge = np.asarray(big)[-3:].reshape(-1, 3).mean(0).astype(int)
        top_edge = np.asarray(big)[:3].reshape(-1, 3).mean(0).astype(int)
        canvas = Image.new("RGB", (sw, sh), tuple(edge))
        oy = max(90, (sh - big.height) // 2) if not art else (sh - big.height) // 2
        oy = min(oy, sh - big.height)
        ImageDraw.Draw(canvas).rectangle((0, 0, sw, oy), fill=tuple(top_edge))
        canvas.paste(big, (0, oy))
        rings = [(a, b + oy, c, d) for a, b, c, d in rings]
        return canvas, rings
    return big, rings


def text_screen(sw, sh, icon_text, title, lang, sub=None):
    s = Image.new("RGB", (sw, sh), (247, 250, 252))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((40, sh // 2 - 330, sw - 40, sh // 2 + 330), 40, fill=(255, 255, 255), outline=(226, 232, 240), width=3)
    logo = Image.open(ROOT / "static" / "assets" / "icon-192.png").convert("RGBA").resize((150, 150))
    s.paste(logo, ((sw - 150) // 2, sh // 2 - 280), logo)
    size, lines = fit_text(title, sw - 140, 300, sizes=(44, 40, 36, 32, 28))
    draw_lines(d, (70, sh // 2 - 70), lines, size, (15, 23, 42), center_w=sw - 140)
    if sub:
        size2, l2 = fit_text(sub, sw - 140, 120, sizes=(28, 24, 22), bold=False)
        draw_lines(d, (70, sh // 2 + 200), l2, size2, TEAL, bold=False, center_w=sw - 140)
    return s


def caption_card(L, badge, text, lang):
    W = L["W"]
    if L["W"] < L["H"]:
        x0, y0, w, h = L["cap"]
    else:
        w, h = 960, 700; x0 = L["W"] - w - 90; y0 = 0
    card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    size, lines = fit_text(text, w - 90, h - 140 if L["W"] < L["H"] else 520,
                           sizes=(44, 40, 36, 33, 30, 27) if L["W"] < L["H"] else (54, 50, 46, 42, 38, 34))
    real_h = int(110 + len(lines) * size * 1.5 + 30)
    real_h = min(max(real_h, 200), h)
    d.rounded_rectangle((0, 0, w - 1, real_h - 1), 34, fill=(255, 255, 255, 250))
    if badge:
        bw = int(wlen(badge, 30, True) + 50)
        d.rounded_rectangle((40, 30, 40 + bw, 80), 25, fill=AMBER)
        draw_lines(d, (65, 33), [badge.split()], 30, (59, 35, 0))
    draw_lines(d, (45, 100 if badge else 50), lines, size, (15, 23, 42))
    card = card.crop((0, 0, w, real_h))
    if L["W"] < L["H"]:
        return card, (x0, y0 + (h - real_h) // 2)
    return card, (x0, (L["H"] - real_h) // 2)


def touch_dot(r=36):
    s = r * 2 + 8
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((4, 4, s - 4, s - 4), fill=(255, 255, 255, 150), outline=(120, 120, 130, 200), width=3)
    return im


# ---------- main render ----------
def make(slug, lang, sizes, music=None):
    g = json.loads((SRC / "guides" / lang / f"{slug}.json").read_text())
    t = TXT[lang]
    url = f"iqamly.com/{lang}/guides/{slug}/"
    out_dir = OUT / lang / slug; out_dir.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())

    steps = g["steps"]
    # slide list: (kind, image_path|None, caption, voice_key, badge)
    slides = [("intro", None, clean_caption(g["title"]), "0", t["guide"])]
    for i, s in enumerate(steps, 1):
        txt = clean_caption(s if isinstance(s, str) else s["text"])
        img = None
        if isinstance(s, dict) and s.get("img") and (STATIC / "guides" / s["img"]).exists():
            img = STATIC / "guides" / s["img"]
        elif isinstance(s, dict) and s.get("art") and (STATIC / "guides" / slug / f"{i}.svg").exists():
            img = tmp / f"art{i}.png"
            subprocess.run(["rsvg-convert", "-w", "900", str(STATIC / "guides" / slug / f"{i}.svg"), "-o", str(img)], check=True)
        slides.append(("step", img, txt, str(i), f"{t['step']} {i}/{len(steps)}"))
    slides.append(("outro", None, f"{t['full']} {url}", "end", None))

    # voice script for AI voice tools / recording
    vs = [f"# {g['title']}", "# Save each line as the file name shown, in tools/voice/%s/%s/" % (lang, slug), ""]
    for kind, img, cap, key, badge in slides:
        line = cap if kind != "outro" else (t["full"] + " iqamly.com. " + t["safe"].replace("🔒 ", ""))
        vs.append(f"[{key}.mp3]  {line}")
    (out_dir / "voice_script.txt").write_text("\n".join(vs) + "\n")

    durs, voices = [], []
    for kind, img, cap, key, badge in slides:
        v = find_voice(lang, slug, key)
        base = 3.5 if kind == "intro" else 5.0 if kind == "outro" else min(14, max(5.5, len(cap) / 12 + 2))
        durs.append(round(max((audio_len(v) or 0) + 0.9, 3.0) if v else base, 2)); voices.append(v)

    # audio track
    parts = []
    for i, (d_, v) in enumerate(zip(durs, voices)):
        a = tmp / f"a{i}.wav"
        if v:
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(v), "-af", f"adelay=350|350,apad,atrim=0:{d_}", "-ar", "44100", "-ac", "2", str(a)])
        else:
            run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(d_), str(a)])
        parts.append(a)
    (tmp / "a.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    voice_track = tmp / "voice.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "a.txt"), "-c", "copy", str(voice_track)])
    if music:
        mixed = tmp / "mixed.wav"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(voice_track), "-stream_loop", "-1", "-i", str(music),
             "-filter_complex", "[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]", "-map", "[a]", str(mixed)])
        voice_track = mixed

    results = {}
    for size in sizes:
        L = LAYOUT[size]; W, H, sw, sh = L["W"], L["H"], L["sw"], L["sh"]
        bg = make_bg(L)
        fr, mask, shadow, bez = phone_frame(L)
        px = L["px"] if L["px"] is not None else (W - fr.width) // 2
        py = L["py"] if L["py"] is not None else (H - fr.height) // 2
        sx, sy = px + bez, py + bez
        # brand
        bd = ImageDraw.Draw(bg)
        logo = Image.open(ROOT / "static" / "assets" / "icon-192.png").convert("RGBA").resize((54, 54))
        bpos = (40, H - 80) if size == "tall" else (60, 40)
        bg.paste(logo, bpos, logo); bd.text((bpos[0] + 68, bpos[1] + 8), "Iqamly", font=fnt("la", 34), fill="white")
        bd.text((W - 40, bpos[1] + 12), "iqamly.com", font=fnt("la", 28, False), fill=(204, 251, 241), anchor="ra")
        bg.paste(shadow, (px - 40, py - 40), shadow)
        dot = touch_dot()

        # prepare screens
        screens = []
        prev_screen, prev_rings = None, []
        for kind, img, cap, key, badge in slides:
            if kind == "intro":
                sc, rings = text_screen(sw, sh, None, g["title"], lang, t["free"]), []
            elif kind == "outro":
                sc, rings = text_screen(sw, sh, None, t["full"], lang, url), []
            elif img:
                sc, rings = screen_from(img, sw, sh, art=str(img).endswith(".png") and "art" in img.name)
            else:
                sc, rings = (prev_screen or text_screen(sw, sh, None, g["title"], lang)), []
            screens.append((sc, rings, kind == "step" and img is None))
            prev_screen = sc

        cards = [caption_card(L, badge, cap if kind != "outro" else t["safe"], lang) for kind, img, cap, key, badge in slides]

        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-i", str(voice_track), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
                               "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                               str(out_dir / f"{size}.mp4")], stdin=subprocess.PIPE)
        for si, ((sc, rings, dim), dur) in enumerate(zip(screens, durs)):
            n = int(dur * FPS)
            prev = screens[si - 1][0] if si else None
            card, cpos = cards[si]
            # scroll: show ring in view
            maxoff = max(0, sc.height - sh)
            def want(rb): return int(min(max((rb[1] + rb[3]) / 2 - sh * 0.55, 0), maxoff))
            taps, tl = [], [(0.0, 0)]
            tcur = 0.9
            for k, rb in enumerate(rings[:3]):
                w_ = want(rb)
                if w_ != tl[-1][1]:
                    tl.append((tcur, w_)); tcur += 0.8          # scroll first, then tap
                taps.append((tcur + 0.8, rb, w_)); tl.append((tcur + 0.8, w_)); tcur += 1.7
            def offset_at(x):
                o = tl[0][1]
                for (ta, oa), (tb, ob) in zip(tl, tl[1:]):
                    if x >= tb: o = ob
                    elif x > ta and ob != oa: return int(oa + (ob - oa) * ease((x - ta) / min(0.8, tb - ta)))
                return o
            target_off = 1 if maxoff else 0
            for f in range(n):
                tt = f / FPS
                frame = bg.copy()
                # screen content with slide-in transition
                off = offset_at(tt) if maxoff else 0
                view = sc.crop((0, off, sw, off + sh)) if sc.height > sh else sc
                if dim:
                    view = Image.blend(view, Image.new("RGB", view.size, (255, 255, 255)), 0.35)
                screen = Image.new("RGB", (sw, sh), (255, 255, 255)); screen.paste(view, (0, 0))
                if prev is not None and tt < 0.45 and not dim:
                    p = ease(tt / 0.45)
                    pv = prev.crop((0, 0, sw, sh)) if prev.height > sh else prev
                    comp = Image.new("RGB", (sw, sh)); comp.paste(pv, (int(-sw * 0.3 * p), 0)); comp.paste(screen, (int(sw * (1 - p)), 0))
                    screen = comp
                frame.paste(screen, (sx, sy), mask)
                frame.paste(fr, (px, py), fr)
                fd = ImageDraw.Draw(frame, "RGBA")
                # touch dot: move → tap → ripple
                for k, (tap_t, rb, _w) in enumerate(taps):
                    cx, cy = (rb[0] + rb[2]) / 2, (rb[1] + rb[3]) / 2 - off
                    if not (0 <= cy <= sh): continue
                    start = (sw * 0.62, sh * 0.92) if k == 0 else ((taps[k-1][1][0] + taps[k-1][1][2]) / 2, (taps[k-1][1][1] + taps[k-1][1][3]) / 2 - taps[k-1][2])
                    mv0 = tap_t - 0.8
                    if mv0 <= tt <= tap_t + 0.6 and (k == len(taps) - 1 or tt < taps[k + 1][0] - 0.8):
                        p = ease((tt - mv0) / 0.8)
                        x, y = start[0] + (cx - start[0]) * p, start[1] + (cy - start[1]) * p
                        sc_ = 0.82 if abs(tt - tap_t) < 0.12 else 1.0
                        dd = dot.resize((int(dot.width * sc_), int(dot.height * sc_)))
                        frame.paste(dd, (int(sx + x - dd.width / 2), int(sy + y - dd.height / 2)), dd)
                    if tap_t <= tt <= tap_t + 0.7:
                        rp = (tt - tap_t) / 0.7
                        rr = 30 + 70 * rp
                        fd.ellipse((sx + cx - rr, sy + cy - rr, sx + cx + rr, sy + cy + rr), outline=AMBER + (int(255 * (1 - rp)),), width=6)
                # caption card fades/slides in
                cp = ease((tt - 0.15) / 0.45)
                if cp > 0:
                    c = card if cp >= 1 else Image.blend(Image.new("RGBA", card.size, (0, 0, 0, 0)), card, cp)
                    frame.paste(c, (cpos[0], int(cpos[1] + 30 * (1 - cp))), c)
                # progress bar
                total = sum(durs); done = sum(durs[:si]) + tt
                fd.rectangle((0, H - 10, int(W * done / total), H), fill=AMBER)
                ff.stdin.write(frame.tobytes())
        ff.stdin.close(); ff.wait()
        results[size] = out_dir / f"{size}.mp4"
        if size == "wide":
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.5", "-i", str(results[size]), "-frames:v", "1", str(out_dir / "thumb.png")])

    # YouTube text
    chap, at = [], 0.0
    names = [t["intro"]] + [f"{t['step']} {i}" for i in range(1, len(steps) + 1)] + [t["outro"]]
    for nm, d_ in zip(names, durs):
        chap.append(f"{int(at)//60}:{int(at)%60:02d} {nm}"); at += d_
    gurl = f"{DOMAIN}/{lang}/guides/{slug}/"
    desc = "\n".join([g["summary"], "", f"👉 {t['full']} {gurl}", "", f"{t['where']}: {g['where']}", f"{t['fee']}: {g['fee']}", "",
                      f"{t['chapters']}:"] + chap + ["", t["safe"], "", t["note"], "", "#Iqamly #Saudi #Absher #Probashi"])
    (out_dir / "youtube.txt").write_text(f"TITLE:\n{g['title']} | Iqamly\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nIqamly, Saudi Arabia, Absher, Qiwa, iqama, expat, প্রবাসী, সৌদি\n")
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"✓ {lang}/{slug}: {', '.join(p.name for p in results.values())} ({sum(durs):.0f}s, voice {sum(1 for v in voices if v)}/{len(voices)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", nargs="?"); ap.add_argument("--lang", default="bn")
    ap.add_argument("--size", default="tall,wide"); ap.add_argument("--music"); ap.add_argument("--all", action="store_true")
    a = ap.parse_args(); sizes = [s for s in a.size.split(",") if s in LAYOUT]
    if a.all:
        for p in sorted((SRC / "guides" / a.lang).glob("*.json")):
            g = json.loads(p.read_text())
            if g.get("verified"): make(g["slug"], a.lang, sizes, a.music)
    elif a.slug: make(a.slug, a.lang, sizes, a.music)
    else: ap.print_help()


if __name__ == "__main__":
    main()
