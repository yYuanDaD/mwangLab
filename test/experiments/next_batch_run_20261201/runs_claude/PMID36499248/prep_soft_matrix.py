"""Build the SST-RMA gene-level matrix for GSE199465 from the GSM data tables in the family SOFT file.

GEO deposited no series-level matrix; each GSM table holds ID_REF + VALUE (TAC 4.0 Gene Level SST-RMA, log2).
GSM5973680 (Liver HFD rep3) has an empty table: it failed QC per its description and is left out.
"""
import gzip
import sys
import pandas as pd

soft = sys.argv[1] if len(sys.argv) > 1 else "E:/agent/mwangLab_pdf/data/GSE199465/GSE199465_family.soft.gz"
out = sys.argv[2] if len(sys.argv) > 2 else "E:/agent/mwangLab_pdf/data/GSE199465/GSE199465_sstrma_from_soft.csv"

cols = {}
cur = None
in_table = False
header = None
rows = []
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=", 1)[1].strip()
        elif line.startswith("!sample_table_begin"):
            in_table, header, rows = True, None, []
        elif line.startswith("!sample_table_end"):
            in_table = False
            if rows:
                df = pd.DataFrame(rows, columns=header)
                cols[cur] = pd.to_numeric(df.set_index("ID_REF")["VALUE"], errors="coerce")
        elif in_table:
            parts = line.split("\t")
            if header is None:
                header = parts
            else:
                rows.append(parts)

mat = pd.DataFrame(cols)
mat.index.name = "ID_REF"
print(mat.shape, mat.isna().sum().sum(), float(mat.min().min()), float(mat.max().max()))
mat.to_csv(out)

# Second file: same rows/values, rows relabelled with the gene symbol from the GPL24242 platform
# table (first "(Symbol)" in mrna_assignment) when that symbol is unique on the array; otherwise
# the transcript-cluster ID is kept. Each row is still one transcript cluster (no collapsing).
import re
plat = {}
in_p = False
hdr = None
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        if line.startswith("!platform_table_begin"):
            in_p = True
            hdr = None
            continue
        if line.startswith("!platform_table_end"):
            break
        if in_p:
            parts = line.rstrip("\n").split("\t")
            if hdr is None:
                hdr = parts
                continue
            m = re.search(r"Mus musculus [^/]*\(([A-Za-z0-9.\-]+)\)", parts[7])
            plat[parts[0]] = m.group(1) if m else None
sym = pd.Series({i: plat.get(i) for i in mat.index})
counts = sym.value_counts()
label = [s if (s is not None and counts.get(s, 0) == 1) else i for i, s in sym.items()]
mat2 = mat.copy()
mat2.index = label
mat2.index.name = "feature"
print("symbol-labelled rows:", int(sum(l != i for l, i in zip(label, mat.index))), "of", len(label))
mat2.to_csv(out.replace(".csv", "_symbol.csv"))
