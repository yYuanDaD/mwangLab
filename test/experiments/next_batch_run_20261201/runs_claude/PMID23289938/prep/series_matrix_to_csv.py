"""Convert GEO series matrix (log2 Partek-normalised, probe sets) to CSV for the case runner."""
import sys, pandas as pd
src, dst = sys.argv[1], sys.argv[2]
df = pd.read_csv(src, sep="\t", comment="!", index_col=0, encoding="utf-8")
df.index = df.index.astype(str)
df = df[~df.index.str.contains("series_matrix")]
df.to_csv(dst, encoding="utf-8")
print(df.shape)
