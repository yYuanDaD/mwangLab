import gzip, sys, pandas as pd, io
src, out = sys.argv[1], sys.argv[2]
cols = {}; ann = None
cur = None; buf = None; mode = None
for l in gzip.open(src, 'rt', errors='replace'):
    if l.startswith('^SAMPLE'):
        cur = l.split('=')[1].strip(); mode = None
    elif l.startswith('^PLATFORM'):
        cur = None; mode = 'plat'
    elif l.startswith('!sample_table_begin'):
        buf = []; mode = 'sample'
    elif l.startswith('!sample_table_end'):
        df = pd.read_csv(io.StringIO(''.join(buf)), sep='\t', index_col=0)
        cols[cur] = df['VALUE']; buf = None; mode = None
    elif l.startswith('!platform_table_begin'):
        buf = []; mode = 'platt'
    elif l.startswith('!platform_table_end'):
        ann = pd.read_csv(io.StringIO(''.join(buf)), sep='\t', index_col=0, low_memory=False); buf = None; mode = None
    elif buf is not None:
        buf.append(l)
m = pd.DataFrame(cols)
print(m.shape, m.stack().describe().to_dict())
if ann is not None:
    print(ann.columns.tolist()); print(ann.head(3).to_string())
m.index = m.index.astype(str)
m.index.name = 'ID_REF'
m.to_csv(out)
if ann is not None:
    ann.to_csv(out.replace('.csv', '_platform.csv'))
