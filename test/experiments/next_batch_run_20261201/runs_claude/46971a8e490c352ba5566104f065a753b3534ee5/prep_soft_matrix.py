"""Build GSE68585 matrix from the per-sample VALUE columns in the GEO family SOFT file.

Values are GeneSpring quantile-normalized log2 signal (data_processing). Rows keyed by
GPL6480 probe ID; gene symbol added from the platform table (GENE_SYMBOL) as annotation.
Usage: python prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd

soft, out = sys.argv[1], sys.argv[2]
samples, platform = {}, {}
cur, mode, header, rows = None, None, None, []


def flush():
    global rows, header
    if mode == "sample" and header:
        df = pd.DataFrame(rows, columns=header)
        samples[cur] = pd.to_numeric(df.set_index("ID_REF")["VALUE"], errors="coerce")
    elif mode == "platform" and header:
        platform["table"] = pd.DataFrame(rows, columns=header)
    rows, header = [], None


with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    in_table = False
    for line in fh:
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            mode, cur = "sample", line.split("=", 1)[1].strip()
        elif line.startswith("^PLATFORM"):
            mode, cur = "platform", line.split("=", 1)[1].strip()
        elif line.startswith("^"):
            mode = None
        elif line.endswith("_table_begin"):
            in_table, header = True, None
        elif line.endswith("_table_end"):
            in_table = False
            flush()
        elif in_table and mode:
            parts = line.split("\t")
            if header is None:
                header = parts
            else:
                rows.append(parts + [""] * (len(header) - len(parts)))

mat = pd.DataFrame(samples)
print("matrix", mat.shape, "NaN", int(mat.isna().sum().sum()))
plat = platform["table"].set_index("ID")
sym_col = "GENE_SYMBOL" if "GENE_SYMBOL" in plat.columns else None
mat = mat.dropna(how="all")
if sym_col:
    mat.insert(0, "GENE_SYMBOL", plat.reindex(mat.index)[sym_col].values)
mat.index.name = "ID_REF"
mat.to_csv(out)
print("wrote", out, mat.shape)
print(mat.iloc[:, 1:].describe().T[["min", "50%", "max"]].head())
