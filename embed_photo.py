"""Embed your photo into the SVGs in assets/ (hero.svg, id-card.svg).
Usage: python3 embed_photo.py path/to/photo.jpg
Tip: use a square-ish photo, ~300x300 px, under ~100 KB so the SVGs stay light.
"""
import base64, mimetypes, os, re, sys
photo = sys.argv[1]
mime = mimetypes.guess_type(photo)[0] or "image/jpeg"
data = base64.b64encode(open(photo, "rb").read()).decode()
pat = re.compile(r"<!--PHOTO_START(?: (\d+) (\d+) (\d+))?-->.*?<!--PHOTO_END-->", re.S)
def repl(m):
    x, y, size = (m.group(1) or "140", m.group(2) or "260", m.group(3) or "120")
    marker = f"<!--PHOTO_START {x} {y} {size}-->" if m.group(1) else "<!--PHOTO_START-->"
    img = (f'<image href="data:{mime};base64,{data}" x="{x}" y="{y}" width="{size}" height="{size}" '
           'preserveAspectRatio="xMidYMid slice" clip-path="url(#photoClip)"/>')
    return marker + img + "<!--PHOTO_END-->"
for path in ("assets/hero.svg", "assets/id-card.svg"):
    if not os.path.exists(path):
        print("skipped (not found):", path); continue
    svg = open(path).read()
    open(path, "w").write(pat.sub(repl, svg))
    print("Photo embedded in", path)