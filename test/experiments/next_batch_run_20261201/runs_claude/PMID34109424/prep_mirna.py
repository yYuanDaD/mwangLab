"""Extract the raw-count matrix from GSE168712_All_Expressed_miRNA.csv.

The deposited CSV is an Excel export with a ~50-line legend above the real
header (row starting 'Pre-miRNA Index'). Keep miR_name as the feature ID and
the six '(raw)' columns, renamed to Trained1..Control3. Duplicate miR_name rows
(same mature miRNA reported from several precursor loci) are summed, as is
usual for mature-miRNA count tables.
Usage: python prep_mirna.py <in.csv> <out.csv>
"""
import sys
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
raw = pd.read_csv(src, header=None, dtype=str)
# the legend's first line also starts with 'Pre-miRNA Index'; the table header has miR_name in column 3
hdr = raw.index[(raw.iloc[:, 0] == "Pre-miRNA Index") & (raw.iloc[:, 2] == "miR_name")][0]
df = raw.iloc[hdr + 1:].copy()
df.columns = [str(c).strip() for c in raw.iloc[hdr].tolist()]
print("header:", list(df.columns))
raw_cols = [c for c in df.columns if str(c).endswith("(raw)")]
assert len(raw_cols) == 6, raw_cols
m = df[["miR_name"] + raw_cols].dropna(subset=["miR_name"]).copy()
m.columns = ["miR_name"] + [c.replace("(raw)", "") for c in raw_cols]
for c in m.columns[1:]:
    m[c] = pd.to_numeric(m[c], errors="coerce").fillna(0)
n_dup = int(m["miR_name"].duplicated().sum())
# verified: every duplicated miR_name has identical counts in all six columns (one mature
# miRNA listed once per precursor locus), so keep the first row rather than summing.
assert (m[m["miR_name"].duplicated(keep=False)].groupby("miR_name").nunique().max(axis=1) == 1).all()
m = m.drop_duplicates("miR_name").set_index("miR_name").sort_index()
# Vendor labels -> GEO sample-title labels. GEO sister series GSE168711 records the pairing
# (title 'treadmill 1 [lncRNA]' has description 'Trained1'; 'NC1' has 'Control1').
m.columns = [c.replace("Trained", "treadmill_").replace("Control", "NC_") for c in m.columns]
m.to_csv(out)
print(f"columns={list(m.columns)}")
print(f"rows={len(m)} duplicated_names_dropped={n_dup} integer_fraction={(m % 1 == 0).values.mean():.3f}")
