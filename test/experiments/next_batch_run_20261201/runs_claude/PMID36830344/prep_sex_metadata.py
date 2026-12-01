"""Add a Y-gene-inferred sex column to the GSE220191 metadata.

The paper (S2.2.p1) used half male / half female rats but GEO metadata has no
sex field. Sex is inferred from summed counts of Kdm5d + Eif2s3y + Uty (chrY):
males show hundreds-thousands of reads, females ~0. Writes
GSE220191_metadata_sex.csv next to this script.
"""
import sys
from pathlib import Path

import pandas as pd

data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/GSE220191")
out = Path(__file__).with_name("GSE220191_metadata_sex.csv")

d = pd.read_csv(data / "GSE220191_4_genes_fpkm_expression.txt.gz", sep="\t", index_col=0)
cols = [c for c in d.columns if c.startswith("count.")]
ygenes = d[d["gene_name"].isin(["Kdm5d", "Eif2s3y", "Uty"])][cols].sum()
ycpm = ygenes / d[cols].sum() * 1e6

m = pd.read_csv(data / "GSE220191_metadata.csv", index_col=0)
title_to_cpm = {c.split(".", 1)[1]: v for c, v in ycpm.items()}
m["y_cpm"] = m["title"].map(title_to_cpm)
m["sex_inferred"] = (m["y_cpm"] > 5).map({True: "M", False: "F"})
m.to_csv(out)
print(m[["title", "characteristics_ch1.1.treatment", "y_cpm", "sex_inferred"]].to_string())
