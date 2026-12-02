import gzip, sys, io
import numpy as np, pandas as pd
src, soft, out = sys.argv[1:4]
lines = gzip.open(src,'rt',errors='replace').read().split('\n')
h = [i for i,l in enumerate(lines) if l.startswith('ID_REF')][0]
df = pd.read_csv(io.StringIO('\n'.join(lines[h:])), sep='\t', index_col=0)
cols = list(df.columns)
sig = [c for c in cols if not c.startswith('Detection')]
# pandas renames duplicate 'Detection Pval' to .1 etc; positions are signal,pval pairs
names = list(pd.read_csv(io.StringIO(lines[h]), sep='\t', header=None).iloc[0])
sigcols = cols[0::2]; pcols = cols[1::2]
x = df[sigcols].astype(float); p = df[pcols].astype(float)
sample_names = [n for n in names[1::2]]
gsm = {}
for n in sample_names:
    k = int(n.split('rp')[1]); gsm[n] = 'GSM%d' % ((801693 if n.startswith('7EX') else 801699) + k)
x.columns = [gsm[n] for n in sample_names]; p.columns = x.columns
print('probes', len(x), 'samples', list(x.columns))
keep = (p < 0.05).sum(axis=1) >= 6   # detected in >= one group's worth of arrays
x = x[keep]
print('detected probes', len(x))
l = np.log2(x.clip(lower=1))
# quantile normalisation
r = l.rank(method='first').astype(int)
srt = np.sort(l.values, axis=0).mean(axis=1)
qn = pd.DataFrame(srt[r.values-1], index=l.index, columns=l.columns)
# annotation
f = gzip.open(soft,'rt',errors='replace'); on=False; rows=[]
for ln in f:
    if ln.startswith('!platform_table_begin'): on=True; hdr=f.readline().rstrip('\n').split('\t'); continue
    if ln.startswith('!platform_table_end'): break
    if on: rows.append(ln.rstrip('\n').split('\t'))
ann = pd.DataFrame(rows, columns=hdr).set_index('ID')
sym = ann['Symbol'].reindex(qn.index)
ok = sym.notna() & (sym.str.strip()!='')
qn = qn[ok]; sym = sym[ok]
qn['__s'] = sym.values
qn['__m'] = qn.drop(columns='__s').mean(axis=1)
qn = qn.sort_values('__m', ascending=False).drop_duplicates('__s')
qn = qn.set_index('__s').drop(columns='__m'); qn.index.name='gene_symbol'
print('genes', qn.shape)
qn.to_csv(out)
