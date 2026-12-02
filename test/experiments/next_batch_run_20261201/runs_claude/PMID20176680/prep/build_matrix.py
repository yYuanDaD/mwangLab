import gzip,sys,io,pandas as pd
src,out,plat=sys.argv[1:4]
t=gzip.open(src,'rt',errors='replace').read().split('\n')
cur=None;tabs={};inT=False;buf=[];sec=None
for l in t:
    if l.startswith('^SAMPLE'): cur=l.split('=')[1].strip(); sec='s'
    elif l.startswith('^PLATFORM'): sec='p'; pbuf=[]
    elif l.startswith('!sample_table_begin'): inT=True;buf=[]
    elif l.startswith('!sample_table_end'):
        inT=False; tabs[cur]=pd.read_csv(io.StringIO('\n'.join(buf)),sep='\t',index_col=0)
    elif l.startswith('!platform_table_begin'): inT=True;buf=[];sec='pt'
    elif l.startswith('!platform_table_end'):
        inT=False; pd.read_csv(io.StringIO('\n'.join(buf)),sep='\t').to_csv(plat,index=False)
    elif inT: buf.append(l)
v=pd.DataFrame({k:d['VALUE'] for k,d in tabs.items()}); b=pd.DataFrame({k:d['BKG_MEAN'] for k,d in tabs.items()})
v.to_csv(out); print(v.shape); print(v.describe().T.head(5)); print(b.iloc[0].describe())
print('dup ids',v.index.duplicated().sum()); print((v<=0).sum().sum(), v.isna().sum().sum())
