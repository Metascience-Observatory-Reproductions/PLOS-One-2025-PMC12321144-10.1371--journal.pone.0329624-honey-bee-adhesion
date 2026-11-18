# Reproducing data in "Distinct roles of claws and adhesive pads in honey bees determine their adhesive performance under varying surface roughness conditions through a dual-mode synergistic adhesion mechanism" with a random number generator

**Summary**

- **16 of 16 cells** of the supplementary force table (S1 File, Sheet2, cells F47:F62, the 1.6 μm
  shear column of the "bees with adhesive pads removed" group) are reproduced exactly by
  `np.random.seed(0)`, then `np.random.normal(6.4803, 1, 16)`, printed to 4 decimals by truncation.
- The paper presents the file as "data on the normal and shear adhesive forces measured" with a
  force sensor. It does not mention simulated or generated values.
- The paper's reported 16.6% force reduction and the Table 2 statistic T = 3.308 for that column are
  computed with these 16 cells. Without them they would be 29.3% and T = 4.70.
- Three more columns (E, G, H) follow the same seed-0 draws up to whole-number steps. These are not
  claimed as reproduced and are listed under "Not explained".

**Paper.** Yu Y., Luo H., Gu Y., Zhao J. "Distinct roles of claws and adhesive pads in honey bees
determine their adhesive performance under varying surface roughness conditions through a
dual-mode synergistic adhesion mechanism." *PLOS One* 2025; 20(8): e0329624, published 4 August 2025.
[doi:10.1371/journal.pone.0329624](https://doi.org/10.1371/journal.pone.0329624) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12321144).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

**S1 File** (`pone.0329624.s001.xlsx`) is captioned "Data on the normal and shear adhesive forces
measured for intact bees and bees with adhesive pads removed on surfaces with different roughness
levels." The Data Availability statement says "All relevant data are within the manuscript and its
Supporting Information files."

The Methods say (Experimental animals) "Each group consisted of 10 bees" and (Adhesion force
measurement) "Each bee was subjected to three repeated measurements on each substrate", using
"high-precision biaxial force sensors".

The workbook has one sheet, `Sheet2`: 60 rows (30 for intact bees, 30 for bees with the pads removed:
10 bees x 3 trials) and 16 columns (8 substrates, from smooth glass to 268.6 μm sandpaper, x 2
columns). All 16 columns carry the header "Normal Adhesion Force"; by their means the first column
of each pair is the normal force and the second the shear force (check 7). `s1_file.csv` is the
whole sheet, transcribed, with the header and substrate joined and the sheet column letter appended.

## Finding

```python
import numpy as np
np.random.seed(0)
force = np.floor(np.random.normal(6.4803, 1, 16) * 1e4) / 1e4     # mN -> cells F47:F62
```

- The 16 cells are **column F ("Normal Adhesion Force", 1.6μm, the second column of that pair)**,
  sheet rows 47-62: the last trial of bee n=5 and all three trials of bees n=6 to n=10 of the
  "bees with adhesive pads removed" group.
- The values are a normal distribution with mean 6.4803 and SD 1, drawn in order from the start of
  the stream (draws 0-15), and printed with the 4th decimal truncated: truncation reproduces all 16
  cells, rounding would reproduce 5.
- No derived columns are involved. The 14 cells above the block (rows 33-46) and the other 15
  columns are not reproduced by this recipe or by any generator the screen tests (see "Not explained").
- The paper does not say that any values were simulated or generated.

Run `python replay.py` (NumPy only). It regenerates the 16 cells, writes `compare.csv` and exits
non-zero on any mismatch. Its last line is

    16 of 16 published cells reproduced exactly.

### Published vs generated values

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Bee</th><th colspan="2">Normal Adhesion Force, 1.6μm [F] (mN)</th></tr>
<tr><th>published</th><th>generated (6 decimals)</th></tr>
<tr><td>47</td><td>n=5</td><td>8.2443</td><td>8.244352</td></tr>
<tr><td>48</td><td>n=6</td><td>6.8804</td><td>6.880457</td></tr>
<tr><td>49</td><td>n=6</td><td>7.459</td><td>7.459038</td></tr>
<tr><td>50</td><td>n=6</td><td>8.7211</td><td>8.721193</td></tr>
<tr><td>51</td><td>n=7</td><td>8.3478</td><td>8.347858</td></tr>
<tr><td>52</td><td>n=7</td><td>5.503</td><td>5.503022</td></tr>
<tr><td>53</td><td>n=7</td><td>7.4303</td><td>7.430388</td></tr>
<tr><td>54</td><td>n=8</td><td>6.3289</td><td>6.328943</td></tr>
<tr><td>55</td><td>n=8</td><td>6.377</td><td>6.377081</td></tr>
<tr><td>56</td><td>n=8</td><td>6.8908</td><td>6.890899</td></tr>
<tr><td>57</td><td>n=9</td><td>6.6243</td><td>6.624344</td></tr>
<tr><td>58</td><td>n=9</td><td>7.9345</td><td>7.934574</td></tr>
<tr><td>59</td><td>n=9</td><td>7.2413</td><td>7.241338</td></tr>
<tr><td>60</td><td>n=10</td><td>6.6019</td><td>6.601975</td></tr>
<tr><td>61</td><td>n=10</td><td>6.9241</td><td>6.924163</td></tr>
<tr><td>62</td><td>n=10</td><td>6.8139</td><td>6.813974</td></tr>
</table>

`compare.csv` has the exact output (`F_generated`) and `F_diff` = published - generated, always
between -1e-4 and 0 because of the truncation.

## Supporting observations (`python checks.py`)

1. **The paper's statistics use these cells.** Recomputing Table 2 from the S1 File (independent
   t-test, 30 vs 30 rows) gives all 16 printed T values to 3 decimals. For the 1.6 μm shear column
   the pads-removed mean is 6.302 mN and the reduction 16.6% (the Results text: "decreased by 15.7%,
   16.6%, and 14.9%"), T = 3.308. With only the 14 cells above the block the mean is 5.337, the
   reduction 29.3% and T = 4.697.
2. **The block differs from its neighbours.** The 16 cells have mean 7.145 and SD 0.847; the 14 cells
   above them (rows 33-46) have mean 5.337 and SD 1.315; the intact group's column has mean 7.552.
3. **Table 2, 36 μm normal force.** It prints T = 2.424, P = 0.000. The T value matches the data;
   P for T = 2.424 with 58 degrees of freedom is 0.019.
4. **Results text against the file.** 19 of 24 numbers checked match the S1 File means. The five
   that differ: intact normal force at 3.2 μm (text 5.1 mN, data 4.54) and at 6.4 μm (2.0, data 2.33),
   the 1.6 μm normal reduction (66.4%, data 64.4%), intact shear force at 167 μm (13.7, data 13.19)
   and pads-removed shear force at 268.6 μm (13.5, data 12.26).
5. **Repeated rows.** Five pairs of intact-bee rows are equal in columns C and D (smooth surface,
   normal and shear): rows 18/26, 19/27, 20/29, 21/25 and 22/30. Each pair is two trials of different bees.
6. **A 1/170 mN grid.** Some columns have most values on exact multiples of 1/170 (by chance a
   4-decimal value does so 1.7% of the time): column D 60 of 60, R 59 of 60, N 53 of 60. In column F,
   rows 3-26 are all on the grid (24 of 24) and rows 27-62 only 1 of 36 (the 16 generated cells: 0).
7. **Column labels.** Every column is headed "Normal Adhesion Force", though the means of the second
   column of each pair match the text's shear forces (for example 6.7, 7.6, 9.4 mN for intact bees on
   the first three substrates).

## Other columns that follow the same draws

`python related_columns.py` tests every cell against the seed-0 draws modulo 1: if a column were
`a + draw`, then published minus draw would have the same fractional part in every row.

| block (sheet cells) | rows | cells within 1e-4 of the block's fractional part | whole-number offsets between rows |
|---|---|---|---|
| F47:F62 | 16 | 16 of 16 | all 0 (exact: this is the reproduced block) |
| E47:E62 (1.6μm, first column) | 16 | 15 of 16 | -1, 0, 0, -2, -2, +1, then 0 |
| G19:G32 (3.2μm, first column) | 14 | 14 of 14 | -1, 0, 0, -2, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0 |
| H19:H27 (3.2μm, second column) | 9 | 8 of 9 | +3, 0, 0, -2, +2, 0, +3, 0, -2 |

Draw k of the stream is paired with sheet row 47+k in columns E and F and with row 19+k in columns G
and H, so each normal-force column shares draws with the shear column beside it. Each block's
fractional part is constant to about 1e-4; a random cell falls that close to a given fractional part with
probability about 2e-4, so 14-16 cells in a row is far beyond chance. But the
whole numbers change from row to row, so these cells are not `a + draw` for one `a`, and they are
**not** counted as reproduced. A search over every column, seeds 0-1999 and stream offsets 0-127
finds no other stretch of 6 or more rows (`python related_columns.py --search`).

## Not explained

- **The whole-number steps in E, G and H** (table above), and the two cells that miss by about
  6.5e-4 to 7e-4 (E59 = 2.094 and H23 = 12.9892) and the end of the H block after row 27. The draws appear in these
  columns, but the recipe that adds the whole numbers is unknown.
- **Why the mean is 6.4803**, and why the draws start at row 47 in E and F but at row 19 in G and H.
- **The 14 cells above the F block** (rows 33-46) and the rest of the sheet: the screen tests the
  sheet against its index of 29 stream types and 1,105 seeds and finds only the blocks above
  (`screen/` holds its output).
- **The 1/170 grid** (check 6) and the repeated rows (check 5).
- **How the cells were produced.** The files do not say whether they are placeholders, replaced
  measurements or generated values.

## Open checks

- Whether Fig 3 (box plots of the normal and shear forces) was drawn from these cells.
- The raw sensor recordings were not available to compare with the sheet.
- An earlier version of the work (thesis, conference paper) by the same authors has not been searched for.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values
  entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

## Technical notes

- The stream is NumPy's legacy `RandomState` seeded with 0 (`numpy_legacy:normal:even`): the polar
  Box-Muller method, which makes standard normals in pairs; positions 0-15 are 8 pairs.
  `np.random.normal(6.4803, 1, 16)` is `6.4803 + z` for those 16 draws.
- A free fit `a + b z` gives `a` = 6.48024, `b` = 0.99999; the roundest parameters that reproduce
  every printed value are `a` = 6.4803, `b` = 1, with truncation.
- `replay.py` was run with NumPy 2.1.3.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0329624.s001.xlsx [Sheet2], column 'Normal Adhesion Force' | `np.random.seed(0)`, then `np.random.normal(6.4803, 1, 16)` | — | 0–15 | 16 of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `s1_file.csv` | the S1 File sheet transcribed (60 rows x 16 columns) |
| `replay.py` | regenerates cells F47:F62 with NumPy and compares them; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published - generated) |
| `checks.py` | checks that need no generator: Table 2 recomputed, text against data, repeated rows, grid |
| `related_columns.py` | the E, G, H blocks that follow the same draws up to whole numbers; writes `related_columns.csv` |
| `screen/` | saved `rngdetect screen` output for `s1_file.csv` |
| `sources/` | the S1 workbook and the article XML for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python related_columns.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding Statement). "This work was supported by the National Natural Science Foundation of China (grant 52375282), the National Science and Technology Major Project of China (SKS-2022031), and Beijing Nova Program (20230484377, 20240484712). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
