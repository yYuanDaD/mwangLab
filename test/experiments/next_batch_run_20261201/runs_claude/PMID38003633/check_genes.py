"""Map GPL1261 probes to symbols (from the SOFT platform table) and look up paper genes + sex markers.

Usage: python -I check_genes.py <family.soft.gz> <run_case_dir>
"""
import gzip
import sys

import pandas as pd

soft, case = sys.argv[1], sys.argv[2]
rows, hdr, inp = [], None, False
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        if line.startswith("!platform_table_begin"):
            inp = True
            continue
        if line.startswith("!platform_table_end"):
            break
        if inp:
            p = line.rstrip("\n").split("\t")
            if hdr is None:
                hdr = p
            else:
                rows.append(p)
ann = pd.DataFrame(rows, columns=hdr).set_index("ID")["Gene Symbol"]
genes = {"male": ["Apoc1", "Apoc2", "Apoc3", "Apoc4", "Lpl", "Acox1", "Cyp11a1", "Cyp24a1", "Apoe", "Hsd3b1"],
         "female": ["Notch1", "Hdac4", "Hdac9", "Bmp4", "Lrp1", "Scd2"]}
for sex in ["male", "female"]:
    r = pd.read_csv(f"{case}/results/{sex}_EX_vs_SED/DEG_results_EX_vs_SED.csv", index_col=0)
    r["sym"] = ann.reindex(r.index).values
    hit = (r.pvalue < 0.05) & (r.log2FoldChange.abs() >= 0.4854268)
    print(f"== {sex}: DEG probes {hit.sum()}, unique symbols {r.loc[hit,'sym'].dropna().nunique()}")
    for g in genes[sex] + genes["female" if sex == "male" else "male"]:
        s = r[r.sym == g]
        for pid, x in s.iterrows():
            print(f"  {g:8s} {pid:14s} lfc={x.log2FoldChange:+.2f} p={x.pvalue:.3g} DEG={bool(hit[pid])}")
m = pd.read_csv(f"{case}/aligned/aligned_matrix.csv", index_col=0)
md = pd.read_csv(f"{case}/aligned/design_metadata.csv", index_col=0)
for g in ["Xist", "Ddx3y", "Kdm5d", "Eif2s3y", "Uty"]:
    ids = ann[ann == g].index.intersection(m.index)
    if len(ids):
        v = m.loc[ids].mean()
        print(g, {s: round(v[s], 1) for s in m.columns}, "| sex:", dict(md["sex"]))
        break
for g in ["Xist", "Ddx3y"]:
    ids = ann[ann == g].index.intersection(m.index)
    print(g, m.loc[ids].mean().round(1).to_dict())
