#!/usr/bin/env python3
"""Iqamly video bot — turns a guide into a ready-to-upload video.

  python3 tools/video_bot.py check-huroob            # Bangla, wide + tall
  python3 tools/video_bot.py check-huroob --lang en
  python3 tools/video_bot.py --all                    # every guide with real screenshots
  python3 tools/video_bot.py check-huroob --music music.mp3

Voice (optional): put recordings in  tools/voice/<lang>/<slug>/  named
  0.m4a (intro), 1.m4a, 2.m4a ... (one per step), end.m4a (outro)
Any of m4a / mp3 / wav / ogg works. A slide lasts as long as its recording.

Output: video/<lang>/<slug>/wide.mp4 (YouTube), tall.mp4 (Shorts/Reels),
        youtube.txt (title, description with chapters, tags), thumb.png
"""
import argparse, json, re, shutil, subprocess, sys, tempfile, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, STATIC, OUT = ROOT / "src", ROOT / "static", ROOT / "video"
VOICE = ROOT / "tools" / "voice"
FONTS = ROOT / "tools" / "fonts"
DOMAIN = "https://iqamly.com"
SIZES = {"wide": (1920, 1080), "tall": (1080, 1920)}

TXT = {
    "bn": dict(step="ধাপ", of="এর", guide="ধাপে ধাপে গাইড", full="পুরো গাইড আর আরও তথ্য:",
               safe="🔒 পাসওয়ার্ড, OTP বা Nafath নম্বর কাউকে দেবেন না", free="বিনা খরচে · আপনার ভাষায়",
               sub="সাবস্ক্রাইব করুন — নতুন গাইড আসছে", chapters="অধ্যায়", intro="শুরু", outro="শেষ কথা",
               fee="খরচ", time="সময়", minutes="মিনিট", where="কোথায়",
               note="Iqamly একটি স্বাধীন গাইড, কোনো সরকারি প্রতিষ্ঠান নয়। সবসময় অফিসিয়াল অ্যাপে যা দেখছেন সেটাই মানবেন।"),
    "en": dict(step="Step", of="of", guide="Step-by-step guide", full="Full guide and more help:",
               safe="🔒 Never share your password, OTP or Nafath number", free="Free · in your language",
               sub="Subscribe — new guides every week", chapters="Chapters", intro="Intro", outro="Wrap-up",
               fee="Fee", time="Time", minutes="min", where="Where",
               note="Iqamly is an independent guide, not a government body. Always follow what the official app shows."),
}


def plain(t):
    """Remove [label](link) markup → label."""
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)


def font_css():
    faces = "".join(
        f"@font-face{{font-family:NB;src:url('file://{FONTS}/NotoSansBengali-{w}.ttf');font-weight:{n}}}"
        for w, n in [("Regular", 400), ("SemiBold", 600), ("Bold", 800)])
    return faces


CSS = """
*{box-sizing:border-box;margin:0}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:NB,Inter,'Noto Sans',sans-serif;color:#0f172a;
 background:radial-gradient(1200px 700px at 85%% -10%%,#14b8a6 0,transparent 60%%),linear-gradient(160deg,#0b4f4a,#0f766e 55%%,#115e59)}
.pat{position:absolute;inset:0;opacity:.08;background-image:url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='80'%%3E%%3Cpath d='M40 4l9 27h28l-23 17 9 27-23-17-23 17 9-27L3 31h28z' fill='none' stroke='white' stroke-width='2'/%%3E%%3C/svg%%3E")}
.brand{position:absolute;top:%(pad)dpx;left:%(pad)dpx;display:flex;align-items:center;gap:16px;color:#fff;font-weight:800;font-size:%(bs)dpx;font-family:Inter,NB,sans-serif}
.brand img{width:%(bl)dpx;height:%(bl)dpx}
.url{position:absolute;top:%(pad)dpx;right:%(pad)dpx;color:#ccfbf1;font-size:%(us)dpx;font-weight:600;font-family:Inter,NB,sans-serif}
.card{background:#fff;border-radius:40px;box-shadow:0 30px 80px rgba(0,0,0,.25)}
.badge{display:inline-block;background:#f59e0b;color:#3b2300;font-weight:800;border-radius:999px;padding:8px 26px;font-size:%(bd)dpx}
.cap{font-weight:600;line-height:1.55;color:#0f172a}
.phone{background:#0f172a;border-radius:56px;padding:18px;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.phone img{display:block;border-radius:40px;background:#fff;width:auto;height:auto}
.bar{position:absolute;left:0;bottom:0;height:12px;background:#f59e0b}
"""


def slide_html(kind, d, size, lang, logo):
    W, H = SIZES[size]
    tall = size == "tall"
    css = CSS % dict(W=W, H=H, pad=70 if not tall else 60, bs=46, bl=64, us=30, bd=36 if not tall else 40)
    head = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{font_css()}{css}</style></head><body><div class="pat"></div>
<div class="brand"><img src="file://{logo}">Iqamly</div><div class="url">iqamly.com</div>"""
    t = TXT[lang]
    if kind == "intro":
        box = (f'<div style="position:absolute;left:{120 if not tall else 70}px;right:{120 if not tall else 70}px;top:{300 if not tall else 520}px">'
               f'<div style="font-size:{130 if not tall else 150}px">{d["icon"]}</div>'
               f'<p class="badge" style="margin:26px 0">{html.escape(t["guide"])}</p>'
               f'<h1 style="color:#fff;font-size:{78 if not tall else 76}px;line-height:1.3;font-weight:800">{html.escape(d["title"])}</h1>'
               f'<p style="color:#ccfbf1;font-size:{38 if not tall else 40}px;margin-top:30px;font-weight:600">{html.escape(t["free"])}</p></div>')
        return head + box + "</body></html>"
    if kind == "outro":
        box = (f'<div class="card" style="position:absolute;left:{220 if not tall else 70}px;right:{220 if not tall else 70}px;top:{220 if not tall else 520}px;padding:70px">'
               f'<div style="font-size:90px">✅</div>'
               f'<p style="font-size:44px;font-weight:800;margin:18px 0">{html.escape(t["full"])}</p>'
               f'<p style="font-size:{40 if not tall else 34}px;color:#0f766e;font-weight:800;font-family:Inter,NB,sans-serif;word-break:break-all">{html.escape(d["url"])}</p>'
               f'<p style="font-size:36px;margin-top:40px;color:#9a3412;font-weight:600">{html.escape(t["safe"])}</p>'
               f'<p style="font-size:34px;margin-top:26px;color:#475569;font-weight:600">🔔 {html.escape(t["sub"])}</p></div>')
        return head + box + "</body></html>"
    # step slide
    n, total, text, img = d["n"], d["total"], d["text"], d["img"]
    stepbadge = f'<p class="badge">{t["step"]} {n} / {total}</p>' if lang == "en" else f'<p class="badge">{t["step"]} {n} / {total}</p>'
    fs = 50 if len(text) < 140 else 44 if len(text) < 220 else 38
    prog = f'<div class="bar" style="width:{W * n / total:.0f}px"></div>'
    if img:
        if not tall:
            pic = f'<div style="position:absolute;left:110px;width:560px;top:140px;bottom:110px;display:flex;align-items:center;justify-content:center"><div class="phone"><img src="file://{img}" style="max-width:520px;max-height:{H-290}px"></div></div>'
            cap = (f'<div class="card" style="position:absolute;left:730px;right:100px;top:50%;transform:translateY(-50%);padding:60px">{stepbadge}'
                   f'<p class="cap" style="font-size:{fs}px;margin-top:30px">{html.escape(text)}</p></div>')
        else:
            pic = f'<div style="position:absolute;left:60px;right:60px;top:150px;height:1180px;display:flex;align-items:center;justify-content:center"><div class="phone"><img src="file://{img}" style="max-width:900px;max-height:1140px"></div></div>'
            cap = (f'<div class="card" style="position:absolute;left:50px;right:50px;bottom:90px;padding:44px 48px">{stepbadge}'
                   f'<p class="cap" style="font-size:{min(fs,44)}px;margin-top:22px">{html.escape(text)}</p></div>')
        return head + pic + cap + prog + "</body></html>"
    cap = (f'<div class="card" style="position:absolute;left:{200 if not tall else 60}px;right:{200 if not tall else 60}px;top:50%;transform:translateY(-50%);padding:70px">'
           f'{stepbadge}<p class="cap" style="font-size:{fs+6}px;margin-top:34px">{html.escape(text)}</p></div>')
    return head + cap + prog + "</body></html>"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])
    return r


def audio_len(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def find_voice(lang, slug, key):
    for ext in ("m4a", "mp3", "wav", "ogg", "aac"):
        p = VOICE / lang / slug / f"{key}.{ext}"
        if p.exists():
            return p
    return None


def step_image(slug, i, s, tmp):
    if isinstance(s, dict) and s.get("img"):
        p = STATIC / "guides" / s["img"]
        if p.exists():
            out = tmp / f"img{i}.png"
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), str(out)])
            return out
    if isinstance(s, dict) and s.get("art"):
        p = STATIC / "guides" / slug / f"{i}.svg"
        if p.exists():
            out = tmp / f"img{i}.png"
            subprocess.run(["rsvg-convert", "-w", "600", str(p), "-o", str(out)], check=True)
            return out
    return None


def make(slug, lang, sizes, music=None):
    gpath = SRC / "guides" / lang / f"{slug}.json"
    if not gpath.exists():
        sys.exit(f"No guide {gpath}")
    g = json.loads(gpath.read_text())
    t = TXT[lang]
    url = f"{DOMAIN}/{lang}/guides/{slug}/"
    out_dir = OUT / lang / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    logo = tmp / "logo.png"
    subprocess.run(["rsvg-convert", "-w", "128", str(STATIC / "assets" / "logo.svg"), "-o", str(logo)], check=True)

    steps = g["steps"]
    slides = [("intro", {"icon": g["icon"], "title": g["title"]}, "0", plain(g["title"]))]
    for i, s in enumerate(steps, 1):
        text = plain(s if isinstance(s, str) else s["text"])
        slides.append(("step", {"n": i, "total": len(steps), "text": text, "img": step_image(slug, i, s, tmp)}, str(i), text))
    slides.append(("outro", {"url": url}, "end", t["full"]))

    from playwright.sync_api import sync_playwright
    durations, voices = [], []
    for kind, d, key, text in slides:
        v = find_voice(lang, slug, key)
        dur = (audio_len(v) or 0) + 0.8 if v else (3.5 if kind == "intro" else 5 if kind == "outro" else min(14, max(5, len(text) / 13)))
        durations.append(round(dur, 2)); voices.append(v)

    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=shutil.which("google-chrome") or None, args=["--no-sandbox", "--allow-file-access-from-files"])
        for size in sizes:
            W, H = SIZES[size]
            pg = b.new_page(viewport={"width": W, "height": H})
            clips = []
            for idx, (kind, d, key, text) in enumerate(slides):
                hp = tmp / f"{size}_{idx}.html"; hp.write_text(slide_html(kind, d, size, lang, logo))
                png = tmp / f"{size}_{idx}.png"
                pg.goto(f"file://{hp}"); pg.wait_for_timeout(150); pg.screenshot(path=str(png))
                if idx == 0 and size == "wide":
                    shutil.copy(png, out_dir / "thumb.png")
                dur, v = durations[idx], voices[idx]
                clip = tmp / f"{size}_{idx}.mp4"
                frames = int(dur * 30)
                # gentle zoom-in + fade in/out
                vf = (f"scale={W*2}:{H*2},zoompan=z='min(zoom+0.0004,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30,"
                      f"fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35:.2f}:d=0.35,format=yuv420p")
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png)]
                if v:
                    cmd += ["-i", str(v), "-filter_complex", f"[0:v]{vf}[v];[1:a]apad,atrim=0:{dur},aformat=sample_rates=44100:channel_layouts=stereo[a]", "-map", "[v]", "-map", "[a]"]
                else:
                    cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-vf", vf, "-map", "0:v", "-map", "1:a"]
                cmd += ["-t", f"{dur}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-c:a", "aac", "-b:a", "128k", str(clip)]
                run(cmd); clips.append(clip)
            lst = tmp / f"{size}.txt"; lst.write_text("".join(f"file '{c}'\n" for c in clips))
            final = out_dir / f"{size}.mp4"
            if music:
                joined = tmp / f"{size}_joined.mp4"
                run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)])
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(music),
                     "-filter_complex", "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first[a]",
                     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(final)])
            else:
                run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(final)])
            results[size] = final
            pg.close()
        b.close()

    # YouTube text: title, description with chapters, tags
    chap, at = [], 0.0
    names = [t["intro"]] + [f"{t['step']} {i}" for i in range(1, len(steps) + 1)] + [t["outro"]]
    for nm, dur in zip(names, durations):
        chap.append(f"{int(at)//60}:{int(at)%60:02d} {nm}"); at += dur
    desc = "\n".join([g["summary"], "", f"👉 {t['full']} {url}", "",
                      f"{t['where']}: {g['where']}", f"{t['fee']}: {g['fee']}", "",
                      f"{t['chapters']}:"] + chap + ["", t["safe"], "", t["note"], "", "#Iqamly #Saudi #Absher #Probashi"])
    tags = "Iqamly, Saudi Arabia, Absher, Qiwa, iqama, expat, প্রবাসী, সৌদি, " + g["title"][:60]
    (out_dir / "youtube.txt").write_text(f"TITLE:\n{g['title']} | Iqamly\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{tags}\n")
    shutil.rmtree(tmp, ignore_errors=True)
    total = sum(durations)
    print(f"✓ {lang}/{slug}: {', '.join(str(p.relative_to(ROOT)) for p in results.values())}  ({total:.0f}s, voice on {sum(1 for v in voices if v)}/{len(voices)} slides)")
    return results


def main():
    ap = argparse.ArgumentParser(description="Make Iqamly guide videos")
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--lang", default="bn", choices=list(TXT))
    ap.add_argument("--size", default="wide,tall")
    ap.add_argument("--music")
    ap.add_argument("--all", action="store_true", help="all guides that have real screenshots")
    a = ap.parse_args()
    sizes = [s for s in a.size.split(",") if s in SIZES]
    if a.all:
        for p in sorted((SRC / "guides" / a.lang).glob("*.json")):
            g = json.loads(p.read_text())
            if g.get("verified"):
                make(g["slug"], a.lang, sizes, a.music)
    elif a.slug:
        make(a.slug, a.lang, sizes, a.music)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
