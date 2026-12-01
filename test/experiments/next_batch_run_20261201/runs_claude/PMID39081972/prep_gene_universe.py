"""Restrict the deposited raw counts to the paper's 18,357-gene universe (S2.13.p1).

The authors' DESeq2-normalised file (GSE203554_normalised.borchelt.final.txt.gz) holds exactly
the 18,357 genes the paper analysed; the raw file has 26,667. The paper does not state the
filter rule, so the gene set is taken from the authors' own normalised file. Values are the raw
integer counts, unchanged.
"""
import sys
import pandas as pd

raw_path, norm_path, out_path = sys.argv[1:4]
raw = pd.read_csv(raw_path, sep=None, engine="python", index_col=0)
norm = pd.read_csv(norm_path, sep=None, engine="python", index_col=0)
keep = [g for g in norm.index if g in raw.index]
missing = [g for g in norm.index if g not in raw.index]
out = raw.loc[keep, list(norm.columns)]
out.index.name = "gene"
out.to_csv(out_path)
print(f"raw {raw.shape}, normalised {norm.shape}, kept {out.shape}, normalised genes missing from raw: {len(missing)}")
