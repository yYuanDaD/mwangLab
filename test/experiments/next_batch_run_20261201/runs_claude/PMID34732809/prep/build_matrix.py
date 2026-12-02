import gzip, sys, pandas as pd
src, out = sys.argv[1], sys.argv[2]
cols = {}; cur=None; mode=None; plat=[]; ph=None
with gzip.open(src,'rt',errors='replace') as f:
    for l in f:
        l=l.rstrip('\n')
        if l.startswith('^SAMPLE'): cur=l.split('=')[1].strip(); mode=None
        elif l.startswith('^PLATFORM'): mode=None; cur=None
        elif l.startswith('!sample_table_begin'): mode='s'; hdr=True; cols[cur]=[]
        elif l.startswith('!sample_table_end'): mode=None
        elif l.startswith('!platform_table_begin'): mode='p'
        elif l.startswith('!platform_table_end'): mode=None
        elif mode=='s':
            if hdr: hdr=False; continue
            a=l.split('\t'); cols[cur].append((a[0],float(a[1])))
        elif mode=='p': plat.append(l.split('\t'))
df=pd.DataFrame({k:dict(v) for k,v in cols.items()})
df.index.name='ID_REF'
print('matrix',df.shape, 'nan',int(df.isna().sum().sum()))
if plat:
    p=pd.DataFrame(plat[1:],columns=plat[0]); print(p.columns.tolist()); print(p.head(3).to_string()); p.to_csv(out.replace('.csv','_platform.csv'),index=False)
df.to_csv(out)
