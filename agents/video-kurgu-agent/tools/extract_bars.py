"""Extract clean RGBA versions of decorative stat bars (Bar_2..5).

Method: flood-fill near-black background from image borders -> transparent;
for edge pixels adjacent to background, unmultiply against black to kill fringe.
Crops to content bbox (+8px pad) and measures the inner colored fill region
(high-saturation bbox in the right 60% of the bar) for fill animation.
"""
import json
from collections import deque

from PIL import Image

SRC = r"%USERPROFILE%\Desktop\Veri Analizi\Agent Dosyaları\agents\video-kurgu-agent\materials\Yedek\Stat İcons"
DST = r"%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-pilot\public"
BG_THRESH = 22  # max(r,g,b) below this = background candidate

meta = {}
for n in (2, 3, 4, 5):
    im = Image.open(f"{SRC}\\Bar_{n}.png").convert("RGB")
    w, h = im.size
    px = im.load()

    # flood fill background from borders
    bg = bytearray(w * h)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            dq.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        i = y * w + x
        if bg[i]:
            continue
        r, g, b = px[x, y]
        if max(r, g, b) >= BG_THRESH:
            continue
        bg[i] = 1
        if x > 0:
            dq.append((x - 1, y))
        if x < w - 1:
            dq.append((x + 1, y))
        if y > 0:
            dq.append((x, y - 1))
        if y < h - 1:
            dq.append((x, y + 1))

    out = Image.new("RGBA", (w, h))
    opx = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if bg[y * w + x]:
                opx[x, y] = (0, 0, 0, 0)
                continue
            # edge pixel next to bg? unmultiply against black to remove fringe
            edge = False
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and bg[ny * w + nx]:
                    edge = True
                    break
            if edge:
                a = max(r, g, b)
                if a < 10:
                    opx[x, y] = (0, 0, 0, 0)
                    continue
                opx[x, y] = (
                    min(255, r * 255 // a),
                    min(255, g * 255 // a),
                    min(255, b * 255 // a),
                    a,
                )
            else:
                opx[x, y] = (r, g, b, 255)

    bbox = out.getbbox()
    l, t, rgt, bot = bbox
    pad = 8
    crop = out.crop((max(0, l - pad), max(0, t - pad), min(w, rgt + pad), min(h, bot + pad)))
    cw, ch = crop.size

    # inner fill region: saturated+bright pixels in right 55% of crop
    cpx = crop.load()
    minx = miny = 10**9
    maxx = maxy = -1
    for y in range(ch):
        for x in range(int(cw * 0.45), cw):
            r, g, b, a = cpx[x, y]
            if a < 255:
                continue
            mx, mn = max(r, g, b), min(r, g, b)
            if mx > 90 and (mx - mn) > 60:  # saturated color = fill art
                minx, miny = min(minx, x), min(miny, y)
                maxx, maxy = max(maxx, x), max(maxy, y)
    inner = {"l": minx, "t": miny, "w": maxx - minx + 1, "h": maxy - miny + 1}

    name = f"bar_{n}_rgba.png"
    crop.save(f"{DST}\\{name}")
    meta[name] = {"w": cw, "h": ch, "inner": inner}
    print(name, crop.size, "inner:", inner)

with open(f"{DST}\\bars_meta.json", "w") as f:
    json.dump(meta, f, indent=1)
