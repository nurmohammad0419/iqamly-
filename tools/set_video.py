#!/usr/bin/env python3
"""Attach a YouTube video to a guide.
   python3 tools/set_video.py check-huroob bn https://youtu.be/XXXXXXXXXXX
   python3 tools/set_video.py check-huroob bn --remove
Then run: python3 build.py && python3 make_preview.py"""
import json, sys
from pathlib import Path
slug, lang, url = sys.argv[1], sys.argv[2], sys.argv[3]
p = Path(__file__).resolve().parent.parent / "src" / "guides" / lang / f"{slug}.json"
g = json.loads(p.read_text())
if url == "--remove": g.pop("video", None)
else: g["video"] = url
p.write_text(json.dumps(g, ensure_ascii=False, indent=2))
print("saved", p.name, lang, g.get("video", "(removed)"))
