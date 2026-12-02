import pandas as pd, sys, re
base = sys.argv[1]
m = pd.read_csv(base + '/GSE28498_series_matrix_values.csv', index_col=0)
ann = pd.read_csv(base + '/GSE28498_series_matrix_values_platform.csv', index_col=0, low_memory=False)
ga = ann['gene_assignment'].reindex(m.index)
def sym(s):
    if not isinstance(s, str) or s.strip() == '---': return None
    parts = s.split(' /// ')[0].split(' // ')
    return parts[1].strip() if len(parts) > 1 and parts[1].strip() != '---' else None
g = ga.map(sym)
m = m[g.notna()].copy(); m['gene'] = g[g.notna()]
m['_mean'] = m.drop(columns='gene').mean(axis=1)
m = m.sort_values('_mean', ascending=False).drop_duplicates('gene').drop(columns='_mean')
m = m.set_index('gene'); m.index.name = 'gene'
print(m.shape)
m.to_csv(base + '/GSE28498_gene_level_linear.csv')
