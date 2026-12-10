#!/usr/bin/env python3
"""Iqamly recording bot — turns a raw phone screen recording into a ready guide video.

  python3 recbot.py RECORDING.mp4 --title "Absher থেকে ..." [--captions captions.txt] [--voice voice.mp3] [--out outdir]

Personal data to hide is read from the RECBOT_SECRETS environment variable
(comma separated: iqama number, date of birth, passport number, name ...).
It is never written to any output or log.

What it does
 1. finds personal data on screen (OCR + template tracking), plus e-mails, Saudi phone numbers, QR codes
 2. cuts idle parts and speeds up the rest
 3. splits the video into steps (scenes)
 4. renders vertical 1080x1920 and wide 1920x1080 Iqamly videos
 5. re-checks the finished video for leaks — refuses to deliver if anything is still visible
Pass 1 (no --captions): also writes captions.txt + scenes.jpg so you can write a caption per step.
Pass 2 (--captions, optional --voice): final video with captions and voice.
"""
import argparse, json, os, re, shutil, subprocess, sys, glob, math
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
# Tesseract starts several threads per page; with one process per CPU that makes everything slower
os.environ.setdefault("OMP_THREAD_LIMIT", "1")
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import Layout, HIDE, fb, mtext
import director

FPS = 30
FW = 590  # working width of the phone screen
CROP = (40, 430, 1000, 1440)  # phone area in the vertical video, set in main()


def log(*a): print("[recbot]", *a, flush=True)


def run(cmd, **kw): return subprocess.run(cmd, check=True, **kw)


def probe(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", path],
                       capture_output=True, text=True).stdout
    j = json.loads(o); s = j["streams"][0]
    return s["width"], s["height"], float(j["format"]["duration"])


# ---------------------------------------------------------------- secrets
class Secrets:
    def __init__(self, raw):
        self.digits = []; self.words = []
        # Arabic names (e.g. on Najiz/Absher in Arabic) need Tesseract's Arabic model too
        self.lang = "eng+ara" if re.search(r"[\u0600-\u06FF]", raw or "") else "eng"
        for s in [x.strip() for x in re.split(r"[,،;\n]", raw or "") if x.strip()]:
            d = re.sub(r"\D", "", s)
            if len(d) >= 4 and len(d) >= len(re.sub(r"\s", "", s)) * 0.6:
                self.digits.append(d)
                if re.search(r"(19|20)\d\d$", d) and len(d) == 8: self.digits.append(d[-4:])  # year of a date
            else:
                self.words += [w.lower() for w in re.split(r"\s+", s) if len(w) >= 3]
        self.email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
        self.phone = re.compile(r"(?:\+?966|0)5\d{8}")

    def bad(self, w):
        """True if this OCR word shows (part of) personal data. Returns factor to extend the box to the right."""
        wd = re.sub(r"\D", "", w)
        for D in self.digits:
            if len(wd) >= 3 and wd in D and (len(wd) >= 4 or D.startswith(wd)):
                return max(1.0, min(3.0, len(D) / max(1, len(wd))))
        lw = re.sub(r"[^\w]", "", w.lower())
        if lw and any(lw == x for x in self.words): return 1.0
        if self.email.search(w) or self.phone.search(re.sub(r"[\s-]", "", w)): return 1.0
        return 0


# ---------------------------------------------------------------- stage 1: decode
def decode(src, work, W, H):
    fdir = os.path.join(work, "f"); os.makedirs(fdir, exist_ok=True)
    if not os.listdir(fdir):
        log("decoding frames…")
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-vf", f"fps={FPS},scale={FW}:-2:flags=lanczos",
             "-q:v", "2", os.path.join(fdir, "%05d.jpg")])
    odir = os.path.join(work, "o"); os.makedirs(odir, exist_ok=True)
    if not os.listdir(odir):
        log("decoding OCR frames…")
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-vf", f"fps={FPS},select='not(mod(n\\,10))',format=gray",
             "-fps_mode", "passthrough", "-q:v", "2", os.path.join(odir, "%05d.jpg")])
    return sorted(glob.glob(fdir + "/*.jpg")), sorted(glob.glob(odir + "/*.jpg"))


# ---------------------------------------------------------------- stage 2: find personal data
_SEC = None
def _init(raw):
    global _SEC; _SEC = Secrets(raw)


def _qr_like(g, a, b):
    """A real QR code is about half dark modules; calendars, keyboards and grids that fool the detector are mostly light."""
    x0, y0 = max(0, int(a[0])), max(0, int(a[1])); x1, y1 = int(b[0]), int(b[1])
    r = g[y0:y1, x0:x1]
    if r.size < 400: return False
    _, t = cv2.threshold(r, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    dark = float((t == 0).mean())
    return 0.28 <= dark <= 0.72


def _ocr(p):
    """OCR in overlapping horizontal bands (Tesseract misses small text on tall phone screenshots)."""
    import pytesseract
    g = cv2.imread(p, 0); H, W = g.shape; hits = []
    # second copy with box borders removed — input-field text is often missed next to lines
    b = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 10)
    hl = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (max(20, W // 20), 1)))
    vl = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, max(15, W // 26))))
    c = g.copy(); c[(hl > 0) | (vl > 0)] = 255
    band = int(W * 0.55); step = int(band * 0.82)
    for y0 in range(0, max(1, H - band // 3), step):
        for img in (g, c):
            tile = img[y0:min(H, y0 + band)]
            d = pytesseract.image_to_data(tile, lang=_SEC.lang, config="--psm 11", output_type=pytesseract.Output.DICT)
            for n, w in enumerate(d["text"]):
                w = w.strip()
                if not w: continue
                f = _SEC.bad(w)
                if f: hits.append([d["left"][n], d["top"][n] + y0, d["width"][n], d["height"][n], f])
    ok, pts = cv2.QRCodeDetector().detect(g)          # QR codes count as personal data too
    if ok and pts is not None:
        a, b = pts.reshape(-1, 2).min(0), pts.reshape(-1, 2).max(0)
        w, h = b - a
        if 30 < w and 0.8 < h / max(w, 1) < 1.25 and _qr_like(g, a, b):
            hits.append([int(a[0]) - 8, int(a[1]) - 8, int(w) + 16, int(h) + 16, 1.0])
    return p, hits, W


def _unique(paths):
    """Screen recordings repeat the same picture for many frames. Returns (frames to OCR, index of the OCR'd twin
    for every frame). Two frames are twins only if no pixel changed visibly (a typed digit is a change)."""
    keep, twin, last, li = [], [], None, -1
    for p in paths:
        g = cv2.imread(p, 0)
        t = cv2.resize(g, (240, round(240 * g.shape[0] / g.shape[1])), interpolation=cv2.INTER_AREA)
        if last is not None and last.shape == t.shape and int((cv2.absdiff(t, last) > 22).sum()) <= 2:
            twin.append(li); continue
        keep.append(p); li = len(keep) - 1; twin.append(li); last = t
    return keep, twin


def _ocr_many(paths, raw_secrets):
    """OCR a list of images, skipping repeats. Returns [(path, hits, width)] in the same order."""
    keep, twin = _unique(paths)
    log(f"  {len(keep)} different pictures out of {len(paths)}")
    with ProcessPoolExecutor(initializer=_init, initargs=(raw_secrets,)) as ex:
        res = list(ex.map(_ocr, keep, chunksize=2))
    return [(p, res[t][1], res[t][2]) for p, t in zip(paths, twin)]


def ocr_scan(ocr_frames, frames, raw_secrets, work):
    cache = os.path.join(work, "ocr.json")
    if os.path.exists(cache): return {int(k): v for k, v in json.load(open(cache)).items()}
    log(f"scanning {len(ocr_frames)} frames for personal data…")
    res = _ocr_many(ocr_frames, raw_secrets)
    nF = len(frames); ocr_boxes = {}
    for p, hits, w in res:
        if not hits: continue
        k = int(os.path.basename(p)[:-4]) - 1
        fi = min(nF - 1, k * 10); s = FW / w
        ocr_boxes[fi] = [[x * s, y * s, (x + bw * f) * s, (y + bh) * s, bw * s] for x, y, bw, bh, f in hits]
    json.dump(ocr_boxes, open(cache, "w"))
    return ocr_boxes


def _verify(crop, raw_secrets):
    """Re-read a small crop to make sure it really shows personal data before tracking it."""
    import pytesseract
    if crop.size == 0: return False
    f = max(1.0, 60 / max(1, crop.shape[0]))
    big = cv2.resize(crop, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC)
    sec = Secrets(raw_secrets)
    for psm in (7, 8):
        txt = pytesseract.image_to_string(big, lang=sec.lang, config=f"--psm {psm}")
        if any(sec.bad(w) for w in txt.split()): return True
    return False


_BANK = None
_FACE = None
def _tinit(bank_path):
    global _BANK
    d = np.load(bank_path, allow_pickle=True); _BANK = list(d["bank"])


def _track(args):
    i, p = args
    g = cv2.imread(p, 0); bx = []
    for t, ext in _BANK:
        if t.shape[0] >= g.shape[0] or t.shape[1] >= g.shape[1]: continue
        r = cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED)
        ys, xs = np.where(r > .80)
        for y, x in list(zip(ys, xs))[:20]: bx.append([int(x) - 4, int(y) - 4, int(x + ext) + 6, int(y + t.shape[0]) + 4])
    global _FACE
    if _FACE is None:
        try: _FACE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        except Exception: _FACE = False
        if _FACE is not False and _FACE.empty(): _FACE = False
    for x, y, w, h in (_FACE.detectMultiScale(g, 1.1, 6, minSize=(16, 16)) if _FACE is not False else []):   # faces
        bx.append([int(x) - 6, int(y) - 6, int(x + w) + 6, int(y + h) + 6])
    ok, pts = cv2.QRCodeDetector().detect(cv2.resize(g, None, fx=2, fy=2))
    if ok and pts is not None:
        a, b = pts.reshape(-1, 2).min(0) / 2, pts.reshape(-1, 2).max(0) / 2
        w, h = b - a
        roi = g[max(0, int(a[1])):int(b[1]), max(0, int(a[0])):int(b[0])]
        dark = (roi < roi.mean()).mean() if roi.size else 0
        if 40 < w < 400 and 0.8 < h / max(w, 1) < 1.25 and roi.size and roi.std() > 30 and 0.2 < dark < 0.8: bx.append([int(a[0]) - 10, int(a[1]) - 10, int(b[0]) + 10, int(b[1]) + 10])
    return i, bx


def find_pii(ocr_boxes, frames, needed, work, raw_secrets):
    """Template-track OCR hits (+ QR codes) on the frames that will be shown."""
    cache = os.path.join(work, "pii.json")
    if os.path.exists(cache):
        c = json.load(open(cache))
        if set(c.get("needed", [])) >= set(needed): return c
    bank = []
    for fi, bxs in ocr_boxes.items():
        g = cv2.imread(frames[fi], 0)
        full = cv2.imread(os.path.join(work, "o", f"{fi // 10 + 1:05d}.jpg"), 0)
        sc = full.shape[1] / g.shape[1] if full is not None else 1
        for x0, y0, x1, y1, bw in bxs:
            x0, y0, x1b, y1 = int(x0), int(y0), int(x0 + min(bw, 60)), int(y1)
            if x1b - x0 < 14 or y1 - y0 < 8: continue
            t = g[max(0, y0 - 1):y1 + 1, max(0, x0 - 1):x1b + 1]
            if t.size == 0 or t.std() < 40: continue
            src = full if full is not None else g
            crop = src[max(0, int((y0 - 3) * sc)):int((y1 + 3) * sc), max(0, int((x0 - 3) * sc)):int((x0 + bw + 3) * sc)]
            if not _verify(crop, raw_secrets): continue
            if any(t.shape == b[0].shape and cv2.matchTemplate(t, b[0], cv2.TM_CCOEFF_NORMED).max() > .92 for b in bank): continue
            bank.append((t, min((x1 - x0) * 1.08 + 8, 3.2 * t.shape[1] + 10, 330)))
            if len(bank) >= 40: break
    bp = os.path.join(work, "bank.npz")
    arr = np.empty(len(bank), dtype=object); arr[:] = bank; np.savez(bp, bank=arr)
    log(f"{len(ocr_boxes)} OCR hits, {len(bank)} templates; tracking on {len(needed)} frames…")
    with ProcessPoolExecutor(initializer=_tinit, initargs=(bp,)) as ex:
        tm = {i: bx for i, bx in ex.map(_track, [(i, frames[i]) for i in sorted(needed)], chunksize=16) if bx}
    out = {"ocr": {str(k): [b[:4] for b in v] for k, v in ocr_boxes.items()}, "tm": {str(k): v for k, v in tm.items()},
           "needed": sorted(needed)}
    json.dump(out, open(cache, "w")); return out


def boxes_for(pii, i):
    out = []
    for f in range(i - 2, i + 3): out += pii["tm"].get(str(f), [])
    for f in range(i - 15, i + 16): out += pii["ocr"].get(str(f), [])   # ±0.5 s around OCR samples
    return out


def redact(im, bxs):
    d = ImageDraw.Draw(im)
    for x0, y0, x1, y1 in bxs: d.rounded_rectangle((x0 - 6, y0 - 5, x1 + 6, y1 + 5), 8, fill=HIDE)
    return im


# ---------------------------------------------------------------- stage 3: pacing + scenes
def activity(frames):
    prev = None; act = []
    for p in frames:
        g = cv2.imread(p, cv2.IMREAD_REDUCED_GRAYSCALE_4).astype(np.int16)
        act.append(0.0 if prev is None else float(np.abs(g - prev).mean())); prev = g
    return np.array(act)


def plan(act, max_len=150.0, cuts=()):
    n = len(act)
    sm = np.convolve(act, np.ones(9) / 9, mode="same")
    idle = sm < 0.35
    speed = np.where(idle, 1.0, 1.25)
    # long idle runs: keep 0.4 s, skip the rest; mark scene boundaries there
    bounds = []; i = 0
    while i < n:
        if idle[i]:
            j = i
            while j < n and idle[j]: j += 1
            if j - i > int(0.8 * FPS):
                speed[i + int(1.0 * FPS):j] = 40.0
                bounds.append(i + int(1.0 * FPS))
            i = j
        else: i += 1
    # long busy stretches (typing, scrolling lists): faster after 4 s
    run_len = 0
    for i in range(n):
        if speed[i] < 40: run_len += 1
        else: run_len = 0
        if run_len > 5 * FPS and speed[i] < 40: speed[i] = 2.0
    for c0, c1 in cuts:  # parts the user asked to remove (source seconds)
        a0, a1 = max(0, int(c0 * FPS)), min(n, int(c1 * FPS))
        speed[a0:a1] = -a1  # marker: jump to the end of the cut
        bounds.append(a1)
    bounds.sort()
    trim0, trim1 = int(0.5 * FPS), n - int(1.0 * FPS)
    sel = []; p = float(trim0)
    while p < trim1:
        if speed[int(p)] < 0: p = float(-speed[int(p)]); continue
        sel.append(int(p)); p += speed[int(p)]
    if len(sel) / FPS > max_len:  # still too long: thin out evenly
        step = len(sel) / (max_len * FPS); sel = [sel[int(k * step)] for k in range(int(max_len * FPS))]
    # scenes: boundaries in output index space, min 3 s
    out_b = [0]
    for b in bounds:
        k = next((m for m, s in enumerate(sel) if s >= b), None)
        if k is not None and k - out_b[-1] >= 4 * FPS: out_b.append(k)
    if len(sel) - out_b[-1] < 2 * FPS and len(out_b) > 1: out_b.pop()
    scenes = [(out_b[m], out_b[m + 1] if m + 1 < len(out_b) else len(sel)) for m in range(len(out_b))]
    return sel, scenes


# ---------------------------------------------------------------- captions / voice
def read_captions(path, n):
    caps = [""] * n
    if path and os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            m = re.match(r"\s*(\d+)\s*[|:.)-]\s*(.*)", line)
            if m and 1 <= int(m.group(1)) <= n: caps[int(m.group(1)) - 1] = m.group(2).strip()
    return caps


def split_voice(path, n, work):
    """Split one voice file into n lines at its pauses. Returns list of (start,end) seconds."""
    o = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    S = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)],
                 [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]))
    D = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True).stdout)
    st = S[0][1] if S and S[0][0] < .05 else 0; en = S[-1][0] if S and S[-1][1] > D - .05 else D
    gaps = sorted([g for g in S if st + .3 < g[0] and g[1] < en - .3], key=lambda g: g[0] - g[1])[:n - 1]
    gaps.sort()
    if len(gaps) < n - 1: raise SystemExit(f"voice has only {len(gaps)+1} parts but the script has {n} lines (intro + steps + outro) — leave ~1 second pause between lines")
    segs = []; s = st
    for a, b in gaps: segs.append((s, a)); s = b
    segs.append((s, en)); return segs


# ---------------------------------------------------------------- step screenshots + AI script
def step_shots(frames, pii, sel, scenes, raw, outdir):
    """One clean screenshot per step (end of the step = result of the action), checked again with OCR."""
    d = os.path.join(outdir, "screenshots"); os.makedirs(d, exist_ok=True); paths = []
    _init(raw)
    for si, (s, e) in enumerate(scenes):
        i = sel[max(s, e - 1 - FPS // 2)]
        im = redact(Image.open(frames[i]).convert("RGB"), boxes_for(pii, i))
        p = os.path.join(d, f"step-{si+1:02d}.png"); im.resize((im.width * 2, im.height * 2), Image.LANCZOS).save(p)
        if True:
            _, hits, _ = _ocr(p)
            if hits:
                big = Image.open(p); dr = ImageDraw.Draw(big)
                for x, y, w, h, f in hits: dr.rounded_rectangle((x - 10, y - 8, x + w * f + 10, y + h + 8), 12, fill=HIDE)
                big.save(p)
                if _ocr(p)[1]: os.remove(p); log(f"step {si+1}: screenshot dropped (personal data)"); paths.append(None); continue
        im = Image.open(p); im = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS)
        os.remove(p); p = p[:-4] + ".webp"; im.save(p, "WEBP", quality=82); paths.append(p)
    shutil.make_archive(os.path.join(outdir, "screenshots"), "zip", d)
    return paths


def ai_script(title, shots):
    """Ask Gemini (free) or Claude to write a Bangla caption + voice line for every step."""
    import base64, urllib.request
    key = os.environ.get("ANTHROPIC_API_KEY"); gk = os.environ.get("GEMINI_API_KEY")
    if not key and not gk: return None
    content = [{"type": "text", "text":
        f"These are {len(shots)} screenshots, in order, from a phone screen recording for the Iqamly guide "
        f"\"{title}\" (helping expats in Saudi Arabia do government e-services themselves). "
        "For EACH screenshot write, in simple Bangla for Bangladeshi workers: "
        "caption = what the user does in this step (max 12 words, keep English button/menu names exactly as on screen, e.g. 'Proceed to service চাপুন'); "
        "voice = one or two short spoken sentences for a voice-over (natural Bangla, max ~6 seconds when read). "
        "Never mention or guess personal data (dark boxes hide it). If a step is just loading/scrolling, describe the purpose briefly. "
        "Also write intro (one sentence) and outro (mention the full picture guide on iqamly.com). "
        'Reply ONLY with JSON: {"intro":"…","steps":[{"caption":"…","voice":"…"}],"outro":"…"}'}]
    for k, p in enumerate(shots):
        content.append({"type": "text", "text": f"Step {k+1}:"})
        if p: content.append({"type": "image", "source": {"type": "base64", "media_type": "image/webp",
                                                          "data": base64.b64encode(open(p, "rb").read()).decode()}})
        else: content.append({"type": "text", "text": "(screenshot not available)"})
    if gk:
        try:
            imgs = [(f"Step {k+1}:", open(p, "rb").read()) for k, p in enumerate(shots) if p]
            if len(imgs) != len(shots): raise ValueError("missing screenshot")
            txt = director.gemini_any(gk, content[0]["text"], imgs, mime="image/webp", timeout=600)
            j = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
            if len(j.get("steps", [])) != len(shots): raise ValueError("wrong number of steps")
            return j
        except Exception as e:
            log(f"Gemini script failed: {e}")
            if not key: return None
    body = json.dumps({"model": os.environ.get("RECBOT_MODEL", "claude-sonnet-5-5"), "max_tokens": 4000,
                       "messages": [{"role": "user", "content": content}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=body, headers={
        "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        txt = json.loads(urllib.request.urlopen(req, timeout=180).read())["content"][0]["text"]
        j = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
        if len(j.get("steps", [])) != len(shots): raise ValueError("wrong number of steps")
        return j
    except Exception as e:
        log(f"AI script skipped: {e}"); return None


# ---------------------------------------------------------------- render
def enc(out, W, H):
    return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)


def render(frames, pii, sel, scenes, caps, slots, L, outdir, extra_boxes=None):
    pv = enc(os.path.join(outdir, "v.mp4"), 1080, 1920); pw = enc(os.path.join(outdir, "w.mp4"), 1920, 1080)
    INTRO, OUTRO = slots[0], slots[-1]
    for im, p in ((L.intro(1080, 1920), pv), (L.intro(1920, 1080), pw)):
        b = im.tobytes()
        for _ in range(round(INTRO * FPS)): p.stdin.write(b)
    starts = [0.0]; t = INTRO; N = len(sel)
    tmap = [None] * round(INTRO * FPS)
    for si, (a, b) in enumerate(scenes):
        starts.append(t); n0 = 0
        for n in range(a, b):
            i = sel[n]
            bx = boxes_for(pii, i) + (extra_boxes or {}).get(n, [])
            fr = redact(Image.open(frames[i]).convert("RGB"), bx)
            lv = L.vert(fr, caps[si], (n + 1) / N, si).tobytes(); lw = L.wide(fr, caps[si], (n + 1) / N, si).tobytes()
            pv.stdin.write(lv); pw.stdin.write(lw); n0 += 1; tmap.append(n)
        need = round(slots[si + 1] * FPS) - n0          # hold last frame while the voice finishes
        for _ in range(max(0, need)): pv.stdin.write(lv); pw.stdin.write(lw); tmap.append(b - 1)
        t += max(n0, round(slots[si + 1] * FPS)) / FPS
    starts.append(t)
    for im, p in ((L.outro(1080, 1920), pv), (L.outro(1920, 1080), pw)):
        b = im.tobytes()
        for _ in range(round(OUTRO * FPS)): p.stdin.write(b)
    t += OUTRO; starts.append(t)
    for p in (pv, pw): p.stdin.close(); p.wait()
    return starts, tmap


def leak_check(video, raw_secrets, work, only=None):
    """OCR the phone area of the finished vertical video. Returns list of (time, word).
    only: list of (start, end) seconds — after a re-render only the changed moments need checking again."""
    d = os.path.join(work, "chk"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    run(["ffmpeg", "-loglevel", "error", "-i", video, "-vf", f"fps=6,crop={CROP[2]}:{CROP[3]}:{CROP[0]}:{CROP[1]},format=gray", "-q:v", "2", d + "/%05d.jpg"])
    paths = sorted(glob.glob(d + "/*.jpg"))
    tof = lambda p: (int(os.path.basename(p)[:-4]) - 1) / 6
    if only is not None: paths = [p for p in paths if any(a <= tof(p) <= b for a, b in only)]
    if not paths: return []
    return [(tof(p), h) for p, h, _ in _ocr_many(paths, raw_secrets) if h]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--title", required=True); ap.add_argument("--title-en", default="")
    ap.add_argument("--captions"); ap.add_argument("--voice"); ap.add_argument("--out", default="recbot-out")
    ap.add_argument("--work"); ap.add_argument("--max-len", type=float, default=150)
    ap.add_argument("--script", help="script.json from an earlier run (keeps the same voice lines)")
    ap.add_argument("--plan", help="plan.json from an earlier run (keeps the same AI edit)")
    ap.add_argument("--cut", default="", help="parts to remove, e.g. '1:53-3:05, 0:10-0:15'")
    a = ap.parse_args()
    if a.captions and not any(read_captions(a.captions, 999)): a.captions = None   # empty captions → let the AI write them
    raw = os.environ.get("RECBOT_SECRETS", "")
    if not raw: log("WARNING: RECBOT_SECRETS is empty — only e-mails, phone numbers and QR codes will be hidden")
    os.makedirs(a.out, exist_ok=True)
    work = a.work or os.path.join(a.out, "_work"); os.makedirs(work, exist_ok=True)
    W, H, dur = probe(a.video); log(f"input {W}x{H}, {dur:.0f}s")
    frames, ocrf = decode(a.video, work, W, H)
    fh = Image.open(frames[0]).size[1]
    ocrb = ocr_scan(ocrf, frames, raw, work)
    def sec(x):
        p = [float(v) for v in x.strip().split(":")]
        return p[0] * 60 + p[1] if len(p) == 2 else p[0]
    cuts = [(sec(c.split("-")[0]), sec(c.split("-")[1])) for c in re.split(r"[,\s]+", a.cut) if "-" in c]
    # 1) AI director (Gemini free / Claude) plans the edit like a human editor; 2) fallback: motion-based rules
    ai = None
    if a.plan and os.path.exists(a.plan):
        try: ai = director.validate(json.load(open(a.plan, encoding="utf-8")), dur)
        except Exception: ai = None
    elif os.environ.get("GEMINI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY"):
        tmp = os.path.join(work, "_s.jpg"); _init(raw)
        quick = {"ocr": {str(k): [b[:4] for b in v] for k, v in ocrb.items()}, "tm": {}}
        def red(i): return redact(Image.open(frames[i]).convert("RGB"), boxes_for(quick, i))
        # only frames that were already OCR-scanned at full size, so every name/number on them is known and covered
        ocr_idx = list(range(0, len(frames), 10))
        log("preparing frames for the AI editor…")
        imgs = director.sample(frames, FPS, red, lambda im: True, idxs=ocr_idx)
        t = a.title + (f" (never use these parts of the recording: {a.cut})" if a.cut else "")
        ai = director.validate(director.ask(t, imgs), dur)
    aihide = {}
    if ai:
        sel, scenes, ai_caps, ai_script_, aihide = director.to_edit(ai, FPS, len(frames), FW, fh)
        json.dump(ai, open(os.path.join(a.out, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        log(f"AI edit: {len(scenes)} steps")
    else:
        sel, scenes = plan(activity(frames), a.max_len, cuts)
    needed = set()
    for i in sel: needed.update(range(max(0, i - 2), min(len(frames), i + 3)))
    pii = find_pii(ocrb, frames, needed, work, raw)
    for i, bx in aihide.items(): pii["tm"].setdefault(str(i), []).extend(bx)   # extra things the AI spotted
    log(f"output {len(sel)/FPS:.0f}s in {len(scenes)} steps")
    caps = read_captions(a.captions, len(scenes))
    log("saving step screenshots…")
    shots = step_shots(frames, pii, sel, scenes, raw, a.out)
    script = ai_script_ if ai else None
    if not script and a.script and os.path.exists(a.script):
        try:
            script = json.load(open(a.script, encoding="utf-8"))
            if len(script.get("steps", [])) != len(scenes): script = None
        except Exception: script = None
    if not a.captions and not script:
        script = ai_script(a.title, shots)
        if script: log("AI wrote captions and voice script")
    if script and not a.captions: caps = [st.get("caption", "") for st in script["steps"]]
    slots = [3.5] + [(b - a_) / FPS for a_, b in scenes] + [4.0]
    voice = None
    if not a.voice and script and os.environ.get("GEMINI_API_KEY") and os.environ.get("RECBOT_AUTO_VOICE", "1") != "0":
        # no recorded voice: make one from the voice script (Gemini text-to-speech)
        lines = [script.get("intro", "")] + [st.get("voice", "") for st in script["steps"]] + [script.get("outro", "")]
        if all(l.strip() for l in lines):
            log("making the Bangla voice-over…")
            vp = os.path.join(a.out, "ai-voice.wav")
            segs = director.tts(lines, vp)
            if segs:
                a.voice = vp; voice = list(enumerate(segs))
                for k, (s_, e_) in voice: slots[k] = max(slots[k], e_ - s_ + 0.8)
                log("AI voice-over added")
    if a.voice and voice is None:
        # one voice file = every line of voice-script.txt in order: intro, each step, outro
        segs = split_voice(a.voice, len(scenes) + 2, work)
        voice = list(enumerate(segs))          # slot index 0 = intro … last = outro
        for k, (s, e) in voice: slots[k] = max(slots[k], e - s + 0.8)
    L = Layout(FW, fh, a.title, a.title_en, len(scenes))
    global CROP
    CROP = ((1080 - int(FW * L.sv)) // 2 - 10, L.vy - 10, int(FW * L.sv) + 20, int(fh * L.sv) + 20)
    log("rendering…")
    starts, tmap = render(frames, pii, sel, scenes, caps, slots, L, work)
    log("checking finished video for personal data…")
    leaks = leak_check(os.path.join(work, "v.mp4"), raw, work)
    if leaks:
        # map leak times back to output frame indexes and hide whole lines there, then render again
        extra = {}
        px, py, sv = (1080 - int(FW * L.sv)) // 2, L.vy, L.sv
        for tsec, hits in leaks:
            bx = [[(x + CROP[0] - px) / sv, (y + CROP[1] - py) / sv, (x + CROP[0] + w * f - px) / sv, (y + CROP[1] + h - py) / sv] for x, y, w, h, f in hits]
            for dt in range(-15, 16):
                j = int(round(tsec * FPS)) + dt
                if 0 <= j < len(tmap) and tmap[j] is not None:
                    for m in range(tmap[j] - 3, tmap[j] + 4): extra.setdefault(m, []).extend(bx)
        log(f"{len(leaks)} possible leaks — hiding those moments and rendering again")
        # frames outside the fixed moments did not change, and already passed: check only around the fixes
        win = lambda ls: [(t - 3, t + 3) for t, _ in ls]
        starts, tmap = render(frames, pii, sel, scenes, caps, slots, L, work, extra)
        leaks = leak_check(os.path.join(work, "v.mp4"), raw, work, only=win(leaks))
        if leaks:
            log(f"{len(leaks)} still visible — covering those moments completely")
            for tsec, _ in leaks:
                for dt in range(-20, 21):
                    j = int(round(tsec * FPS)) + dt
                    if 0 <= j < len(tmap) and tmap[j] is not None: extra.setdefault(tmap[j], []).append([0, 0, FW, fh])
            starts, tmap = render(frames, pii, sel, scenes, caps, slots, L, work, extra)
            leaks = leak_check(os.path.join(work, "v.mp4"), raw, work, only=win(leaks))
        if leaks: raise SystemExit(f"STOPPED: personal data still visible at {[round(t,1) for t,_ in leaks]} s — not delivering")
    total = starts[-1]
    # audio
    audio = os.path.join(work, "a.m4a")
    if voice:
        ins, fl = [], []
        for k, (s, e) in voice:
            ins += ["-ss", f"{max(0,s-.05):.3f}", "-to", f"{e+.12:.3f}", "-i", a.voice]
            d = int((starts[k] + .3) * 1000); fl.append(f"[{k}:a]aresample=48000,adelay={d}|{d}[a{k}]")
        fl.append("".join(f"[a{k}]" for k in range(len(voice))) + f"amix=inputs={len(voice)}:normalize=0,apad,atrim=0:{total:.3f},loudnorm=I=-16:TP=-1.5[o]")
        run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[o]", "-ac", "2", "-b:a", "192k", audio])
    else:
        run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", "-c:a", "aac", audio])
    for k, name in (("v", "vertical"), ("w", "wide")):
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(work, k + ".mp4"), "-i", audio, "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.path.join(a.out, f"iqamly-{name}.mp4")])
    # helper files for pass 2
    mm = lambda t: f"{int(t)//60}:{int(t)%60:02d}"
    with open(os.path.join(a.out, "captions.txt"), "w", encoding="utf-8") as f:
        f.write("# প্রতিটা ধাপের পাশে বাংলা লেখা দিন (খালি রাখলে শুধু 'ধাপ N' দেখাবে)\n")
        for si in range(len(scenes)): f.write(f"{si+1} | {caps[si]}\n")
    with open(os.path.join(a.out, "voice-script.txt"), "w", encoding="utf-8") as f:
        f.write("ভয়েস: সব লাইন এক ফাইলে পড়ুন, প্রতি লাইনের পর ১ সেকেন্ড থামুন।\n\n")
        vo = [st.get("voice", "") for st in script["steps"]] if script else [""] * len(scenes)
        f.write(f"শুরু [0:00–{mm(starts[1])}]  {(script or {}).get('intro') or a.title}\n")
        for si in range(len(scenes)):
            f.write(f"ধাপ {si+1} [{mm(starts[si+1])}–{mm(starts[si+2])}, {starts[si+2]-starts[si+1]:.0f}s]  {vo[si] or caps[si] or '(এই ধাপে কী করতে হবে লিখুন)'}\n")
        f.write(f"শেষ  {(script or {}).get('outro') or 'ছবিসহ পুরো গাইড পাবেন iqamly.com-এ।'}\n")
    if script: json.dump(script, open(os.path.join(a.out, "script.json"), "w"), ensure_ascii=False, indent=1)
    # contact sheet: middle frame of every scene (redacted)
    th = []
    for si, (s, e) in enumerate(scenes):
        i = sel[(s + e) // 2]; im = redact(Image.open(frames[i]).convert("RGB"), boxes_for(pii, i)); im.thumbnail((240, 520))
        c = Image.new("RGB", (250, 570), "white"); c.paste(im, (5, 40)); d = ImageDraw.Draw(c)
        mtext(d, (10, 8), f"ধাপ {si+1}", fb("Bold", 26), (15, 118, 110)); th.append(c)
    cols = min(6, len(th)); rows = math.ceil(len(th) / cols)
    sheet = Image.new("RGB", (250 * cols, 570 * rows), "white")
    for k, c in enumerate(th): sheet.paste(c, ((k % cols) * 250, (k // cols) * 570))
    sheet.save(os.path.join(a.out, "scenes.jpg"), quality=85)
    log(f"done: {total:.0f}s video, {len(scenes)} steps → {a.out}")


if __name__ == "__main__":
    main()
