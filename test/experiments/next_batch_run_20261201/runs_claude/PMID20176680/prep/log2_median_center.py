import sys,numpy as np,pandas as pd
vals,plat,out=sys.argv[1:4]
v=pd.read_csv(vals,index_col=0); p=pd.read_csv(plat).set_index('ID')
assert (v>0).all().all()
l=np.log2(v); l.index=p.loc[l.index,'GENE_NAME'].values
assert not l.index.duplicated().any()
l=l-l.median(axis=0)   # per-sample median centring (loading/exposure differences), log2 scale
l.index.name='GENE_NAME'; l.round(5).to_csv(out); print(l.shape)
