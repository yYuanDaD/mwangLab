"""Drop Excel-date-mangled gene IDs that collide (e.g. two rows both named '1-Mar').

The deposited Cufflinks FPKM table has gene symbols converted by Excel
(Sept*/March* genes -> 'N-Sep'/'N-Mar'). Unique mangled names are kept as-is
(they are just unusual labels); the IDs that occur more than once ('1-Mar',
'2-Mar': Marchf1/Marc1-type collisions) cannot be resolved to one gene, so all
their rows are removed. Values are not changed.
"""
import sys
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
x = pd.read_csv(src, sep="\t", index_col=0)
dup = x.index[x.index.duplicated(keep=False)]
print("dropping duplicated IDs:", sorted(set(dup)), "rows:", len(dup))
x = x[~x.index.isin(dup)]
x.index.name = "Gene"
x.to_csv(out)
print(x.shape)
