import gzip, sys, io
import pandas as pd
src, out = sys.argv[1], sys.argv[2]
vals = {}; plat = None
cur = None; mode = None; buf = []
def flush():
    global buf, mode, cur
    if buf and mode == 'sample':
        df = pd.read_csv(io.StringIO(''.join(buf)), sep='\t', index_col=0)
        vals[cur] = df['VALUE']
    elif buf and mode == 'platform':
        global plat
        plat = pd.read_csv(io.StringIO(''.join(buf)), sep='\t', index_col=0, low_memory=False)
    buf = []; mode = None
with gzip.open(src, 'rt', errors='replace') as f:
    for l in f:
        if l.startswith('^SAMPLE'): cur = l.split('=')[1].strip()
        elif l.startswith('!sample_table_begin'): mode = 'sample'; buf = []
        elif l.startswith('!sample_table_end'): flush()
        elif l.startswith('!platform_table_begin'): mode = 'platform'; buf = []
        elif l.startswith('!platform_table_end'): flush()
        elif mode: buf.append(l)
m = pd.DataFrame(vals)
print('probes x samples', m.shape, 'platform', None if plat is None else plat.shape)
col = [c for c in plat.columns if c.lower() in ('gene symbol','gene_symbol')][0]
sym = plat[col].astype(str).str.split(' /// ').str[0].str.strip()
sym = sym.reindex(m.index)
ok = sym.notna() & ~sym.isin(['nan','---',''])
m = m[ok.values]; sym = sym[ok]
print('annotated probes', m.shape[0])
best = m.mean(axis=1).groupby(sym.values).idxmax()
g = m.loc[best.values]; g.index = best.index
g.index.name = 'gene_symbol'
print('genes', g.shape, 'min', g.min().min(), 'max', g.max().max())
g.to_csv(out)
