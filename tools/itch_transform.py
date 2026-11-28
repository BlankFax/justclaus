#!/usr/bin/env python3
"""Build an itch.io-ready copy of the /play game folder.
Rewrites the deploy build's absolute /play/ paths to relative paths,
drops the site-only PWA/favicon links, and zips the result with
index.html at the archive root (itch requirement)."""
import re, shutil, sys, zipfile
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv) > 1 else "play")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "itch-build")
zip_path = Path(sys.argv[3] if len(sys.argv) > 3 else "just-claus-12-nights-itch.zip")

if out.exists(): shutil.rmtree(out)
shutil.copytree(src, out)
html = (out / "index.html").read_text(encoding="utf-8")
html = html.replace('<base href="/play/" />', '<base href="./" />')
html = html.replace('"/play/', '"').replace("'/play/", "'")
html = re.sub(r'<link[^>]+href="/(?:favicon|icons|manifest)[^>]*>\s*', '', html)
(out / "index.html").write_text(html, encoding="utf-8")

if zip_path.exists(): zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(out.rglob("*")):
        if p.is_file(): z.write(p, p.relative_to(out))
print(f"itch build: {out}  zip: {zip_path} ({zip_path.stat().st_size/1e6:.1f} MB)")
print("remaining /play/ refs:", html.count("/play/"))
