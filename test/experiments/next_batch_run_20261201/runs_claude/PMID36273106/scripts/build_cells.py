"""Build a combined cell table: QC filter + marker-score lineage annotation (declared deviation: no deposited labels).
Outputs: cells/ (10x-style combined mtx dir), cell_metadata.csv, annotation_summary.csv"""
import sys, pathlib, gzip, json
import numpy as np, pandas as pd, scipy.io as sio, scipy.sparse as sp

RUN = pathlib.Path(__file__).resolve().parents[1]
D = pathlib.Path(r"E:/agent/mwangLab_pdf/data/GSE214544/_unpacked")
# subject mapping from metadata titles; subject 3 first-run libraries (5003/5004) are barcode-subsets of the deep-seq runs -> dropped
SAMPLES = {
    "GSM6611295_P15306_5001": ("S1", "pre"), "GSM6611296_P15306_5002": ("S1", "post"),
    "GSM6611297_P14601_4004": ("S2", "pre"), "GSM6611298_P14601_4005": ("S2", "post"),
    "GSM6611301_10X_20_003": ("S3", "pre"), "GSM6611302_10X_20_004": ("S3", "post"),
}
MARK = {
    "endothelial": ["PECAM1", "VWF", "ESAM", "ACKR1", "CDH5", "EGFL7", "FABP4", "AQP1"],
    "mesenchymal": ["DCN", "CFD", "GSN", "LUM", "COL1A2", "COL6A3", "PDGFRA", "MGP"],
    "myogenic": ["PAX7", "MYF5", "MYOD1", "DES", "ACTA1", "TNNI1", "TNNI2", "MYL2", "MYOG", "NCAM1"],
    "pericyte": ["RGS5", "ACTA2", "TAGLN", "NDUFA4L2", "PDGFRB", "MYH11", "NOTCH3"],
    "lymphoid": ["PTPRC", "CCL5", "CD3E", "CD2", "NKG7", "GZMA", "CD52", "IL7R"],
    "myeloid": ["CD14", "LYZ", "TYROBP", "CD68", "AIF1", "FCER1G", "HLA-DRA", "CXCL8"],
}
mats, obs = [], []
genes = None
for key, (subj, cond) in SAMPLES.items():
    X = sio.mmread(gzip.open(D / f"{key}_matrix.mtx.gz")).tocsc()
    f = pd.read_csv(D / f"{key}_features.tsv.gz", sep="\t", header=None)
    bc = pd.read_csv(D / f"{key}_barcodes.tsv.gz", header=None)[0].astype(str).values
    g = f[1].astype(str).values if f.shape[1] > 1 else f[0].values
    if genes is None:
        genes = g; gid = f[0].values
    assert (g == genes).all()
    ngenes = np.asarray((X > 0).sum(0)).ravel(); tot = np.asarray(X.sum(0)).ravel()
    mt = np.array([s.startswith("MT-") for s in genes])
    pmt = np.asarray(X[mt].sum(0)).ravel() / np.maximum(tot, 1)
    keep = (ngenes >= 200) & (ngenes <= 3000) & (pmt < 0.15)
    print(key, subj, cond, X.shape[1], "->", int(keep.sum()), flush=True)
    mats.append(X[:, keep])
    obs.append(pd.DataFrame({"cell": [f"{subj}_{cond}_{b}" for b in bc[keep]], "subject": subj, "condition": cond, "library": key}))
X = sp.hstack(mats).tocsr()
obs = pd.concat(obs, ignore_index=True)
# genes expressed in >=20 cells (paper rule)
gk = np.asarray((X > 0).sum(1)).ravel() >= 20
X = X[gk]; genes_k = genes[gk]; gid_k = gid[gk]
# log-normalise for annotation only
lib = np.asarray(X.sum(0)).ravel()
Xn = X.multiply(1e4 / lib).tocsr(); Xn.data = np.log1p(Xn.data)
gi = {g: i for i, g in enumerate(genes_k)}
score = {}
for ct, ms in MARK.items():
    idx = [gi[m] for m in ms if m in gi]
    s = np.asarray(Xn[idx].mean(0)).ravel()
    score[ct] = s
S = pd.DataFrame(score)
Z = (S - S.mean()) / S.std()
top = Z.values.argmax(1); srt = np.sort(Z.values, 1)
margin = srt[:, -1] - srt[:, -2]
obs["celltype"] = np.array(list(MARK))[top]
obs.loc[(srt[:, -1] < 0.5) | (margin < 0.25), "celltype"] = "unassigned"
for c in S: obs["score_" + c] = S[c].values
obs["n_counts"] = lib
out = RUN / "cells"; out.mkdir(exist_ok=True)
# matrix.mtx etc. (genes x cells raw counts)
sio.mmwrite(str(out / "matrix.mtx"), X.tocoo())
import subprocess
with gzip.open(out / "matrix.mtx.gz", "wb") as fo, open(out / "matrix.mtx", "rb") as fi: fo.write(fi.read())
(out / "matrix.mtx").unlink()
pd.DataFrame({"id": gid_k, "name": genes_k, "type": "Gene Expression"}).to_csv(out / "features.tsv.gz", sep="\t", header=False, index=False)
pd.Series(obs["cell"]).to_csv(out / "barcodes.tsv.gz", header=False, index=False)
obs.set_index("cell").to_csv(RUN / "cell_metadata.csv")
summ = obs.groupby(["celltype", "condition"]).size().unstack(fill_value=0)
summ.to_csv(RUN / "annotation_summary.csv"); print(summ)
print(obs.groupby(["subject", "condition", "celltype"]).size().unstack(fill_value=0))
