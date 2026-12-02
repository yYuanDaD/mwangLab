"""Build probe-level RMA log2 matrix + annotation from GSE201202 family SOFT (sample tables)."""
import gzip, sys, pandas as pd
soft, out_mx, out_ann = sys.argv[1:4]
cols = {}; cur = None; mode = None; plat = []; gsm_rows = {}
for l in gzip.open(soft, 'rt', errors='replace'):
    l = l.rstrip('\n')
    if l.startswith('^SAMPLE'): cur = l.split('=')[1].strip(); gsm_rows[cur] = []; continue
    if l.startswith('!sample_table_begin'): mode = 'S'; hdr = True; continue
    if l.startswith('!sample_table_end'): mode = None; continue
    if l.startswith('!platform_table_begin'): mode = 'P'; continue
    if l.startswith('!platform_table_end'): mode = None; continue
    if mode == 'S':
        if hdr: hdr = False; continue
        a = l.split('\t'); gsm_rows[cur].append((a[0], float(a[1])))
    elif mode == 'P': plat.append(l.split('\t'))
mx = pd.DataFrame({g: pd.Series(dict(r)) for g, r in gsm_rows.items()})
mx.index.name = 'probe_id'
mx.to_csv(out_mx)
ann = pd.DataFrame(plat[1:], columns=plat[0])
def sym(x):
    p = x.split(' /// ')[0].split(' // ')
    return p[1] if len(p) > 1 and p[1] != '---' else ''
ann['symbol'] = ann['gene_assignment'].map(sym)
ann[['ID', 'symbol', 'category']].to_csv(out_ann, index=False)
print(mx.shape, mx.min().min(), mx.max().max(), (ann.symbol != '').sum())
