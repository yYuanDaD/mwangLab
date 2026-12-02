import sys, pandas as pd
m=pd.read_csv(sys.argv[1],index_col=0); p=pd.read_csv(sys.argv[2],dtype=str)
def sym(s):
    if not isinstance(s,str) or s.strip()=='---': return None
    first=s.split('///')[0].split('//')
    return first[1].strip() if len(first)>1 and first[1].strip() not in ('','---') else None
p['sym']=p['gene_assignment'].map(sym)
p['ID']=p['ID'].astype(str); m.index=m.index.astype(str)
mp=p.dropna(subset=['sym']).set_index('ID')['sym']
g=m.loc[m.index.intersection(mp.index)].copy(); g['gene']=mp.loc[g.index].values
print('probes',m.shape[0],'mapped',g.shape[0],'genes',g.gene.nunique())
g=g.groupby('gene').mean(); g.index.name='gene'
g.to_csv(sys.argv[3]); print(g.shape)
