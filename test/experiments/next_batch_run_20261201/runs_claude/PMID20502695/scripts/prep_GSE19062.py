"""Prep for GSE19062: drop Illumina Detection Pval columns and the blank column, relabel
sample columns 'S<n> <T>' to '<n>_<title time label>' so they match metadata titles; write probe->symbol map."""
import gzip, io, re, sys
import pandas as pd
src, out, mapout = sys.argv[1:4]
x = pd.read_csv(src, sep=None, engine="python", index_col=0)
lab = {"BL": "baseline", "PS": "post suppliment", "3H": "post exercise_3hours", "48H": "post exercise_48hours"}
keep, names = [], []
for c in x.columns:
    m = re.fullmatch(r"S(\d+) (BL|PS|3H|48H)", c)
    if m:
        keep.append(c); names.append(f"{m[1]}_{lab[m[2]]}")
y = x[keep]; y.columns = names
assert y.columns.is_unique and y.shape[1] == 64, y.shape
y.to_csv(out)
# platform table from the family SOFT
soft = sys.argv[4]
rows, on = [], False
for l in gzip.open(soft, "rt", encoding="utf-8", errors="replace"):
    if l.startswith("!platform_table_begin"): on = True; continue
    if l.startswith("!platform_table_end"): break
    if on: rows.append(l)
p = pd.read_csv(io.StringIO("".join(rows)), sep="\t", low_memory=False)
p.to_csv(mapout, index=False)
print(y.shape, p.shape, list(p.columns)[:12])
