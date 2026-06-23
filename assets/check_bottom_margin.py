#!/usr/bin/env python3
"""
Deterministic bottom-margin check for the tailored resume.

WHY THIS EXISTS
A resume whose last line (Certifications) bleeds toward the printable edge still
renders as `Pages: 1` in pdfinfo, so the page-count check does NOT catch it.
Visual inspection is also unreliable (a 0.07in gap can look "fine" in a thumbnail).
This script rasterizes the last page, finds the lowest row of ink (the last line),
and measures the GAP in inches between it and the bottom of the page -- then
classifies it. No guessing.

USAGE
    python3 check_bottom_margin.py <resume.pdf>

CLASSIFICATION (calibrated against real builds on this US-Letter template)
    gap < 0.30in   -> TOO_TIGHT : last line hugs the edge. Trim ONE Summary line, recompile.
    gap > 0.90in   -> LOOSE     : too much empty space. Elaborate a bullet / add a project.
    otherwise      -> OK        : packed but with a clean, visible margin below the last line.

EXIT CODES
    0 = OK
    1 = TOO_TIGHT  (action: trim one Summary line and re-run)
    3 = LOOSE      (action: add content to fill, per the density rule)
    2 = usage/render error
"""
import subprocess
import sys
import tempfile
import os
import glob

DPI = 150
INK_LEVEL = 128            # pixel < this (0=black) counts as ink
ROW_INK_MIN = 5            # dark px in a sampled row to call it a text row
TIGHT_IN = 0.30           # below this gap -> too tight
LOOSE_IN = 0.90           # above this gap -> too loose


def main():
    if len(sys.argv) != 2:
        print("usage: check_bottom_margin.py <resume.pdf>", file=sys.stderr)
        return 2
    pdf = sys.argv[1]
    if not os.path.exists(pdf):
        print(f"not found: {pdf}", file=sys.stderr)
        return 2
    try:
        from PIL import Image
    except ImportError:
        print("PIL not available; run: pip install pillow", file=sys.stderr)
        return 2

    with tempfile.TemporaryDirectory() as td:
        prefix = os.path.join(td, "pg")
        try:
            info = subprocess.check_output(["pdfinfo", pdf], text=True)
            pages = next(int(l.split(":")[1]) for l in info.splitlines()
                         if l.startswith("Pages:"))
        except Exception:
            pages = 1
        subprocess.run(["pdftoppm", "-png", "-r", str(DPI),
                        "-f", str(pages), "-l", str(pages), pdf, prefix],
                       check=True)
        pngs = sorted(glob.glob(prefix + "*"))
        if not pngs:
            print("render failed", file=sys.stderr)
            return 2
        img = Image.open(pngs[-1]).convert("L")
        w, h = img.size
        px = img.load()
        last_ink = 0
        for y in range(h):
            cnt = 0
            for x in range(0, w, 3):
                if px[x, y] < INK_LEVEL:
                    cnt += 1
                    if cnt > ROW_INK_MIN:
                        last_ink = y
                        break

    gap_px = h - last_ink
    gap_in = gap_px / DPI
    if gap_in < TIGHT_IN:
        print(f"TOO_TIGHT: gap below last line = {gap_in:.3f}in ({gap_px}px). "
              f"Trim ONE Summary line and recompile.")
        return 1
    if gap_in > LOOSE_IN:
        print(f"LOOSE: gap below last line = {gap_in:.3f}in ({gap_px}px). "
              f"Page under-filled -- elaborate a bullet or add a project.")
        return 3
    print(f"OK: gap below last line = {gap_in:.3f}in ({gap_px}px). "
          f"Packed with a clean visible margin.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
