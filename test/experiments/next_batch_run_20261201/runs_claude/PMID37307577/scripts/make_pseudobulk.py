import sys, pathlib, tarfile, tempfile, gzip, io
repo = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(repo))
import numpy as np, pandas as pd, scipy.sparse as sp
from tools.scrna_tools import _read_mtx_dir
meta = pd.read_csv(repo/"data/GSE208205/GSE208205_metadata.csv", index_col=0)
trt = dict(zip(meta["geo_accession"] if "geo_accession" in meta else meta.index, meta["characteristics_ch1.6.treatment"]))
tar = repo/"data/GSE208205/GSE208205_RAW.tar"
work = pathlib.Path(tempfile.mkdtemp(prefix="gse208205_"))
rows = []; pb = {}; stats = []
with tarfile.open(tar) as t:
    gsms = sorted({m.name.split("_")[0] for m in t})
    for g in gsms:
        d = work/g; d.mkdir()
        for m in t:
            if m.name.startswith(g+"_"):
                suffix = m.name.rsplit("_",1)[1]
                (d/suffix).write_bytes(t.extractfile(m).read())
        X, genes, bcs = _read_mtx_dir(str(d))
        genes = np.array(genes)
        tot = np.asarray(X.sum(1)).ravel(); nf = np.asarray((X>0).sum(1)).ravel()
        mt = np.array([x.startswith("mt-") for x in genes])
        pmt = np.asarray(X[:, mt].sum(1)).ravel()/np.maximum(tot,1)*100
        keep = (tot>200)&(nf>500)&(pmt<10)
        Xk = X[keep]
        gi = {n:i for i,n in enumerate(genes)}
        pt = np.asarray(Xk[:, np.where(genes=="Ptprc")[0]].sum(1)).ravel()
        bm = np.asarray(Xk[:, np.where(genes=="Bmp2")[0]].sum(1)).ravel()
        ct = np.where((pt>0)&(bm==0),"immune",np.where((bm>0)&(pt==0),"tumor","ambiguous"))
        stats.append((g, X.shape[0], int(keep.sum()), {k:int((ct==k).sum()) for k in ("immune","tumor","ambiguous")}))
        for lab in ("all","immune","tumor"):
            sel = np.ones(len(ct),bool) if lab=="all" else (ct==lab)
            v = np.asarray(Xk[sel].sum(0)).ravel()
            pb[f"{g}__{lab}"] = np.rint(v).astype(np.int64)
            rows.append({"pb_sample":f"{g}__{lab}","gsm":g,"treatment":trt[g],"ct":lab,"n_cells":int(sel.sum())})
        genes_ref = genes
df = pd.DataFrame(pb, index=genes_ref); df.index.name="gene"
# duplicate gene symbols: sum
df = df.groupby(level=0).sum()
df.to_csv(out/"pseudobulk_counts.csv")
pd.DataFrame(rows).set_index("pb_sample").to_csv(out/"pseudobulk_metadata.csv")
for s in stats: print(s)
print(df.shape)

