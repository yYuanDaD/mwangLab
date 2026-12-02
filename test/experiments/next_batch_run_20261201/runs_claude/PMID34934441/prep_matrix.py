import sys, gzip, io
import pandas as pd, numpy as np
d = sys.argv[1]; out = sys.argv[2]
# per-sample normalized signal tables from the series SOFT
cols = {}; cur = None; mode = False; rows = []
with gzip.open(f"{d}/GSE184226_family.soft.gz", "rt", encoding="utf-8", errors="replace") as f:
    for l in f:
        l = l.rstrip("\n")
        if l.startswith("^SAMPLE"): cur = l.split("=")[1].strip()
        elif l == "!sample_table_begin": mode = True; rows = []
        elif l == "!sample_table_end":
            mode = False
            df = pd.DataFrame(rows[1:], columns=rows[0]); cols[cur] = pd.to_numeric(df["VALUE"]).values; ids = df["ID_REF"].values
        elif mode: rows.append(l.split("\t"))
M = pd.DataFrame(cols, index=ids)
# platform annotation (probe NAME -> GENE_SYMBOL)
with gzip.open(f"{d}/_unpacked/GPL22782_074512_D_GEO_20150409.txt.gz", "rt", encoding="utf-8", errors="replace") as f:
    import re
    raw = f.read().replace("\r", "")
    txt = re.split(r"(?i)!platform_table_begin\n", raw)[1]
    txt = re.split(r"(?i)!platform_table_end", txt)[0]
ann = pd.read_csv(io.StringIO(txt), sep="\t", dtype=str, usecols=["NAME", "CONTROL_TYPE", "GENE_SYMBOL"]).drop_duplicates("NAME")
ann = ann.set_index("NAME")
M = M[~M.index.isin(ann.index[ann.CONTROL_TYPE.fillna("") .isin(["pos","neg","ignore"])])]
sym = ann["GENE_SYMBOL"].reindex(M.index)
gid = sym.where(sym.notna() & (sym.str.strip() != ""), pd.Series(M.index, index=M.index))
print("probes", len(M), "with symbol", int(sym.notna().sum()), "unique ids", gid.nunique())
M.index = gid.values
M = M.groupby(level=0).mean()
M.index.name = "gene"
print(M.shape, float(M.values.min()), float(M.values.max()), M.isna().sum().sum())
M.to_csv(out)

