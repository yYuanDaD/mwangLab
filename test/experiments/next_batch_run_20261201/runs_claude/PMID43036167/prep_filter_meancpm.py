"""Paper S2.5.p1: raw counts -> CPM; miRNAs with mean CPM < 1 excluded before DESeq2.
Mean is over all 14 deposited libraries (7 protocol-adherent participants x pre/post).
Writes the filtered raw-count matrix (values unchanged) as CSV.
"""
import sys
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
x = pd.read_csv(src, sep=None, engine="python", index_col=0)
cpm = x / x.sum(axis=0) * 1e6
keep = cpm.mean(axis=1) >= 1
x.loc[keep].to_csv(out)
print(f"kept {int(keep.sum())}/{len(keep)} miRNAs (mean CPM >= 1)")
