"""Build a probe x sample matrix for a GEO series from the SOFT sample tables.

The series deposits no matrix file; the _RAW.tar holds GenePix .gpr files. The
SOFT sample tables hold the submitter's quantile-normalized signal (VALUE) per
probe. Probe IDs are mapped to miRNA names (platform SPOT_ID).
Usage: python -I prep_soft_matrix.py <soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd

soft, out = sys.argv[1], sys.argv[2]
lines = gzip.open(soft, "rt", errors="replace").read().splitlines()
samples, plat = {}, None
cur, buf, mode = None, [], None
for line in lines:
    if line.startswith("^SAMPLE"):
        cur = line.split("=", 1)[1].strip()
    elif line.startswith("!sample_table_begin") or line.startswith("!platform_table_begin"):
        mode, buf = ("s" if line.startswith("!sample") else "p"), []
    elif line.startswith("!sample_table_end") or line.startswith("!platform_table_end"):
        rows = [r.split("\t") for r in buf]
        df = pd.DataFrame(rows[1:], columns=rows[0])
        if mode == "s":
            samples[cur] = pd.to_numeric(df.set_index("ID_REF")["VALUE"], errors="coerce")
        else:
            plat = df.set_index("ID")["SPOT_ID"]
        mode = None
    elif mode:
        buf.append(line)

mat = pd.DataFrame(samples)
assert mat.notna().all().all(), "missing values in sample tables"
names = plat.reindex(mat.index)
assert names.notna().all(), "probe without platform name"
assert not names.duplicated().any(), "duplicated miRNA names"
mat.index = names.values
mat.index.name = "miRNA"
mat.sort_index().to_csv(out)
print(mat.shape, float(mat.min().min()), float(mat.max().max()))
