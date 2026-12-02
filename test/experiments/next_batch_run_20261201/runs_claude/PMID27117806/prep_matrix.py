"""Build the GSE74469 expression matrix from the GEO family SOFT file.

GEO deposits no series matrix for GSE74469; each GSM table holds the
submitter's RMA log2 VALUE (Affymetrix Expression Console 1.4.1). This script
pivots those tables into probe x GSM, keeps probe sets whose platform
'Species Scientific Name' is Homo sapiens (paper S3.p3/S3.p4: "all probe sets
annotated as human"), and applies the paper's abundance filter: median log2
expression > 7 across all deposited samples (S3.p1, S3.p3). Output:
GSE74469_rma_human_median7.csv (index = probe set name, plus a miRNA_ID
annotation column is NOT included so the matrix is purely numeric; the
annotation goes to a side file).
"""
import gzip
import sys
from pathlib import Path

import pandas as pd

soft = Path(sys.argv[1])
out_dir = Path(sys.argv[2])

platform_rows, samples = [], {}
cur, in_tab, header = None, False, None
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        line = line.rstrip("\n")
        if line.startswith("^PLATFORM"):
            cur = ("platform", None)
        elif line.startswith("^SAMPLE"):
            cur = ("sample", line.split("=", 1)[1].strip())
        elif line.startswith("!platform_table_begin") or line.startswith("!sample_table_begin"):
            in_tab, header = True, None
        elif line.startswith("!platform_table_end") or line.startswith("!sample_table_end"):
            in_tab = False
        elif in_tab:
            parts = line.split("\t")
            if header is None:
                header = parts
                continue
            if cur[0] == "platform":
                platform_rows.append(dict(zip(header, parts)))
            else:
                samples.setdefault(cur[1], {})[parts[0]] = float(parts[1]) if parts[1] not in ("", "null") else float("nan")

ann = pd.DataFrame(platform_rows).set_index("ID")
mat = pd.DataFrame(samples)
# "annotated as human (both mature and pre-miRNA)": human miRNA + stem-loop
# probe sets only (4603 on the array per S3.p1); snoRNA/CDBox/rRNA/spike-ins out.
human = ann.index[(ann["Species Scientific Name"] == "Homo sapiens")
                  & ann["Sequence Type"].isin(["miRNA", "stem-loop"])]
mat_h = mat.loc[mat.index.intersection(human)]
med = mat_h.median(axis=1)
keep = mat_h[med > 7]
out_dir.mkdir(parents=True, exist_ok=True)
keep.index.name = "probe_set"
keep.to_csv(out_dir / "GSE74469_rma_human_median7.csv")
# Same matrix indexed by miRBase name (so the paper's Table 1/2 names can be
# looked up); the one duplicated name (hsa-mir-6800 _st/_x_st) gets the
# probe-set name appended.
names = ann.loc[keep.index, "miRNA_ID"]
dup = names.duplicated(keep=False)
names = names.where(~dup, names + "|" + names.index)
by_name = keep.copy()
by_name.index = names.values
by_name.index.name = "mirna"
by_name.to_csv(out_dir / "GSE74469_rma_human_median7_by_mirna.csv")
ann.loc[keep.index, ["Probe Set ID", "Transcript ID(Array Design)", "Sequence Type", "miRNA_ID"]].to_csv(
    out_dir / "GSE74469_rma_human_median7_annotation.csv")
print(f"all probes {mat.shape}, human {mat_h.shape}, median>7 {keep.shape}")
print(ann.loc[keep.index, "Sequence Type"].value_counts().to_dict())
