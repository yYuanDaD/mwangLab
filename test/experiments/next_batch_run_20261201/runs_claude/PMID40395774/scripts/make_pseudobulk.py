"""Sum raw UMI counts over all cells per sample (no cell-type labels are deposited). Output genes x 6 samples."""
import sys, pathlib, scipy.io, pandas as pd, numpy as np
run = pathlib.Path(sys.argv[1]); un = run / "unpacked"
cols = {}; ncells = {}
for d in sorted(un.iterdir()):
    if not d.is_dir(): continue
    gsm = d.name.split("_")[0]
    m = scipy.io.mmread(str(d / "matrix.mtx")).tocsr()          # genes x cells
    genes = [l.rstrip("\n").split("\t") for l in open(d / "genes.tsv")]
    sym = [g[1] if len(g) > 1 else g[0] for g in genes]
    assert m.shape[0] == len(sym)
    cols[gsm] = pd.Series(np.asarray(m.sum(axis=1)).ravel().astype(np.int64), index=sym)
    ncells[gsm] = m.shape[1]
    print(gsm, m.shape, int(m.sum()), "nonint:", bool((m.data % 1 != 0).any()))
df = pd.DataFrame(cols)
print("duplicated symbols:", int(df.index.duplicated().sum()))
df = df.groupby(level=0).sum()
df.index.name = "gene"
df.to_csv(run / "pseudobulk_allcells_counts.csv")
pd.Series(ncells, name="n_cells").to_csv(run / "pseudobulk_n_cells.csv")
print(df.shape)
