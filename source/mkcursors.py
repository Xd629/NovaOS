import sys, os, struct, io, re, cairosvg
from PIL import Image
src, out, name = sys.argv[1], sys.argv[2], sys.argv[3]
REPL = {"#333333": "#1d3aa8", "#282A33": "#1d3aa8", "#282a33": "#1d3aa8"}
scale = {"x1": 32, "x1_25": 40, "x1_5": 48, "x2": 64}
cache = {}
def png(stem, px):
    k = (stem, px)
    if k not in cache:
        s = open(f"{src}/svg/{stem}.svg").read()
        for a, b in REPL.items(): s = s.replace(a, b)
        data = cairosvg.svg2png(bytestring=s.encode(), output_width=px, output_height=px)
        cache[k] = Image.open(io.BytesIO(data)).convert("RGBA")
    return cache[k]
def write(path, frames):
    hdr = struct.pack("<4sIII", b"Xcur", 16, 0x10000, len(frames))
    toc = b""; chunks = b""; off = 16 + 12 * len(frames)
    for nom, xh, yh, im, delay in frames:
        w, h = im.size
        px = bytearray()
        for r, g, b, a in im.getdata():
            px += struct.pack("<I", (a << 24) | ((r * a // 255) << 16) | ((g * a // 255) << 8) | (b * a // 255))
        ch = struct.pack("<IIIIIIIII", 36, 0xfffd0002, nom, 1, w, h, xh, yh, delay) + bytes(px)
        toc += struct.pack("<III", 0xfffd0002, nom, off); off += len(ch); chunks += ch
    open(path, "wb").write(hdr + toc + chunks)
cd = f"{out}/cursors"; os.makedirs(cd, exist_ok=True)
for cf in sorted(os.listdir(f"{src}/config")):
    frames = []
    for line in open(f"{src}/config/{cf}"):
        p = line.split()
        if len(p) < 4: continue
        nom, xh, yh = int(p[0]), int(p[1]), int(p[2]); d, f = p[3].split("/")
        px = scale[d]; im = png(f[:-4], px)
        frames.append((nom, xh * px // nom, yh * px // nom, im, int(p[4]) if len(p) > 4 else 0))
    write(f"{cd}/{cf[:-7]}", frames)
for line in open(f"{src}/cursorList"):
    to, fr = line.split()[0], line.split()[1]
    if not os.path.exists(f"{cd}/{to}"): os.symlink(fr, f"{cd}/{to}")
open(f"{out}/index.theme", "w").write(f"[Icon Theme]\nName={name}\nComment=NovaOS cursors\n")
print(len(os.listdir(cd)))
