"""Merge the two per-sex raw count files of GSE287100 into one matrix (gene symbols x 112 samples).

Column names are kept as deposited (e.g. 1L, 1R); mouse numbers are unique across sexes.
Run: python prep_merge.py <data_dir> <out_csv>
"""
import sys
from pathlib import Path

import pandas as pd

data_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
parts = []
for sex in ("Female", "Males"):
    f = data_dir / f"GSE287100_DO_Casting_Gastrocnemius_-_{sex}-rawdata.txt.gz"
    d = pd.read_csv(f, sep="\t", index_col=0)
    assert d.index.is_unique
    parts.append(d)
assert parts[0].index.equals(parts[1].index), "gene lists differ between files"
assert not set(parts[0].columns) & set(parts[1].columns), "overlapping sample names"
m = pd.concat(parts, axis=1)
m.index.name = "gene"
out.parent.mkdir(parents=True, exist_ok=True)
m.to_csv(out)
print(m.shape)
