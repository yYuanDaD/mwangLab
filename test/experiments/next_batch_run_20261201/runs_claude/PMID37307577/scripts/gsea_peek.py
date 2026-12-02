import sys,glob,pandas as pd
for f in glob.glob(sys.argv[1]+"/**/*GSEA_Hallmark.csv",recursive=True):
    d=pd.read_csv(f); print(f.split("GSE208205")[-1]); 
    c=[x for x in d.columns if x in("Term","NES","FDR q-val","NOM p-val")]
    d=d.set_index("Term") if "Term" in d else d
    print(d.loc[[t for t in d.index if any(k in t for k in("HYPOXIA","OXIDATIVE","GLYCOLYSIS"))],[x for x in("NES","NOM p-val","FDR q-val") if x in d.columns]])
