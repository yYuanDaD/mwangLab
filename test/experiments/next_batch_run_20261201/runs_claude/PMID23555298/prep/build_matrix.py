import GEOparse, pandas as pd, numpy as np
g=GEOparse.get_GEO(filepath="data/GSE47881/GSE47881_family.soft.gz", silent=True)
cols={k:s.table.set_index("ID_REF")["VALUE"] for k,s in g.gsms.items()}
m=pd.DataFrame(cols); m.index.name="probe"
print(m.shape, m.isna().sum().sum(), m.min().min(), m.max().max())
m.to_csv("test/experiments/next_batch_run_20261201/runs_claude/PMID23555298/prep/GSE47881_mas5_matrix.csv")
md=pd.read_csv("data/GSE47881/GSE47881_metadata.csv",index_col=0)
print(md.columns.tolist()); print(md.iloc[:4,:6])
print(md.groupby("characteristics_ch1.0.patientid")["characteristics_ch1.2.time"].agg(lambda x: tuple(sorted(x))).value_counts())
