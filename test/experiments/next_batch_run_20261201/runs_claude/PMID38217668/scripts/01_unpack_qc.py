"""Unpack GSE234278 per-sample CellRanger MEX archives and summarise per-nucleus QC.

Writes, per sample, a barcode-indexed cell-metadata CSV with QC metrics and a `keep`
flag for the paper's nucleus filter (S2.3.p2): >=200 genes, >=500 UMIs, <=50,000 UMIs,
percent.mt <= 0.1. Doublet removal and cluster 22-24 removal cannot be reproduced.
"""
import sys, pathlib, tarfile, json, os
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from tools.scrna_tools import _read_mtx_dir

DATA = pathlib.Path("E:/agent/mwangLab_pdf/data/GSE234278")
RUN = pathlib.Path(__file__).resolve().parents[1]
UNP = DATA / "_unpacked"
UNP.mkdir(exist_ok=True)
meta = pd.read_csv(DATA / "GSE234278_metadata.csv", index_col=0)

with tarfile.open(DATA / "GSE234278_RAW.tar") as outer:
    for m in outer.getmembers():
        gsm = m.name.split("_")[0]
        dest = UNP / gsm
        if dest.exists():
            continue
        dest.mkdir()
        inner = tarfile.open(fileobj=outer.extractfile(m), mode="r:gz")
        inner.extractall(dest, filter="data")

qc_dir = RUN / "case_01" / "qc"
qc_dir.mkdir(parents=True, exist_ok=True)
summary = {}
for gsm in meta.index:
    mtx_dirs = [p.parent for p in (UNP / gsm).rglob("matrix.mtx*")]
    assert len(mtx_dirs) == 1, (gsm, mtx_dirs)
    X, genes, barcodes = _read_mtx_dir(str(mtx_dirs[0]))
    X = X.tocsr()
    umi = np.asarray(X.sum(axis=1)).ravel()
    ngenes = np.asarray((X > 0).sum(axis=1)).ravel()
    mt_idx = [i for i, g in enumerate(genes) if g.startswith("mt-")]
    mt = np.asarray(X[:, mt_idx].sum(axis=1)).ravel()
    pmt = 100 * mt / np.maximum(umi, 1)
    keep = (ngenes >= 200) & (umi >= 500) & (umi <= 50000) & (pmt <= 0.1)
    is_int = bool(np.all(np.mod(X.data, 1) == 0))
    df = pd.DataFrame({"n_umi": umi, "n_genes": ngenes, "percent_mt": pmt, "keep": keep}, index=barcodes)
    df.index.name = "barcode"
    df.to_csv(qc_dir / f"{gsm}_cell_qc.csv")
    summary[gsm] = {"title": meta.loc[gsm, "title"], "condition": meta.loc[gsm, "characteristics_ch1.2.treatment"],
                    "mtx_dir": str(mtx_dirs[0]), "n_barcodes": len(barcodes), "n_genes_ref": len(genes),
                    "n_dup_gene_symbols": int(pd.Index(genes).duplicated().sum()),
                    "integer_counts": is_int, "max_value": float(X.data.max()),
                    "median_umi": float(np.median(umi)), "median_pct_mt": float(np.median(pmt)),
                    "n_pass_counts_genes": int(((ngenes >= 200) & (umi >= 500) & (umi <= 50000)).sum()),
                    "n_keep_paper_filter": int(keep.sum())}
    print(gsm, summary[gsm])
(qc_dir / "qc_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
tot = sum(v["n_keep_paper_filter"] for v in summary.values())
print("total kept (paper nucleus filter):", tot, "| paper reports 22817 after QC + doublets + cluster removal")
