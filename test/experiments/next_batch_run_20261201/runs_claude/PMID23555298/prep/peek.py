import sys, GEOparse
g=GEOparse.get_GEO(filepath="data/GSE47881/GSE47881_family.soft.gz", silent=True)
k=list(g.gsms)[0]; t=g.gsms[k].table; print(k,t.shape); print(t.head()); print(g.gsms[k].table.columns.tolist())
print(list(g.gpls)); 
