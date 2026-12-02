"""Build the GSE110298 expression matrix from the per-sample tables in the family SOFT file.

GEO has no series matrix and the _RAW.tar holds CEL files only. Each sample table's VALUE is
"GC-RMA signal intensity" (GeneSpring 14: quantile normalized, baseline-transformed to the
median of all samples, log2 scale). Usage: python -I prep_soft_matrix.py <soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd

soft, out = sys.argv[1], sys.argv[2]
cols = {}
gsm = None
with gzip.open(soft, "rt", errors="replace") as fh:
    it = iter(fh)
    for line in it:
        if line.startswith("^SAMPLE"):
            gsm = line.split("=", 1)[1].strip()
        elif line.startswith("!sample_table_begin"):
            header = next(it).rstrip("\n").split("\t")
            assert header[:2] == ["ID_REF", "VALUE"], header
            vals = {}
            for row in it:
                if row.startswith("!sample_table_end"):
                    break
                p = row.rstrip("\n").split("\t")
                vals[p[0]] = float(p[1]) if p[1] not in ("", "null") else float("nan")
            cols[gsm] = pd.Series(vals)
df = pd.DataFrame(cols)
df.index.name = "ID_REF"
assert df.shape[1] == 34, df.shape
df.to_csv(out)
print(df.shape, df.isna().sum().sum(), float(df.min().min()), float(df.max().max()))
