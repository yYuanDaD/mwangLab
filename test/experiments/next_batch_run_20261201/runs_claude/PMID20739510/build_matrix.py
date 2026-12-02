import gzip, sys, pandas as pd, numpy as np, io
src, out = sys.argv[1], sys.argv[2]
samples = {}; plat = None
cur = None; mode=None; buf=[]
def flush():
    global buf
    if cur and buf:
        df = pd.read_csv(io.StringIO("".join(buf)), sep="\t", dtype=str)
        if mode=="sample": samples[cur]=df
        else: plat_holder.append(df)
    buf=[]
plat_holder=[]
with gzip.open(src,"rt",errors="ignore") as f:
    for l in f:
        if l.startswith("^SAMPLE"): cur=l.split("=")[1].strip(); mode="sample"
        elif l.startswith("^PLATFORM"): cur="PLAT"; mode="plat"
        elif l.startswith("!sample_table_begin") or l.startswith("!platform_table_begin"): buf=[]; rec=True
        elif l.startswith("!sample_table_end") or l.startswith("!platform_table_end"): flush(); cur=None if mode=="sample" else cur
        elif l.startswith("!") or l.startswith("^") or l.startswith("#"): pass
        else: buf.append(l)
plat=plat_holder[0]
print(plat.columns.tolist(), len(plat), len(samples))
M = pd.DataFrame({g: d.set_index("ID_REF")["VALUE"].astype(float) for g,d in samples.items()})
print(M.shape, M.stack().describe())
M.index.name="ID_REF"
M.to_pickle(out+".pkl"); plat.to_pickle(out+".plat.pkl")
