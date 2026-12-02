import json
rd="test/experiments/next_batch_run_20261201/runs_claude/PMID37307577"
P="E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC10527747.paper.md"
thr={"metric":"padj","cutoff":0.05,"effect_metric":"log2FoldChange","effect_cutoff":None,"inclusive":False}
def ex(ct,role):
    return {"name":f"ex_vs_sed_{ct}","tool":"tools.deseq2_tools:run_deseq2_analysis",
     "args":{"design_column":"grp","control_group":"SED","treatment_group":"EX","alpha":0.05,"subset":None} ,
     "subset":{"ct":[ct]},"role":role,"reasoning":f"pseudobulk DESeq2, 3 EX vs 3 SED tumors, stratum {ct}"}
execs=[]
for ct,role in (("all","primary"),("tumor","exploratory"),("immune","exploratory")):
    e=ex(ct,role); del e["args"]["subset"]; execs.append(e)
spec={"run_dir":rd,"request":"Analyze GSE208205 (scrnaseq, screen route pseudobulk) for PMID 37307577: how exercise affects gene expression as the paper intends.",
"decision_maker":"Claude Sonnet 5.5 session","platform":"claude-code","data_root":"E:/agent/mwangLab_pdf/data",
"cases":[{"case_id":"GSE208205","accession":"GSE208205",
"inputs":{"paper":[P],"metadata":"E:/agent/mwangLab_pdf/"+rd+"/prep/pseudobulk_metadata.csv","matrix":"E:/agent/mwangLab_pdf/"+rd+"/prep/pseudobulk_counts.csv","raw_tar":False,"prep_scripts":[rd+"/scripts/make_pseudobulk.py"]},
"gates":{
"paper_reconstruction":{"final":{"accessions":["GSE208205"],
 "primary_estimand":"Effect of treadmill exercise (45 min/day, 12 m/min, 12-14 d) on YUMMER1.7 tumor gene expression: exercise vs sedentary tumors, 3 vs 3 male C57Bl/6 mice, 10x scRNA-seq; paper compares exercise vs control within tumor cells (Hallmark GSEA) and within myeloid cells (DE, Fig 6I)",
 "planned_contrasts":["EX vs SED within tumor cell clusters (GSEA Hallmark, Fig 4E,G; S3.4.p3)","EX vs SED within myeloid cells (Seurat Wilcoxon DE, Fig 6I; S3.6.p4)"],
 "paper_threshold":{"metric":"not stated","cutoff":None,"effect_metric":None,"effect_cutoff":None,"source_locator":"S2.16.p1"},
 "paper_method":"Seurat Wilcoxon rank-sum on cells (cluster-level annotation from SCTransform/Louvain, not deposited); fgsea Hallmark",
 "paper_results":"Tumor cells: hypoxia down, OXPHOS up, glycolysis down (GSEA). Myeloid: H2-Aa/H2-Eb1/H2-Ab1 up, mt-Nd1/3/4 up, Gapdh/Pkm/Pgam1/Hk2/Pgk1/Eno1/Aldoa/Ldha down. No DEG count or threshold stated.",
 "inclusion":"6 YUMMER whole-tumor dissociations (3 sedentary, 3 exercise); only these in GSE208205 (ERK5 S496A KI mice not deposited)"},
 "reasoning":"S2.16.p1 describes 3 vs 3 scRNA-seq tumors and Seurat Wilcoxon + fgsea; S3.4.p2-p3, S3.6.p4 give the exercise-vs-control comparisons; S2.17.p1 names GSE208205. No DE threshold is stated.","locator":"S2.16.p1","confidence":"high"},
"ownership":{"final":{"owned":True,"checks":["S2.17.p1 names GSE208205","6 samples 3 Sed/3 Exercise match paper n","cells after paper QC 21967 sed / 24583 ex vs paper 21,329 / 24,308"]},"reasoning":"GEO accession cited in data availability; sample counts and cell numbers agree within ~3%.","confidence":"high"},
"alignment":{"key_column":None,"aliases":{"grp":"treatment"},"recode":{"grp":{"Sedentary":"SED","Exercise":"EX"}},"patterns":{},"exclude_samples":{},
 "reasoning":"Pseudobulk columns <GSM>__<stratum> built by scripts/make_pseudobulk.py from the 10x triples in GSE208205_RAW.tar: paper QC (UMI>200, features>500, mito<10%), raw UMI sums per sample. Strata: all cells, Ptprc+Bmp2- immune, Bmp2+Ptprc- tumor (markers used by paper S3.4.p2); cells with both/neither marker are left out of the two sub-strata. Paper cell clusters are not deposited and re-clustering is not done.","confidence":"medium"},
"matrix":{"matrix_type":"raw counts","recommended_method":"DESeq2","reasoning":"Cell Ranger raw UMI counts summed per sample; integer; mm10.","confidence":"high"},
"design":{"factors":["grp"],"references":{"grp":"SED"},"organism":"Mouse","strata":["ct"],
 "planned":["grp_EX_vs_SED_ct-all","grp_EX_vs_SED_ct-tumor","grp_EX_vs_SED_ct-immune"],
 "final":{"analysis_type":"two-group","design_column":"grp","control":"SED","treatment":"EX",
  "contrasts":[{"name":"ex_vs_sed_all","control":"SED","treatment":"EX","role":"primary"},{"name":"ex_vs_sed_tumor","control":"SED","treatment":"EX","role":"exploratory"},{"name":"ex_vs_sed_immune","control":"SED","treatment":"EX","role":"exploratory"}]},
 "reasoning":"One factor, independent animals, 3 v 3. Paper's cluster-level contrasts (tumor clusters, myeloid) cannot be reproduced without its annotation; whole-tumor pseudobulk is the primary but is influenced by composition shifts the paper reports (S3.4.p2); marker-defined tumor and immune strata approximate the paper's tumor-cell and myeloid analyses and are exploratory. Alternatives rejected: cell-level Wilcoxon (cells are not replicates), re-clustering (new unvalidated annotation).","confidence":"medium"},
"covariance":{"final":{"status":"not_required","blocking_terms":[],"covariates":[]},"reasoning":"Six independent tumors, one per animal-sample; no batch or pairing recorded in GEO. (Library/batch of captures unknown.)","confidence":"medium"},
"method":{"final":{"method":"DESeq2 (pydeseq2 Wald)","formula":"~ grp","paper_route":{"method":"Seurat Wilcoxon cell-level + fgsea","status":"blocked","reason":"cluster annotation not deposited; cell-level test treats cells as replicates"},"deviations":["pseudobulk per sample instead of cell-level Wilcoxon","marker-defined strata instead of paper clusters"]},"transform":None,"reasoning":"Raw summed UMI counts; DESeq2 on sample-level pseudobulk is the validated route.","confidence":"medium"},
"threshold":{"final":{"paper_threshold":{"metric":"not stated"},"threshold_source":"workflow_default","applied_threshold":thr,"deviation_note":"paper states no DE cutoff"},"reasoning":"S2.16.p1 gives no threshold; workflow default BH padj<0.05, no effect cutoff."},
"study":{"final":{"route":"declared_deviation","caveats":["Paper compares clusters; ours is whole tumor/marker strata, composition effects not separated","n=3 per arm; exploratory strata"]},
 "paper_counts":{},
 "paper_genes":{"ex_vs_sed_immune":["H2-Aa","H2-Eb1","H2-Ab1","mt-Nd1","mt-Nd3","mt-Nd4","Gapdh","Pkm","Pgam1","Hk2","Pgk1","Eno1","Aldoa","Ldha"]},
 "reasoning":"Paper reports no counts; compare named myeloid genes against the immune stratum."}},
"discrepancies":[{"item":"cell-type annotation","paper":"Seurat clusters (tumor 1-7, TAM, T cells)","data":"not deposited","disposition":"declared_deviation"}],
"executions":execs,
"enrichment":[{"execution":"ex_vs_sed_tumor","ora":False,"gsea":True,"ranking_metric":"stat","reasoning":"paper: Hallmark GSEA in tumor cells (Fig 4E)"},
 {"execution":"ex_vs_sed_all","ora":False,"gsea":True,"ranking_metric":"stat","reasoning":"whole-tumor Hallmark GSEA"}]}]}
json.dump(spec,open(rd+"/case_spec.json","w"),indent=1)
