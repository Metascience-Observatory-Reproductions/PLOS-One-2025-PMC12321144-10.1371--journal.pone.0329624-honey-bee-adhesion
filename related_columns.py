"""Three more columns of PMC12321144's S1 File follow the same seed-0 draws, up to whole numbers.

replay.py reproduces cells F47:F62 exactly as floor(6.4803 + z[k]), with z = the standard-normal
draws of np.random.seed(0), k = 0..15. This script asks whether other cells of the sheet are
related to the same draws. For a cell with published value p in row i and draw z[k] it looks at

    frac(p - z[k])      (the fractional part, 0 <= frac < 1)

If a column were a + z[k] (a constant a), frac(p - z[k]) would be the same for every row of the
block, to within the rounding of the printed value (1e-4 or less).

It prints, for the four blocks it finds, how many cells sit within 1e-4 of the block's usual
fractional part and what whole number separates the published value from `fractional part + z[k]`.
The whole numbers are not constant, so these blocks are NOT claimed as reproduced; see the README
("Not explained"). It writes related_columns.csv, one row per cell of the four blocks.

    python related_columns.py            # the four blocks
    python related_columns.py --search   # also: every column, seeds 0-1999, stream offsets 0-127

Needs only numpy. Reads s1_file.csv.
"""

import csv
import sys
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))
header = list(rows[0])
LETTERS = "CDEFGHIJKLMNOPQR"
col = {c: next(h for h in header if h.endswith(f"[{c}]")) for c in LETTERS}
X = {c: np.array([float(r[col[c]]) for r in rows]) for c in LETTERS}     # index 0 = sheet row 3
ROW = np.arange(3, 63)
z = np.random.RandomState(0).standard_normal(64)       # np.random.seed(0); np.random.standard_normal

# (column, first sheet row, number of rows) = the stretch that follows z[0], z[1], ... in row order
BLOCKS = [("F", 47, 16), ("E", 47, 16), ("G", 19, 14), ("H", 19, 9)]
TOL = 1e-4        # printed values have 4 decimals, so a constant offset would leave a spread of at most 1e-4


def circ(d):
    """Signed circular distance on [0, 1)."""
    return (d + 0.5) % 1.0 - 0.5


out = []
print("block  rows      cells  within 1e-4 of the block's fractional part  fractional part  whole-number offsets (relative to the most common)")
for c, r0, n in BLOCKS:
    idx = np.arange(n)
    p = X[c][r0 - 3: r0 - 3 + n]
    frac = (p - z[idx]) % 1.0
    ref = np.median(frac)
    dev = circ(frac - ref)
    within = np.abs(dev) <= TOL + 1e-12
    whole = np.round(p - z[idx] - ref).astype(int)
    mode = int(np.bincount(whole - whole.min()).argmax() + whole.min())
    rel = (whole - mode).tolist()
    print(f"{c:<6} {r0}-{r0 + n - 1:<6} {n:>5}  {int(within.sum()):>5} of {n:<30}  {ref:.5f}         {rel}")
    for k in range(n):
        out.append({
            "column": c, "sheet_row": r0 + k, "draw_k": k, "published": repr(float(p[k])),
            "z_k": repr(float(z[k])), "published_minus_z": repr(float(p[k] - z[idx][k])),
            "fractional_part": f"{frac[k]:.5f}", "dev_from_block_1e-5": int(round(dev[k] * 1e5)),
            "whole_number_offset": rel[k], "within_1e-4": int(within[k]),
        })
print("""
Reading: in column F the offset is the same whole number for all 16 cells (a = 6.4803, reproduced by
replay.py). In E, G and H the fractional part is constant, but the whole number changes from row to
row (the last column above), so the cells are not of the form a + z[k] for one constant a.""")

with open(HERE / "related_columns.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

if "--search" in sys.argv:
    O, W = 128, 1.3e-4
    best = []
    for seed in range(2000):
        zz = np.random.RandomState(seed).standard_normal(O + 60)
        zp = np.concatenate([np.full(59, np.nan), zz])
        win = sliding_window_view(zp, 60)[: O + 59]          # win[j, i] = draw at stream index i + j - 59
        for c in LETTERS:
            f = (X[c][None, :] - win) % 1.0
            ok = np.abs(circ(f[:, 1:] - f[:, :-1])) <= W        # NaN compares False
            run = np.zeros(len(win), int)
            top = np.zeros(len(win), int)
            for i in range(59):
                run = np.where(ok[:, i], run + 1, 0)
                top = np.maximum(top, run)
            for j in np.where(top >= 5)[0]:                       # 5 equal steps = 6 consecutive cells
                best.append((int(top[j]) + 1, seed, c, int(j) - 59))
    best.sort(reverse=True)
    print("\nSearch over every column, seeds 0-1999 (NumPy legacy standard normal), every alignment of the")
    print("column with stream offsets 0-127: stretches of 6 or more consecutive rows whose fractional parts agree")
    print("within 1.3e-4 (columns, rows listed as: length, seed, column, row-minus-stream offset):")
    for b in best:
        print("  ", b)
    print(f"   {len(best)} found" + ("; all are seed 0, in columns " + ", ".join(sorted({b[2] for b in best})) + "." if {b[1] for b in best} == {0} else "."))
