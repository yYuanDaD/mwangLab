"""Post-hoc audit (not part of the decision record):
1) the paper's replicate-consistency filter (S5.3.p1) applied on top of the limma
   padj<=0.05 & |log2FC|>=log2(1.5) calls, and also on top of per-pair Welch/Student t + BH;
2) named-gene lookups (Table 1, Table 4) via GPL1261 symbols from the SOFT platform table.
Usage: python audit_consistency_and_genes.py <run_dir> <family.soft.gz>
"""
import gzip
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

run = Path(sys.argv[1])
soft = sys.argv[2]
case = run / "GSE18801"
mat = pd.read_csv(case / "aligned" / "aligned_matrix.csv", index_col=0)
meta = pd.read_csv(case / "aligned" / "design_metadata.csv", index_col=0)
grp = meta["grp"]
LFC = np.log2(1.5)

# platform symbols
sym, rows, inplat, header = {}, [], False, None
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        if line.startswith("!platform_table_begin"):
            inplat = True; continue
        if line.startswith("!platform_table_end"):
            break
        if inplat:
            p = line.rstrip("\n").split("\t")
            if header is None:
                header = p; i_id = header.index("ID"); i_s = header.index("Gene Symbol")
            else:
                sym[p[i_id]] = p[i_s] if len(p) > i_s else ""
sym = pd.Series(sym)


def consistent(ctrl, trt):
    c, t = mat[ctrl].to_numpy(), mat[trt].to_numpy()
    cross = np.stack([t[:, j] - c[:, i] for i in range(c.shape[1]) for j in range(t.shape[1])], 1)
    within = []
    for cols in (c, t):
        for a, b in itertools.combinations(range(cols.shape[1]), 2):
            within.append(np.abs(cols[:, a] - cols[:, b]))
    maxwithin_fc = 2 ** np.max(np.stack(within, 1), 1)
    up = np.all(cross >= LFC, 1)
    dn = np.all(cross <= -LFC, 1)
    mincross_fc = 2 ** np.min(np.abs(cross), 1)
    ok = (up | dn) & (mincross_fc >= 1.5 * maxwithin_fc)
    return pd.Series(ok, index=mat.index), pd.Series(up | dn, index=mat.index)


out = {}
genes = ["Acta2", "Timp4", "Lox", "Loxl1", "Socs3", "Mmp3", "Ppargc1b", "Adrb1", "Adamtsl2",
         "Col3a1", "Cd74", "Sorbs1", "Lmo7", "Itga7", "Nfia", "Ap2s1", "Aplp2", "Timp3", "Dbp"]
lookups = {}
for name, trt_lab in [("grp_SWIM_vs_SED", "SWIM"), ("grp_ISO_vs_SED", "ISO")]:
    res = pd.read_csv(case / "results" / "joint" / f"DEG_results_{name}.csv", index_col=0)
    ctrl = grp.index[grp == "SED"].tolist(); trt = grp.index[grp == trt_lab].tolist()
    call = (res["padj"] <= 0.05) & (res["log2FoldChange"].abs() >= LFC)
    cons, signonly = consistent(ctrl, trt)
    t, p = stats.ttest_ind(mat[trt], mat[ctrl], axis=1)
    padj_t = multipletests(np.nan_to_num(p, nan=1.0), method="fdr_bh")[1]
    lfc = mat[trt].mean(1) - mat[ctrl].mean(1)
    call_t = pd.Series((padj_t <= 0.05) & (lfc.abs().to_numpy() >= LFC), index=mat.index)
    def ud(mask):
        m = mask.reindex(res.index).fillna(False).astype(bool)
        return {"n": int(m.sum()), "up": int((m & (res["log2FoldChange"] > 0)).sum()),
                "down": int((m & (res["log2FoldChange"] < 0)).sum())}
    out[name] = {
        "limma_paper_threshold": ud(call),
        "limma_plus_consistency_filter": ud(call & cons.reindex(res.index)),
        "student_t_BH_paper_threshold": ud(call_t),
        "student_t_BH_plus_consistency_filter": ud(call_t & cons),
        "consistency_filter_alone": ud(cons),
    }
    res["symbol"] = sym.reindex(res.index).values
    lk = {}
    for g in genes:
        sub = res[res["symbol"].fillna("").str.split(" /// ").apply(lambda s: g in s)]
        lk[g] = [{"probe": i, "FC": round(float(np.sign(r.log2FoldChange) * 2 ** abs(r.log2FoldChange)), 2),
                  "padj": float(f"{r.padj:.3g}"),
                  "called": bool(r.padj <= 0.05 and abs(r.log2FoldChange) >= LFC)} for i, r in sub.iterrows()]
    lookups[name] = lk
json.dump({"counts": out, "gene_lookups": lookups}, open(run / "audit_consistency_and_genes.json", "w"), indent=1)
print(json.dumps(out, indent=1))
for name in lookups:
    print("==", name)
    for g, v in lookups[name].items():
        best = sorted(v, key=lambda d: d["padj"])[:2]
        print(g, best)
