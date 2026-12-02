"""Build a gene x sample log2 matrix for GSE209885 from the soft file.
Sample VALUE = Agilent normalized signal (linear, trimmed-mean scaled to 2500).
Control probes dropped; probes without gene symbol dropped; probes of the same gene averaged on the log2 scale.
"""
import gzip, io, sys
import numpy as np, pandas as pd

soft, out = sys.argv[1], sys.argv[2]
plat, samples, cur, buf, name = None, {}, None, None, None
with gzip.open(soft, 'rt', errors='replace') as f:
    for line in f:
        if line.startswith('^PLATFORM'):
            cur = 'plat'
        elif line.startswith('^SAMPLE'):
            cur = 'sample'; name = line.split('=')[1].strip()
        elif line.startswith('!platform_table_begin') or line.startswith('!sample_table_begin'):
            buf = []
        elif line.startswith('!platform_table_end'):
            plat = pd.read_csv(io.StringIO(''.join(buf)), sep='\t', dtype=str); buf = None
        elif line.startswith('!sample_table_end'):
            d = pd.read_csv(io.StringIO(''.join(buf)), sep='\t'); samples[name] = d.set_index('ID_REF')['VALUE']; buf = None
        elif buf is not None:
            buf.append(line)
M = pd.DataFrame(samples)
M.index = M.index.astype(str)
plat = plat.set_index('ID')
ok = plat[(plat['CONTROL_TYPE'] == 'FALSE') & plat['GENE_SYMBOL'].notna()].index
print('platform rows', len(plat), 'sample rows', len(M), 'control types', plat['CONTROL_TYPE'].value_counts().to_dict())
M = M.loc[M.index.intersection(ok)]
print('min value', M.min().min(), 'nonpositive', int((M <= 0).sum().sum()))
L = np.log2(M.clip(lower=1.0))
L['gene'] = plat.loc[L.index, 'GENE_SYMBOL'].values
G = L.groupby('gene').mean()
print('probes', len(L), 'genes', len(G))
G.index.name = 'gene'
G.to_csv(out)
