import pandas as pd,glob,re,sys
d='E:/agent/mwangLab_pdf/data/GSE232700/'
out=sys.argv[1]
raw={}
for f in sorted(glob.glob(d+'*__[MF]_TP*.csv')):
    df=pd.read_csv(f,index_col=0)
    for c in df.columns:
        if re.search(r'_\d+$',c):
            raw[re.sub(r'_\d+$','',c)]=df[c]
m=pd.DataFrame(raw)
print(m.shape,'features with any NaN',m.isna().any(axis=1).sum(),'complete',(~m.isna().any(axis=1)).sum())
print(m.isna().sum(axis=1).value_counts().head())
m=m.reindex(sorted(m.columns),axis=1)
m.index.name='miRNA'
m.to_csv(out)
