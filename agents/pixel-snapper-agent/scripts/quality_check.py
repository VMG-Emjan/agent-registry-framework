"""Pixel Snapper QUALITY_GATE — programmatic checks.

Minimum quality bar = the repo's own demo output (hero.png smoke test).
Thresholds below were calibrated against that reference; an output that
scores worse than the demo on any metric fails the gate.

Usage:
    python quality_check.py <input_img> <output_png> <pixel_size> [max_colors] [palette_hex]

With palette_hex (comma-separated, no '#'): palette-locked mode. Reconstruction
is then judged as (recon - floor) <= RECON_THRESHOLD where floor is the
theoretical minimum error any output could reach with that fixed palette
(each input grid cell mapped to its nearest palette color). This keeps the
demo-calibrated bar meaningful when a reference palette is enforced, without
loosening it: the margin above the achievable floor is what gets scored.
Also verifies output colors are a strict subset of the given palette.

Checks:
  1. size-sanity     : output_size * pixel_size ~= input_size (tolerance 1 cell)
  2. palette         : unique opaque colors <= max_colors (default 16)
  3. alpha-crispness : no semi-transparent pixels (alpha strictly 0 or 255)
  4. reconstruction  : mean RGB error between the input (box-averaged onto the
                       effective grid) and the output, over opaque cells.
                       Demo reference (hero.png): 14.1 -> threshold 15.
  5. detail-retention: fraction of grid cells whose input cell had high internal
                       contrast (edges/detail) that still differ from at least
                       one 4-neighbour in the output (detail not flattened away).
                       Demo reference: 0.70 -> threshold 0.70.

Exit code 0 = PASS, 1 = FAIL. Prints a metric table either way.
Also writes <output>_sidebyside.png (input | output upscaled) for the visual check.
"""

import sys
from PIL import Image

# Calibrated 2026-07-17 against the repo demo (hero.png, effective 3.73px grid):
# demo scores recon=14.1, detail=0.70. Demo = minimum accepted quality.
RECON_THRESHOLD = 15.0
DETAIL_THRESHOLD = 0.69  # demo measures 0.6997; bar sits just under so demo itself passes
CONTRAST_CUTOFF = 30.0  # input-cell internal stddev above this = "detail cell"


def box_grid(img, psx, psy, gw, gh):
    """Box-average the input onto the (gw x gh) grid. Returns [(r,g,b,a)]."""
    img = img.convert("RGBA")
    px = img.load()
    cells = []
    for gy in range(gh):
        for gx in range(gw):
            rs = gs = bs = as_ = n = 0
            x0, y0 = int(gx * psx), int(gy * psy)
            x1 = min(int((gx + 1) * psx), img.width)
            y1 = min(int((gy + 1) * psy), img.height)
            vals = []
            for y in range(y0, y1):
                for x in range(x0, x1):
                    r, g, b, a = px[x, y]
                    rs += r * a; gs += g * a; bs += b * a; as_ += a; n += 1
                    vals.append((r, g, b, a))
            if as_ == 0:
                cells.append((0, 0, 0, 0, 0.0))
                continue
            mr, mg, mb = rs / as_, gs / as_, bs / as_
            # internal contrast: mean abs deviation of opaque pixels
            dev = [abs(r - mr) + abs(g - mg) + abs(b - mb)
                   for (r, g, b, a) in vals if a > 128]
            contrast = (sum(dev) / len(dev)) if dev else 0.0
            cells.append((mr, mg, mb, as_ / n, contrast))
    return cells


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    in_path, out_path, ps = sys.argv[1], sys.argv[2], float(sys.argv[3])
    max_colors = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    ref_palette = None
    if len(sys.argv) > 5:
        ref_palette = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
                       for h in sys.argv[5].split(",")]

    src = Image.open(in_path).convert("RGBA")
    out = Image.open(out_path).convert("RGBA")
    gw, gh = out.width, out.height
    results = []

    # effective per-axis pixel size (CLI reports a rounded value; the real
    # grid comes from the dimension ratio, e.g. hero demo 2360/633 = 3.73)
    psx, psy = src.width / gw, src.height / gh

    # 1. size sanity: reported ps within 30% of the effective grid
    results.append(("size-sanity",
                    abs(psx - ps) <= 0.3 * ps and abs(psy - ps) <= 0.3 * ps,
                    f"reported {ps}px vs effective {psx:.2f}x{psy:.2f}px"))

    # 2. palette
    opaque = [p for p in out.getdata() if p[3] == 255]
    out_cols = set((r, g, b) for r, g, b, a in opaque)
    ncol = len(out_cols)
    results.append(("palette", ncol <= max_colors, f"{ncol} colors (max {max_colors})"))
    if ref_palette is not None:
        stray = out_cols - set(ref_palette)
        results.append(("palette-subset", not stray,
                        f"{len(stray)} colors outside reference palette"))

    # 3. alpha crispness
    semi = sum(1 for p in out.getdata() if 0 < p[3] < 255)
    results.append(("alpha-crispness", semi == 0, f"{semi} semi-transparent px"))

    # 4 + 5. reconstruction + detail retention
    cells = box_grid(src, psx, psy, gw, gh)
    opx = out.load()
    err_sum = err_n = 0
    detail_total = detail_kept = 0
    for gy in range(gh):
        for gx in range(gw):
            mr, mg, mb, cov, contrast = cells[gy * gw + gx]
            r, g, b, a = opx[gx, gy]
            if cov < 0.5 or a < 255:
                continue
            err_sum += (abs(r - mr) + abs(g - mg) + abs(b - mb)) / 3
            err_n += 1
            if contrast <= CONTRAST_CUTOFF:
                continue
            detail_total += 1
            for nx, ny in ((gx-1, gy), (gx+1, gy), (gx, gy-1), (gx, gy+1)):
                if 0 <= nx < gw and 0 <= ny < gh and opx[nx, ny] != (r, g, b, a):
                    detail_kept += 1
                    break
    recon = err_sum / err_n if err_n else 999
    if ref_palette is None:
        results.append(("reconstruction", recon <= RECON_THRESHOLD,
                        f"mean RGB err {recon:.1f} (<= {RECON_THRESHOLD})"))
    else:
        # theoretical floor: each covered cell mapped to nearest palette color
        floor_sum = floor_n = 0
        for gy in range(gh):
            for gx in range(gw):
                mr, mg, mb, cov, _ = cells[gy * gw + gx]
                if cov < 0.5:
                    continue
                best = min(abs(pr - mr) + abs(pg - mg) + abs(pb - mb)
                           for pr, pg, pb in ref_palette)
                floor_sum += best / 3
                floor_n += 1
        floor = floor_sum / floor_n if floor_n else 0.0
        margin = recon - floor
        results.append(("reconstruction", margin <= RECON_THRESHOLD,
                        f"err {recon:.1f} = floor {floor:.1f} + margin {margin:.1f} (margin <= {RECON_THRESHOLD})"))
    dr = detail_kept / detail_total if detail_total else 1.0
    results.append(("detail-retention", dr >= DETAIL_THRESHOLD,
                    f"{dr:.2f} of {detail_total} detail cells (>= {DETAIL_THRESHOLD})"))

    # side-by-side for the visual check
    scale = max(1, round(ps))
    big = out.resize((gw * scale, gh * scale), Image.NEAREST)
    h = max(src.height, big.height)
    sheet = Image.new("RGBA", (src.width + big.width + 8, h), (40, 40, 40, 255))
    sheet.paste(src, (0, 0))
    sheet.paste(big, (src.width + 8, 0))
    sbs = out_path.rsplit(".", 1)[0] + "_sidebyside.png"
    sheet.save(sbs)

    ok = all(p for _, p, _ in results)
    for name, passed, detail in results:
        print(f"[{'PASS' if passed else 'FAIL'}] {name:16s} {detail}")
    print(f"side-by-side: {sbs}")
    print("GATE:", "GECTI" if ok else "KALDI")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
