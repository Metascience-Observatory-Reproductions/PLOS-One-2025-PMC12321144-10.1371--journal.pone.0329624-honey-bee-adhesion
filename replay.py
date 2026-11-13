"""Regenerate 16 published cells of PMC12321144 from np.random.seed(0).

Paper: "Distinct roles of claws and adhesive pads in honey bees determine their adhesive
performance under varying surface roughness conditions through a dual-mode synergistic adhesion
mechanism", PLOS One 2025, 20(8). https://doi.org/10.1371/journal.pone.0329624

The supplementary file S1 (pone.0329624.s001.xlsx, transcribed in s1_file.csv) has one sheet of
force measurements, 60 rows x 16 columns. This script regenerates cells F47:F62 of that sheet,
the 16 values of the column headed "Normal Adhesion Force" / "1.6μm" (second of its two columns)
for rows 47-62 of the "bees with adhesive pads removed" group:

    np.random.seed(0)
    values = np.random.normal(6.4803, 1, 16)      # printed to 4 decimals, truncated (floor)

It writes compare.csv (published, generated, diff = published - generated) and exits non-zero
unless all 16 cells are reproduced.

Run:  python replay.py      (needs only numpy)
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLUMN = "Normal Adhesion Force 1.6μm [F]"   # sheet column F
FIRST_ROW, LAST_ROW = 47, 62                 # sheet rows
DECIMALS = 4

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(0)
generated = np.random.normal(6.4803, 1, LAST_ROW - FIRST_ROW + 1)   # exact draws, not rounded

# --- compare with the published cells ------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))
by_row = {int(r["sheet_row"]): r for r in rows}
step = 10.0 ** -DECIMALS

out, n_ok, n_round = [], 0, 0
for k, g in enumerate(generated):
    r = by_row[FIRST_ROW + k]
    pub = float(r[COLUMN])
    # the published value is the generated value truncated (floor) to 4 decimals
    ok = math.floor(g * 10 ** DECIMALS + 1e-9) / 10 ** DECIMALS == pub
    n_ok += ok
    n_round += round(g, DECIMALS) == pub          # how many would also match under round()
    d = pub - g
    out.append({
        "sheet_row": r["sheet_row"], "bee": r["bee"], "group": r["group"],
        "F_published": r[COLUMN], "F_generated": repr(float(g)),
        "F_diff": "0" if d == 0 else f"{d:.2e}",
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"cells F{FIRST_ROW}:F{LAST_ROW} of Sheet2, published to {DECIMALS} decimals as floor() of "
      f"np.random.normal(6.4803, 1, 16) after np.random.seed(0)")
print(f"  (round() instead of floor() would match {n_round} of {len(out)})")
print(f"\n{n_ok} of {len(out)} published cells reproduced exactly.")
sys.exit(0 if n_ok == len(out) else 1)
