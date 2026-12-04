#!/usr/bin/env python3
"""Make preview/ — a copy of site/ with relative links, for viewing without a server or domain."""
import re, shutil
from pathlib import Path
SITE, OUT = Path("site"), Path("preview")
if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree(SITE, OUT)
for f in OUT.rglob("*.html"):
    depth = len(f.relative_to(OUT).parts) - 1
    pre = "../" * depth or "./"
    def fix(m):
        attr, path = m.group(1), m.group(2)
        if path == "" or path.endswith("/"):
            path += "index.html"
        elif "/#" in path:
            path = path.replace("/#", "/index.html#", 1)
        return f'{attr}="{pre}{path}"'
    s = re.sub(r'(href|src)="/(?!/)([^"]*)"', fix, f.read_text(encoding="utf-8"))
    s = s.replace('content="0; url=en/"', 'content="0; url=en/index.html"').replace("+'/');", "+'/index.html');")
    f.write_text(s, encoding="utf-8")
print("preview ready")
