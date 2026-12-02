"""Post-hoc audit (not a model of record): map GPL570 probes to symbols from the family SOFT, look up the paper's
genes in the limma table, and compare with an ordinary paired t-test on the same log2 matrix (paper's likely JMP test)."""
import glob, gzip, os, sys
import numpy as np, pandas as pd
from scipy import stats

soft, rd = sys.argv[1], sys.argv[2]
ann, inside = {}, False
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        if line.startswith("!platform_table_begin"):
            inside = True; hdr = next(f).rstrip("\n").split("\t"); gi = hdr.index("Gene Symbol"); continue
        if line.startswith("!platform_table_end"):
            break
        if inside:
            p = line.rstrip("\n").split("\t"); ann[p[0]] = p[gi] if len(p) > gi else ""
res = pd.read_csv(glob.glob(os.path.join(rd, "GSE12155", "results", "time_post_vs_pre", "*.csv"))[0] if os.path.isdir(os.path.join(rd, "GSE12155", "results", "time_post_vs_pre")) else glob.glob(os.path.join(rd, "GSE12155", "results", "time_post_vs_pre*.csv"))[0], index_col=0)
res["symbol"] = res.index.map(lambda x: ann.get(x, ""))
L = np.log2(0.2630344 * 0 + 1)  # placeholder
thr = lambda d, p: (d[p] < 0.001) & (d["log2FoldChange"].abs() > 0.2630344)
deg = res[thr(res, "pvalue")]
print("limma DEGs", len(deg), "up", int((deg.log2FoldChange > 0).sum()), "down", int((deg.log2FoldChange < 0).sum()), "unique symbols", deg.symbol.replace("", np.nan).nunique())

mat = pd.read_csv(glob.glob(os.path.join(rd, "GSE12155", "transformed", "*.csv"))[0], index_col=0)
meta = pd.read_csv(glob.glob(os.path.join(rd, "GSE12155", "aligned", "design_metadata*.csv"))[0], index_col=0)
pre = meta[meta.time == "pre"].sort_values("subject"); post = meta[meta.time == "post"].sort_values("subject")
assert list(pre.subject) == list(post.subject)
d = mat[post.index].values - mat[pre.index].values
t, p = stats.ttest_1samp(d, 0, axis=1)
pt = pd.DataFrame({"log2FoldChange": d.mean(1), "pvalue": p}, index=mat.index)
pt["symbol"] = pt.index.map(lambda x: ann.get(x, ""))
pdeg = pt[thr(pt, "pvalue")]
print("paired t DEGs", len(pdeg), "up", int((pdeg.log2FoldChange > 0).sum()), "down", int((pdeg.log2FoldChange < 0).sum()), "overlap with limma", len(set(pdeg.index) & set(deg.index)))
paper = ["C14orf100", "CREB1", "GNAI3", "RAP2C", "RIPK3", "TBC1D14", "ADIPOR1", "ADSL", "CRLS1", "NDUFA10", "IGKC", "IGL", "PRELID1", "EIF4E2", "MRPL11", "MRPL42", "E2F6", "PRRX1", "NUP160", "TMEM1"]
rows = []
for g in paper:
    hit = res[res.symbol.str.split(" /// ").apply(lambda s: g in s or any(x.startswith(g) for x in s if g in ("IGKC", "IGL")))]
    if hit.empty:
        rows.append((g, "", "", "", "", "")); continue
    best = hit.sort_values("pvalue").iloc[0]
    rows.append((g, best.name, round(best.log2FoldChange, 3), f"{best.pvalue:.2g}", f"{pt.loc[best.name, 'pvalue']:.2g}", bool(best.name in deg.index)))
out = pd.DataFrame(rows, columns=["paper_gene", "best_probe", "limma_log2FC", "limma_p", "paired_t_p", "limma_DEG"])
print(out.to_string(index=False))
out.to_csv(os.path.join(rd, "paper_gene_check.csv"), index=False)
deg.to_csv(os.path.join(rd, "limma_DEGs_annotated.csv"))
pdeg.to_csv(os.path.join(rd, "paired_t_DEGs_annotated.csv"))
