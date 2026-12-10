#!/usr/bin/env python3
"""Make the same Iqamly videos from step screenshots instead of a screen recording — much faster.

  python3 slides.py FOLDER_WITH_SCREENSHOTS --title "..." [--captions c.txt] [--voice v.mp3] [--script s.json] [--out out]

Screenshots are used in name order (01.jpg, 02.jpg …), one step each. Personal data (RECBOT_SECRETS, phone
numbers, e-mails, QR codes) is found with OCR and covered, then every picture is checked again; a picture that
still shows something is refused. Captions + voice script are written by Gemini (or Claude) from the covered
pictures, and a Bangla voice-over is made with Gemini text-to-speech unless you give your own voice file.
"""
import argparse, glob, json, math, os, shutil, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recbot as R
import director
from layout import Layout, fb, mtext

FPS = R.FPS
EXT = (".jpg", ".jpeg", ".png", ".webp", ".heic")


def load(folder, work):
    paths = sorted(p for p in glob.glob(os.path.join(folder, "*")) if p.lower().endswith(EXT))
    if not paths: raise SystemExit("no screenshots found")
    out = []
    for i, p in enumerate(paths):
        q = os.path.join(work, f"src_{i:02d}.png")
        if p.lower().endswith(".heic"): R.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, q])   # iPhone photos
        else: Image.open(p).convert("RGB").save(q)
        out.append(q)
    return out


def cover(paths, raw, work):
    """Cover personal data on the full-size screenshots. Returns covered PIL images (full size)."""
    R._init(raw)
    ims = [Image.open(p).convert("RGB") for p in paths]
    todo = list(range(len(ims)))
    for rnd in range(3):
        cur = []
        for i in todo:
            q = os.path.join(work, f"chk_{i:02d}.png"); ims[i].save(q); cur.append(q)
        res = R._ocr_many(cur, raw)
        bad = []
        for i, (_, hits, _) in zip(todo, res):
            if not hits: continue
            bad.append(i); d = ImageDraw.Draw(ims[i]); pad = max(6, ims[i].width // 120)
            for x, y, w, h, f in hits:
                if rnd < 2: d.rounded_rectangle((x - pad, y - pad, x + w * f + pad, y + h + pad), pad * 2, fill=R.HIDE)
                else: d.rectangle((0, max(0, y - h), ims[i].width, y + 2 * h), fill=R.HIDE)   # last try: the whole line
        R.log(f"check {rnd + 1}: {len(bad)} pictures had personal data" if bad else f"check {rnd + 1}: clean")
        if not bad: return ims
        todo = bad
    q = [os.path.join(work, f"chk_{i:02d}.png") for i in todo]
    for i, p in zip(todo, q): ims[i].save(p)
    still = [i + 1 for i, (_, h, _) in zip(todo, R._ocr_many(q, raw)) if h]
    if still: raise SystemExit(f"STOPPED: personal data still visible on screenshot {still} — not delivering")
    return ims


def fit(im, fw, fh):
    """Resize a screenshot into the phone screen (fw×fh), keeping its shape."""
    s = min(fw / im.width, fh / im.height)
    r = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new("RGB", (fw, fh), (245, 247, 249)); c.paste(r, ((fw - r.width) // 2, (fh - r.height) // 2)); return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--title", required=True); ap.add_argument("--title-en", default="")
    ap.add_argument("--captions"); ap.add_argument("--voice"); ap.add_argument("--script"); ap.add_argument("--out", default="out")
    ap.add_argument("--seconds", type=float, default=4.0, help="time per step when there is no voice")
    a = ap.parse_args()
    if a.captions and not any(R.read_captions(a.captions, 999)): a.captions = None
    raw = os.environ.get("RECBOT_SECRETS", "")
    os.makedirs(a.out, exist_ok=True); work = os.path.join(a.out, "_work"); os.makedirs(work, exist_ok=True)
    srcs = load(a.folder, work); n = len(srcs); R.log(f"{n} screenshots")
    ims = cover(srcs, raw, work)

    # screenshots for the guide + the AI
    d = os.path.join(a.out, "screenshots"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    shots = []
    for i, im in enumerate(ims):
        t = im.copy(); t.thumbnail((720, 1600)); p = os.path.join(d, f"step-{i+1:02d}.webp"); t.save(p, "WEBP", quality=82); shots.append(p)
    shutil.make_archive(os.path.join(a.out, "screenshots"), "zip", d)

    script = None
    if a.script and os.path.exists(a.script):
        try:
            script = json.load(open(a.script, encoding="utf-8"))
            if len(script.get("steps", [])) != n: script = None
        except Exception: script = None
    if not script and not a.captions:
        script = R.ai_script(a.title, shots)
        if script: R.log("AI wrote captions and voice script")
    caps = R.read_captions(a.captions, n) if a.captions else ([st.get("caption", "") for st in script["steps"]] if script else [""] * n)

    slots = [3.5] + [a.seconds] * n + [4.0]
    voice = None
    if not a.voice and script and os.environ.get("RECBOT_AUTO_VOICE", "1") != "0":
        lines = [script.get("intro", "")] + [st.get("voice", "") for st in script["steps"]] + [script.get("outro", "")]
        if all(l.strip() for l in lines):
            R.log("making the Bangla voice-over…")
            vp = os.path.join(a.out, "ai-voice.wav"); segs = director.tts(lines, vp)
            if segs: a.voice = vp; voice = list(enumerate(segs))
    if a.voice and voice is None:
        voice = list(enumerate(R.split_voice(a.voice, n + 2, work)))
    if voice:
        for k, (s, e) in voice: slots[k] = max(slots[k], e - s + 0.8)

    # render: each screenshot held for its slot, with a slow zoom so it does not look frozen
    fw = R.FW; fh = round(fw * max(im.height / im.width for im in ims)); fh = min(fh, round(fw * 2.3))
    L = Layout(fw, fh, a.title, a.title_en, n)
    R.CROP = ((1080 - int(fw * L.sv)) // 2 - 10, L.vy - 10, int(fw * L.sv) + 20, int(fh * L.sv) + 20)
    pv = R.enc(os.path.join(work, "v.mp4"), 1080, 1920); pw = R.enc(os.path.join(work, "w.mp4"), 1920, 1080)
    starts = [0.0]; t = 0.0
    for im, p in ((L.intro(1080, 1920), pv), (L.intro(1920, 1080), pw)):
        b = im.tobytes(); [p.stdin.write(b) for _ in range(round(slots[0] * FPS))]
    t += round(slots[0] * FPS) / FPS
    total_frames = sum(round(s * FPS) for s in slots[1:-1]); done = 0
    for si, im in enumerate(ims):
        starts.append(t); base = fit(im, fw * 2, fh * 2); nfr = round(slots[si + 1] * FPS)
        for k in range(nfr):
            z = 1.0 + 0.05 * k / max(1, nfr - 1)                       # 1.00 → 1.05
            cw, ch = base.width / z, base.height / z; x0, y0 = (base.width - cw) / 2, (base.height - ch) * 0.3 * (z - 1) / 0.05
            fr = base.resize((fw, fh), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
            done += 1; frac = done / total_frames
            pv.stdin.write(L.vert(fr, "", frac, si).tobytes()); pw.stdin.write(L.wide(fr, caps[si], frac, si).tobytes())
        t += nfr / FPS
    starts.append(t)
    for im, p in ((L.outro(1080, 1920), pv), (L.outro(1920, 1080), pw)):
        b = im.tobytes(); [p.stdin.write(b) for _ in range(round(slots[-1] * FPS))]
    t += round(slots[-1] * FPS) / FPS; starts.append(t)
    for p in (pv, pw): p.stdin.close(); p.wait()

    # final safety check on the finished video: start and end of every step (only the zoom changes in between)
    win = [(starts[k], starts[k] + 0.35) for k in range(1, n + 1)] + [(starts[k + 1] - 0.35, starts[k + 1]) for k in range(1, n + 1)]
    leaks = R.leak_check(os.path.join(work, "v.mp4"), raw, work, only=win)
    if leaks: raise SystemExit(f"STOPPED: personal data visible at {[round(x, 1) for x, _ in leaks]} s — not delivering")

    total = starts[-1]; audio = os.path.join(work, "a.m4a")
    if voice:
        ins, fl = [], []
        for k, (s, e) in voice:
            ins += ["-ss", f"{max(0, s - .05):.3f}", "-to", f"{e + .12:.3f}", "-i", a.voice]
            dl = int((starts[k] + .3) * 1000); fl.append(f"[{k}:a]aresample=48000,adelay={dl}|{dl}[a{k}]")
        fl.append("".join(f"[a{k}]" for k in range(len(voice))) + f"amix=inputs={len(voice)}:normalize=0,apad,atrim=0:{total:.3f},loudnorm=I=-16:TP=-1.5[o]")
        R.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[o]", "-ac", "2", "-b:a", "192k", audio])
    else:
        R.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", "-c:a", "aac", audio])
    for k, name in (("v", "vertical"), ("w", "wide")):
        R.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(work, k + ".mp4"), "-i", audio, "-map", "0:v", "-map", "1:a",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.path.join(a.out, f"iqamly-{name}.mp4")])

    mm = lambda x: f"{int(x)//60}:{int(x)%60:02d}"
    with open(os.path.join(a.out, "captions.txt"), "w", encoding="utf-8") as f:
        f.write("# প্রতিটা ধাপের পাশে বাংলা লেখা দিন\n")
        for si in range(n): f.write(f"{si+1} | {caps[si]}\n")
    with open(os.path.join(a.out, "voice-script.txt"), "w", encoding="utf-8") as f:
        f.write("ভয়েস: সব লাইন এক ফাইলে পড়ুন, প্রতি লাইনের পর ১ সেকেন্ড থামুন।\n\n")
        vo = [st.get("voice", "") for st in script["steps"]] if script else [""] * n
        f.write(f"শুরু [0:00–{mm(starts[1])}]  {(script or {}).get('intro') or a.title}\n")
        for si in range(n): f.write(f"ধাপ {si+1} [{mm(starts[si+1])}–{mm(starts[si+2])}]  {vo[si] or caps[si] or '(এই ধাপে কী করতে হবে লিখুন)'}\n")
        f.write(f"শেষ  {(script or {}).get('outro') or 'ছবিসহ পুরো গাইড পাবেন iqamly.com-এ।'}\n")
    if script: json.dump(script, open(os.path.join(a.out, "script.json"), "w"), ensure_ascii=False, indent=1)
    th = []
    for si, im in enumerate(ims):
        x = im.copy(); x.thumbnail((240, 520)); c = Image.new("RGB", (250, 570), "white"); c.paste(x, (5, 40))
        mtext(ImageDraw.Draw(c), (10, 8), f"ধাপ {si+1}", fb("Bold", 26), (15, 118, 110)); th.append(c)
    cols = min(6, n); rows = math.ceil(n / cols); sheet = Image.new("RGB", (250 * cols, 570 * rows), "white")
    for k, c in enumerate(th): sheet.paste(c, ((k % cols) * 250, (k // cols) * 570))
    sheet.save(os.path.join(a.out, "scenes.jpg"), quality=85)
    R.log(f"done: {total:.0f}s video, {n} steps → {a.out}")


if __name__ == "__main__":
    main()
