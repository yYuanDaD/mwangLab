"""Build a gene-level log2 MAS5 matrix for GSE68161 from the GEO family SOFT file.

The series deposits only CEL files (no series matrix in the cache); the SOFT per-sample
tables hold the submitter's MAS 5.0 signal (global scaling to 1500), the values the paper used.
Steps: per-sample VALUE -> probe x sample; drop AFFX controls; log2(max(x,1));
annotate with GPL1261 Gene Symbol; drop probes with no symbol; collapse to one row per
symbol by keeping the probe with the highest mean log2 signal.
Usage: python prep_matrix.py <soft.gz> <out_csv>
"""
import gzip
import sys

import numpy as np
import pandas as pd

soft, out = sys.argv[1], sys.argv[2]
samples, cur, rows, in_tab = {}, None, [], False
plat_rows, in_plat, plat_hdr = [], False, None
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("!platform_table_begin"):
            in_plat = True; plat_hdr = None; continue
        if line.startswith("!platform_table_end"):
            in_plat = False; continue
        if in_plat:
            parts = line.split("\t")
            if plat_hdr is None:
                plat_hdr = parts
            else:
                plat_rows.append(parts)
            continue
        if line.startswith("^SAMPLE"):
            cur = line.split("=", 1)[1].strip(); continue
        if line.startswith("!sample_table_begin"):
            in_tab = True; rows = []; continue
        if line.startswith("!sample_table_end"):
            in_tab = False
            df = pd.DataFrame(rows[1:], columns=rows[0])
            samples[cur] = pd.to_numeric(df.set_index("ID_REF")["VALUE"], errors="coerce")
            continue
        if in_tab:
            rows.append(line.split("\t"))

mat = pd.DataFrame(samples)
plat = pd.DataFrame(plat_rows, columns=plat_hdr).set_index("ID")
mat = mat[~mat.index.str.startswith("AFFX")]
assert mat.notna().all().all(), "missing MAS5 values"
logm = np.log2(mat.clip(lower=1))
sym = plat["Gene Symbol"].reindex(logm.index).fillna("").str.strip()
keep = sym != ""
logm = logm[keep]
sym = sym[keep]
logm["_sym"] = sym
logm["_mean"] = logm.drop(columns="_sym").mean(axis=1)
best = logm.sort_values("_mean", ascending=False).drop_duplicates("_sym")
gene = best.set_index("_sym").drop(columns="_mean")
gene.index.name = "gene"
gene = gene.sort_index()
gene.to_csv(out)
print(f"probes={mat.shape[0]} with_symbol={int(keep.sum())} genes={gene.shape[0]} samples={gene.shape[1]}")
