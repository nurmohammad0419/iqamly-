"""AI 'director': looks at (already redacted) frames of a recording and plans the edit like a human editor.

Uses Google Gemini (GEMINI_API_KEY, free tier) or Claude (ANTHROPIC_API_KEY).
Only frames with personal data hidden are ever sent; each is OCR-checked again before sending.
"""
import base64, io, time, json, os, re, urllib.request, urllib.error

PROMPT = """You are a careful video editor. Turn this phone screen recording into a short, clear tutorial video for Iqamly,
a free site that helps expats in Saudi Arabia do government e-services themselves. Viewers are Bangladeshi workers: use simple Bangla.

Video title: {title}
The images below are frames of the recording; each has its time in seconds. Dark grey boxes already hide personal data.

Plan the edit:
- Keep only what shows the task. Skip home screens, app switching, typing mistakes, waiting/loading, unrelated menus,
  repeated actions, and anything private (photo gallery, chats, browsing history, notifications from people).
- 5 to 12 steps, in time order, one action per step. start/end are seconds in the ORIGINAL recording (end > start, steps must not overlap).
- speed 1.0 to 3.0: faster for typing, scrolling and loading, 1.0 when something important happens.
- hold 0 to 3: seconds to pause on the last frame of the step so viewers can see the result (use 1.5-3 for results/important screens).
- caption: what to do in this step, max 12 Bangla words; keep button/menu names exactly as on screen (English or Arabic).
- voice: 1 or 2 short spoken Bangla sentences for a voice-over, at most about 6 seconds when read aloud.
- hide: personal data still visible that the grey boxes do not cover: names in any language (Arabic too), ID/iqama/passport numbers,
  phone numbers, dates of birth, faces or profile photos, QR codes, addresses. Give the time range and a box in 0-1000 coordinates of the frame.
- The whole result should be about 30 to 90 seconds.

Reply with ONLY this JSON:
{{"intro": "one Bangla sentence introducing the video",
  "steps": [{{"start": 12.0, "end": 18.5, "speed": 1.5, "hold": 1.5, "caption": "...", "voice": "..."}}],
  "outro": "one Bangla sentence: the full picture guide is on iqamly.com",
  "hide": [{{"start": 40.0, "end": 52.0, "box": [600, 300, 950, 340], "what": "name"}}]}}
"""


def log(*a): print("[director]", *a, flush=True)


def _post(url, body, headers, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"content-type": "application/json", **headers})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=timeout).read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read()[:300]!r}")


def _json_from(text):
    text = text.strip()
    m = re.search(r"\{.*\}", text, re.S)
    return json.loads(m.group(0) if m else text)


def _list_models(key):
    try:
        r = json.loads(urllib.request.urlopen(f"https://generativelanguage.googleapis.com/v1beta/models?key={key}&pageSize=200", timeout=30).read())
        return [m["name"].split("/")[-1] for m in r.get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
    except Exception as e:
        log("could not list models:", e); return []


def _ver(n):
    m = re.search(r"gemini-(\d+(?:\.\d+)?)", n); return float(m.group(1)) if m else 0


def _gemini_models(key):
    """Flash models to try, best first. A busy model (503) falls through to the next one."""
    if os.environ.get("RECBOT_GEMINI_MODEL"): return [os.environ["RECBOT_GEMINI_MODEL"]]
    names = _list_models(key)
    flash = sorted([n for n in names if re.fullmatch(r"gemini-\d+(\.\d+)?-flash", n)], key=_ver, reverse=True)
    other = sorted([n for n in names if "flash" in n and n not in flash and not re.search(r"image|tts|live|audio|exp|thinking", n)],
                   key=lambda n: (_ver(n), "lite" not in n), reverse=True)
    return (flash + other) or ["gemini-2.5-flash", "gemini-2.5-flash-lite"]


def _gemini_model(key): return _gemini_models(key)[0]


def _busy(e): return bool(re.search(r"HTTP (429|500|502|503|504)|timed out|Connection|reset", str(e)))


def gemini_any(key, prompt, images, mime="image/jpeg", timeout=900):
    """Like gemini(), but waits and retries when Google is busy, then tries the next model."""
    last = None
    for model in _gemini_models(key)[:4]:
        for wait in (0, 20, 60):
            if wait: log(f"Gemini busy — waiting {wait}s"); time.sleep(wait)
            try:
                log(f"Gemini {model}: {len(images)} images")
                return gemini(key, model, prompt, images, mime, timeout)
            except Exception as e:
                last = e; log(f"Gemini {model} failed: {str(e)[:160]}")
                if not _busy(e): break
    raise RuntimeError(f"Gemini failed: {last}")


def gemini(key, model, prompt, images, mime="image/jpeg", timeout=900):
    """images: list of (label, bytes). Returns the answer text (JSON)."""
    parts = [{"text": prompt}]
    for t, b in images:
        parts += [{"text": t if isinstance(t, str) else f"t={t:.1f}s"},
                  {"inline_data": {"mime_type": mime, "data": base64.b64encode(b).decode()}}]
    r = _post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}",
              {"contents": [{"role": "user", "parts": parts}],
               "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}, {}, timeout=timeout)
    return "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])


def ask(title, images):
    """images: list of (seconds, jpeg_bytes). Returns plan dict or None."""
    prompt = PROMPT.format(title=title)
    gk, ck = os.environ.get("GEMINI_API_KEY"), os.environ.get("ANTHROPIC_API_KEY")
    try:
        if gk:
            for n in (120, 60):
                imgs = images[:: max(1, -(-len(images) // n))]
                try:
                    return _json_from(gemini_any(gk, prompt, imgs))
                except Exception as e:
                    log("Gemini plan failed:", str(e)[:200])
        if ck:
            images = images[:: max(1, -(-len(images) // 95))]  # Claude: at most ~100 images per request
            log(f"asking Claude with {len(images)} frames")
            content = [{"type": "text", "text": prompt}]
            for t, b in images:
                content += [{"type": "text", "text": f"t={t:.1f}s"},
                            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(b).decode()}}]
            r = _post("https://api.anthropic.com/v1/messages",
                      {"model": os.environ.get("RECBOT_MODEL", "claude-sonnet-5-5"), "max_tokens": 6000,
                       "messages": [{"role": "user", "content": content}]},
                      {"x-api-key": ck, "anthropic-version": "2023-06-01"})
            return _json_from(r["content"][0]["text"])
    except Exception as e:
        log("AI plan failed:", e)
    return None


def validate(plan, dur):
    """Clean up the AI answer; returns None if unusable."""
    if not plan or not isinstance(plan.get("steps"), list): return None
    steps, last_end = [], 0.0
    for s in plan["steps"]:
        try:
            a, b = max(float(s["start"]), last_end), min(float(s["end"]), dur - 0.2)
        except (KeyError, TypeError, ValueError):
            continue
        if b - a < 0.4: continue
        steps.append({"start": a, "end": b, "speed": min(3.0, max(1.0, float(s.get("speed", 1.3) or 1.3))),
                      "hold": min(3.0, max(0.0, float(s.get("hold", 1) or 0))),
                      "caption": str(s.get("caption", ""))[:120], "voice": str(s.get("voice", ""))[:240]})
        last_end = b
    if len(steps) < 2: return None
    hide = []
    for h in plan.get("hide", []) or []:
        try:
            x0, y0, x1, y1 = [float(v) for v in h["box"]]
            hide.append({"start": float(h["start"]), "end": float(h["end"]), "box": [x0, y0, x1, y1]})
        except Exception:
            pass
    return {"intro": str(plan.get("intro", ""))[:200], "outro": str(plan.get("outro", ""))[:200], "steps": steps, "hide": hide}


def to_edit(plan, fps, nframes, fw, fh):
    """plan -> (sel, scenes, caps, script, extra_boxes_by_source_frame)"""
    sel, scenes = [], []
    for s in plan["steps"]:
        a0 = len(sel); p = s["start"] * fps
        while p < min(s["end"] * fps, nframes - 1):
            sel.append(int(p)); p += s["speed"]
        if not sel or len(sel) == a0: continue
        sel += [sel[-1]] * int(s["hold"] * fps)
        scenes.append((a0, len(sel)))
    caps = [s["caption"] for s in plan["steps"]][:len(scenes)]
    script = {"intro": plan["intro"], "outro": plan["outro"],
              "steps": [{"caption": s["caption"], "voice": s["voice"]} for s in plan["steps"]][:len(scenes)]}
    hide = {}
    for h in plan["hide"]:
        x0, y0, x1, y1 = h["box"]
        box = [x0 / 1000 * fw - 6, y0 / 1000 * fh - 6, x1 / 1000 * fw + 6, y1 / 1000 * fh + 6]
        for f in range(max(0, int((h["start"] - 0.5) * fps)), min(nframes, int((h["end"] + 0.5) * fps))):
            hide.setdefault(f, []).append(box)
    return sel, scenes, caps, script, hide


def sample(frames, fps, redact_fn, check_fn, max_n=120, width=384, idxs=None):
    """Redacted small JPEGs spread over the video. idxs: frames whose personal data is already known (OCR'd)."""
    n = len(frames)
    if idxs is None: idxs = range(0, n, max(fps // 2, -(-n // max_n)))
    else: idxs = idxs[:: max(1, -(-len(idxs) // max_n))]
    out = []
    from PIL import Image
    for i in idxs:
        im = redact_fn(i)
        if not check_fn(im): continue          # still shows personal data: never send it
        im = im.resize((width, round(im.height * width / im.width)))
        b = io.BytesIO(); im.save(b, "JPEG", quality=70); out.append((i / fps, b.getvalue()))
    return out


# ---------------------------------------------------------------- voice (Gemini text-to-speech, free tier)
def _tts_models(key):
    names = [n for n in _list_models(key) if "tts" in n]
    if not names:   # TTS models may not be listed everywhere; try the known names
        names = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]
    return sorted(names, key=lambda n: (_ver(n), "flash" in n), reverse=True)


def _tts_once(key, model, text, voice):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    r = _post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}", body, {}, timeout=600)
    p = r["candidates"][0]["content"]["parts"][0]
    part = p.get("inline_data") or p.get("inlineData")
    m = re.search(r"rate=(\d+)", part.get("mime_type") or part.get("mimeType") or "")
    return base64.b64decode(part["data"]), int(m.group(1)) if m else 24000


def tts(lines, out_path, voice=None):
    """Speak every line (Bangla) and save one WAV. Returns [(start, end)] seconds of each line, or None."""
    import wave
    key = os.environ.get("GEMINI_API_KEY")
    if not key or not lines: return None
    voice = voice or os.environ.get("RECBOT_TTS_VOICE", "Kore")
    style = ("Read this line for a how-to video, in clear, friendly, natural Bangladeshi Bangla, at a calm speed. "
             "Say English words (app and button names) in English: ")
    gap = 0.6
    for model in _tts_models(key)[:2]:
        try:
            pcm, segs, rate = b"", [], 24000
            for i, line in enumerate(lines):
                audio = None
                for wait in (0, 25, 70):
                    if wait: log(f"voice: Google busy — waiting {wait}s"); time.sleep(wait)
                    try:
                        audio, rate = _tts_once(key, model, style + line, voice); break
                    except Exception as e:
                        if not _busy(e): raise
                if audio is None: raise RuntimeError("Google TTS stayed busy")
                t0 = len(pcm) / (2 * rate)
                pcm += audio; segs.append((round(t0, 3), round(len(pcm) / (2 * rate), 3)))
                pcm += b"\x00\x00" * int(rate * gap)
                log(f"voice line {i+1}/{len(lines)} ({segs[-1][1]-segs[-1][0]:.1f}s)")
            with wave.open(out_path, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
            return segs
        except Exception as e:
            log(f"voice with {model} failed: {str(e)[:200]}")
    return None
