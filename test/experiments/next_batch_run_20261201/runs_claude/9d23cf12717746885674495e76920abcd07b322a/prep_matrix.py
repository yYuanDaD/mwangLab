"""Build probe x GSM matrix and gene-collapsed matrix from GSE126296 family SOFT.
Usage: python -I prep_matrix.py <family.soft.gz> <out_dir>"""
import gzip, sys, re, os
import pandas as pd, numpy as np

soft, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
samples, cur, mode, rows = {}, None, None, []
plat_rows, plat_hdr = [], None
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=")[1].strip(); mode = None
        elif line.startswith("^PLATFORM"):
            mode = "pre_plat"
        elif line.startswith("!sample_table_begin"):
            mode = "s"; rows = []; hdr = None
        elif line.startswith("!sample_table_end"):
            samples[cur] = pd.Series(dict(rows)); mode = None
        elif line.startswith("!platform_table_begin"):
            mode = "p"
        elif line.startswith("!platform_table_end"):
            mode = None
        elif mode == "s":
            if hdr is None: hdr = line; continue
            a = line.split("\t"); rows.append((a[0], float(a[1]) if a[1] not in ("", "null") else np.nan))
        elif mode == "p":
            a = line.split("\t")
            if plat_hdr is None: plat_hdr = a; continue
            plat_rows.append(a)
mat = pd.DataFrame(samples)
mat.index.name = "ID_REF"
plat = pd.DataFrame(plat_rows, columns=plat_hdr)
ga = plat.set_index("ID")["gene_assignment"]
def sym(s):
    if not s or s == "---": return None
    first = s.split(" /// ")[0].split(" // ")
    return first[1].strip() if len(first) > 1 and first[1].strip() != "---" else None
gs = ga.map(sym)
mat.to_csv(os.path.join(out, "GSE126296_probe_values.csv"))
cat = plat.set_index("ID")["category"]
m = mat.copy()
m.index = m.index.astype(str)
m["gene"] = gs.reindex(m.index).values
m["cat"] = cat.reindex(m.index).values
m = m[m["gene"].notna() & (m["cat"] == "main")].drop(columns="cat")
# one probeset per gene: highest mean (non-summing for log-scale data)
m["mean"] = m.drop(columns="gene").mean(axis=1)
m = m.sort_values("mean", ascending=False).drop_duplicates("gene").drop(columns="mean").set_index("gene")
m.index.name = "gene"
m.to_csv(os.path.join(out, "GSE126296_gene_values.csv"))
print(mat.shape, m.shape, float(np.nanmin(mat.values)), float(np.nanmax(mat.values)), float(np.nanmedian(mat.values)))
