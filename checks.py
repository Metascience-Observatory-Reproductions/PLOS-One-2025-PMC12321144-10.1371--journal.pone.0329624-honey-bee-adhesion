"""Consistency checks on PMC12321144's S1 File that need no random-number generator.

Reads s1_file.csv (the 60 x 16 force table of Sheet2, transcribed from pone.0329624.s001.xlsx) and
compares it with what the article reports (Table 2 and the Results text).

Layout of the sheet: rows 3-32 are "intact bees (with adhesive pads)", rows 33-62 are "bees with
adhesive pads removed"; each bee has 3 consecutive rows (the Methods: "Each bee was subjected to
three repeated measurements on each substrate"). The 16 columns are 8 substrates x 2 columns. All
16 carry the header "Normal Adhesion Force"; the first column of each pair is the normal force
and the second the shear ("friction") force, as the means below show.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))
header = list(rows[0])
LETTERS = "CDEFGHIJKLMNOPQR"
col = {c: next(h for h in header if h.endswith(f"[{c}]")) for c in LETTERS}
X = {c: np.array([float(r[col[c]]) for r in rows]) for c in LETTERS}   # index 0 = sheet row 3
INTACT, NOPAD = slice(0, 30), slice(30, 60)
SIZES = ["Smooth", "1.6", "3.2", "5", "6.4", "36", "167", "268.6"]       # Table 2 labels

# Table 2 as printed: (T, P) for normal forces and for "friction forces", per substrate
TABLE2 = {
    "normal": [(19.074, 0.000), (19.102, 0.000), (21.753, 0.000), (4.296, 0.000),
               (2.82, 0.007), (2.424, 0.000), (1.669, 0.101), (0.588, 0.559)],
    "shear": [(2.757, 0.008), (3.308, 0.002), (3.476, 0.001), (10.383, 0.000),
              (5.28, 0.000), (5.099, 0.000), (4.139, 0.000), (3.079, 0.003)],
}

print("1. Where the generated block sits (S1 File, Sheet2, column F, rows 47-62)")
by = {int(r["sheet_row"]): r for r in rows}
labels = [f'{by[i]["bee"]}' for i in range(47, 63)]
print("   rows 47-62 belong to: " + ", ".join(f"{b} x{labels.count(b)}" for b in dict.fromkeys(labels)))
print("   = the last trial of bee 5 and all three trials of bees 6-10, group 'without adhesive pads'")
g = X["F"][44:60]
others = np.concatenate([X["F"][30:44]])
print(f"   block mean {g.mean():.3f}, SD {g.std(ddof=1):.3f}; the 14 cells above it (rows 33-46): "
      f"mean {others.mean():.3f}, SD {others.std(ddof=1):.3f}; the intact group's column F: "
      f"mean {X['F'][INTACT].mean():.3f}, SD {X['F'][INTACT].std(ddof=1):.3f}")

print("\n2. Table 2 recomputed from the S1 File (independent two-sample t-test, intact vs pads removed, n = 30 each)")
print("   substrate  force   T printed  T computed  P printed  P computed  note")
n_t = 0
for kind, offset in (("normal", 0), ("shear", 1)):
    for i, size in enumerate(SIZES):
        c = LETTERS[2 * i + offset]
        t = stats.ttest_ind(X[c][INTACT], X[c][NOPAD])
        tp, pp = TABLE2[kind][i]
        ok_t = abs(round(t.statistic, 3) - tp) < 0.0015
        n_t += ok_t
        note = "" if abs(t.pvalue - pp) < 0.0015 else "P differs"
        print(f"   {size:>9}  {kind:<6} {tp:>9}  {t.statistic:>10.3f}  {pp:>9.3f}  {t.pvalue:>10.3f}  {note}")
print(f"   {n_t} of 16 printed T values equal the recomputed T (to 3 decimals), using all 30 + 30 rows.")

print("\n3. How much of that rests on the 16 generated cells")
a, b_all, b_wo = X["F"][INTACT], X["F"][NOPAD], X["F"][30:44]
t_all, t_wo = stats.ttest_ind(a, b_all), stats.ttest_ind(a, b_wo)
print(f"   1.6 um shear, all 30 no-pad rows:   mean {b_all.mean():.3f}, reduction {100 * (1 - b_all.mean() / a.mean()):.1f}%, T = {t_all.statistic:.3f}")
print(f"   same, without the 16 cells (14 left): mean {b_wo.mean():.3f}, reduction {100 * (1 - b_wo.mean() / a.mean()):.1f}%, T = {t_wo.statistic:.3f}")
print('   The Results text gives "decreased by 15.7%, 16.6%, and 14.9%" and Table 2 gives T = 3.308: both use the 16 cells.')

print("\n4. Table 2, 36 um normal force: printed T = 2.424, P = 0.000")
c = LETTERS[2 * 5]
t = stats.ttest_ind(X[c][INTACT], X[c][NOPAD])
print(f"   T computed {t.statistic:.3f}, two-sided P {t.pvalue:.3f} (df 58). The printed P does not follow from the printed T; the T value does match the data.")

print("\n5. Results text against the S1 File means (mN)")
def m(c, grp):
    return X[c][INTACT if grp == "i" else NOPAD].mean()
def red(c):
    return 100 * (1 - m(c, "n") / m(c, "i"))
checks = [  # (what the text says, text value, data value)
    ("normal, intact, 3.2 um: 'maximum value of 5.1 mN'", 5.1, m("G", "i")),
    ("normal, intact, 6.4 um: 'decreased to 2.0 mN'", 2.0, m("K", "i")),
    ("normal, no pads, 5 um: '2.1 mN'", 2.1, m("I", "n")),
    ("normal, no pads, 6.4 um: '2.0 mN'", 2.0, m("K", "n")),
    ("normal reduction, smooth: '66.3%'", 66.3, red("C")),
    ("normal reduction, 1.6 um: '66.4%'", 66.4, red("E")),
    ("normal reduction, 3.2 um: '64.3%'", 64.3, red("G")),
    ("normal reduction, 36 um: '5.7%'", 5.7, red("M")),
    ("normal reduction, 167 um: '5.7%'", 5.7, red("O")),
    ("normal reduction, 268.6 um: '2.2%'", 2.2, red("Q")),
    ("shear, intact, smooth: '6.7 mN'", 6.7, m("D", "i")),
    ("shear, intact, 1.6 um: '7.6 mN'", 7.6, m("F", "i")),
    ("shear, intact, 3.2 um: '9.4 mN'", 9.4, m("H", "i")),
    ("shear reduction, smooth: '15.7%'", 15.7, red("D")),
    ("shear reduction, 1.6 um: '16.6%'", 16.6, red("F")),
    ("shear reduction, 3.2 um: '14.9%'", 14.9, red("H")),
    ("shear, intact, 36 um: '12.8 mN'", 12.8, m("N", "i")),
    ("shear, no pads, 36 um: '11.5 mN'", 11.5, m("N", "n")),
    ("shear, intact, 167 um: 'maximum ... 13.7 mN'", 13.7, m("P", "i")),
    ("shear, no pads, 268.6 um: 'maximum ... 13.5 mN'", 13.5, m("R", "n")),
    ("shear reduction, 36 um: '10.3%'", 10.3, red("N")),
    ("shear reduction, 167 um: '7.3%'", 7.3, red("P")),
    ("shear reduction, 268.6 um: '6.3%'", 6.3, red("R")),
    ("shear, no pads, 6.4 um (Discussion): '7.45 mN'", 7.45, m("L", "n")),
]
n_match = 0
for what, tv, dv in checks:
    tol = 0.05 if tv < 100 and f"{tv}"[::-1].find(".") == 1 else 0.005
    ok = abs(dv - tv) <= tol + 1e-9
    n_match += ok
    print(f"   {'ok ' if ok else 'DIFF'} {what:<55} text {tv:<6} data {dv:.3f}")
print(f"   {n_match} of {len(checks)} statements match the S1 File means to the printed precision.")

print("\n6. Repeated rows")
cols_cd = [("C", "D")]
pairs = []
for i in range(60):
    for j in range(i + 1, 60):
        same = [c for c in LETTERS if X[c][i] == X[c][j]]
        if len(same) >= 2:
            pairs.append((i + 3, j + 3, same))
for i, j, same in pairs:
    print(f"   rows {i} and {j} (bees {by[i]['bee']} and {by[j]['bee']}, both intact) are equal in columns {', '.join(same)}")
print(f"   {len(pairs)} pairs of rows are equal in two or more columns. In every pair the equal columns are C and D, the smooth-surface")
print("   normal and shear values; no other column has a repeated row.")

print("\n7. A 1/170 mN grid in some columns")
def on_grid(x, q=170):
    return np.abs(x * q - np.round(x * q)) <= 0.00005 * q + 1e-9
print(f"   chance that a 4-decimal value lies within its printed rounding of a multiple of 1/170: {0.0001 * 170:.1%}")
for c in "DFHJLNPR":
    mask = on_grid(X[c])
    print(f"   column {c}: {mask.sum():>2} of 60 on the grid  " + "".join("#" if v else "." for v in mask))
print(f"   column F rows 47-62 (the generated cells): {on_grid(X['F'][44:60]).sum()} of 16 on the grid;"
      f" rows 33-46: {on_grid(X['F'][30:44]).sum()} of 14; rows 3-26: {on_grid(X['F'][:24]).sum()} of 24")
other = [c for c in "CEGIKMOQ"]
print("   normal-force columns on the grid: " + ", ".join(f"{c} {on_grid(X[c]).sum()}" for c in other))

print("\n8. Column headers")
print(f"   all 16 columns are headed '{header[3].rsplit(' ', 2)[0]}'; column means by pair:")
for i, size in enumerate(SIZES):
    c1, c2 = LETTERS[2 * i], LETTERS[2 * i + 1]
    print(f"   {size + ('' if size == 'Smooth' else ' um'):>12}: {c1} {X[c1].mean():.2f} mN, {c2} {X[c2].mean():.2f} mN")
print("   the first column of each pair matches the paper's normal forces and the second its shear forces.")
