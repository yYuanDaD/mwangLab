"""Build the GSE109657 expression matrix (transcript cluster x GSM) from the family SOFT
sample tables (VALUE = the submitters' RMA values divided by the per-probe median of all
22 samples and log2-transformed, i.e. the paper's own S4.13.p2 preprocessing), then map
transcript clusters to gene symbols via the platform GB_ACC (RefSeq) column and MyGene.info.

GPL16686 has no gene-symbol column in GEO and no GEO .annot file; the Bioconductor
hugene20sttranscriptcluster.db package is not installed here.

Usage: python -I prep_soft_matrix.py <family.soft.gz> <out_dir>
Writes:
  GSE109657_soft_values.csv         all 53,617 transcript clusters (index ID_REF)
  GSE109657_probe_symbol_map.csv    ID_REF, GB_ACC, symbol
  GSE109657_gene_level.csv          one row per symbol (index = symbol). When several
                                    transcript clusters share a symbol, the one with the
                                    largest across-sample variance is kept.
"""
import gzip
import sys
from pathlib import Path

import mygene
import pandas as pd

soft, out = Path(sys.argv[1]), Path(sys.argv[2])
samples, plat_rows = {}, []
cur, in_tab, in_plat = None, False, False
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=", 1)[1].strip()
        elif line.startswith("!sample_table_begin"):
            in_tab, rows = True, {}
            next(f)
        elif line.startswith("!sample_table_end"):
            in_tab = False
            samples[cur] = pd.Series(rows, dtype=float)
        elif in_tab:
            p = line.split("\t")
            rows[p[0]] = float(p[1]) if len(p) > 1 and p[1] not in ("", "null") else float("nan")
        elif line.startswith("!platform_table_begin"):
            in_plat = True
        elif line.startswith("!platform_table_end"):
            in_plat = False
        elif in_plat:
            plat_rows.append(line.split("\t"))

mat = pd.DataFrame(samples)
mat.index = mat.index.astype(str)
mat.index.name = "ID_REF"
mat.to_csv(out / "GSE109657_soft_values.csv")
print("matrix", mat.shape, "NaN", int(mat.isna().sum().sum()))

plat = pd.DataFrame(plat_rows[1:], columns=plat_rows[0]).set_index("ID")
acc = plat["GB_ACC"].reindex(mat.index).fillna("").str.strip()
accs = sorted({a for a in acc if a})
res = mygene.MyGeneInfo().querymany(accs, scopes="refseq", fields="symbol",
                                    species="human", as_dataframe=False, verbose=False)
amap = {}
for r in res:
    if "symbol" in r and r["query"] not in amap:
        amap[r["query"]] = r["symbol"]
sym = acc.map(lambda a: amap.get(a))
pd.DataFrame({"GB_ACC": acc, "symbol": sym}).to_csv(out / "GSE109657_probe_symbol_map.csv")
print("RefSeq accessions", len(accs), "mapped", len(amap),
      "| transcript clusters with symbol", int(sym.notna().sum()))

m = mat[sym.notna()].copy()
m["_sym"] = sym[sym.notna()]
m["_var"] = mat.loc[m.index].var(axis=1)
m = m.sort_values("_var", ascending=False).drop_duplicates("_sym")
gene = m.drop(columns="_var").set_index("_sym")
gene.index.name = "symbol"
gene.to_csv(out / "GSE109657_gene_level.csv")
print("gene-level matrix", gene.shape)
