import pandas as pd, sys
pk, out = sys.argv[1], sys.argv[2]
M = pd.read_pickle(pk+".pkl"); P = pd.read_pickle(pk+".plat.pkl")
P = P.set_index("ID")
sym = P.loc[M.index, "GENE_SYMBOL"]
ctl = P.loc[M.index, "CONTROL_TYPE"]
keep = (ctl.astype(str).str.upper().isin(["FALSE","0"])) & sym.notna() & (sym.astype(str).str.strip()!="")
print("kept probes", keep.sum(), "of", len(M), "control types", ctl.value_counts().to_dict())
G = M[keep].groupby(sym[keep]).mean()   # mean of probes per gene symbol (log scale)
G.index.name = "gene_symbol"
print(G.shape)
G.to_csv(out)
