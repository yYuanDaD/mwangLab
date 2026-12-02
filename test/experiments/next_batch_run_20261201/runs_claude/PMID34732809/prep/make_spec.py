import json
tiss=["EDL","SOL","HRT"]
contr=[("T","C","paper","secondary"),("TW","C","paper","secondary"),("TW","T","wbv","primary"),("CW","C","wbv","primary")]
thr={"metric":"padj","cutoff":0.01,"effect_metric":"log2FoldChange","effect_cutoff":None,"inclusive":False}
planned=[]; ex=[]; contrasts=[]
for t in tiss:
    for tr,ct,kind,role in contr:
        nm=f"grp_{tr}_vs_{ct}_tissue-{t}"
        planned.append(nm)
        en=f"{t}_{tr}_vs_{ct}"
        contrasts.append({"name":en,"control":ct,"treatment":tr,"role":role})
        ex.append({"name":en,"tool":"tools.limma_tools:run_limma_analysis",
          "args":{"design_column":"grp","control_group":ct,"treatment_group":tr},
          "subset":{"tis":[t]},"role":role,
          "reasoning":("Paper-planned contrast (S2.10.2.p1: T and T+WBV each compared with C per tissue)" if kind=="paper" else "Direct WBV (exercise-like training) effect: the contrast that isolates training; paper discusses it (S3.1.4.p2, S6.p1) but only reports it indirectly via T vs C / T+WBV vs C")+f"; separate limma fit per tissue ({t})."})
spec={"run_dir":"test/experiments/next_batch_run_20261201/runs_claude/PMID34732809",
"request":"Analyze GSE121972 for PMID 34732809 (Effects of whole-body vibration training in a cachectic C26 mouse model.): how exercise affects gene expression as the paper intends.",
"decision_maker":"Claude Sonnet 5.5 session","platform":"claude-code","data_root":"E:/agent/mwangLab_pdf/data",
"cases":[{"case_id":"GSE121972","accession":"GSE121972",
"inputs":{"paper":["E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC8566567.paper.md"],
 "metadata":"GSE121972/GSE121972_metadata.csv",
 "matrix":"E:/agent/mwangLab_pdf/test/experiments/next_batch_run_20261201/runs_claude/PMID34732809/prep/GSE121972_rma_genes.csv",
 "raw_tar":False,
 "prep_scripts":["test/experiments/next_batch_run_20261201/runs_claude/PMID34732809/prep/build_matrix.py","test/experiments/next_batch_run_20261201/runs_claude/PMID34732809/prep/collapse_genes.py"]},
"gates":{
"paper_reconstruction":{"final":{"accessions":["GSE121972"],
 "primary_estimand":"Effect of daily whole-body vibration training (WBV, 45 Hz, 1 g, 15 min, 19 days) on muscle/heart transcriptome in C26 tumour-bearing mice (T+WBV vs T) and healthy controls (C+WBV vs C); paper reports T and T+WBV each vs C per tissue (EDL, SOL, heart).",
 "planned_contrasts":["T vs C per tissue (S2.10.2.p1)","T+WBV vs C per tissue (S2.10.2.p1)"],
 "factors":{"tumour":["no","yes"],"wbv":["no","yes"],"tissue":["EDL","SOL","heart"]},
 "inclusion":"all 58 arrays (24 mice; heart 3/group, EDL/SOL 5-6/group)",
 "paper_threshold":{"metric":"FDR","cutoff":0.01,"effect_metric":None,"effect_cutoff":None,"source_locator":"S2.10.2.p1"},
 "paper_method":"limma moderated t on RMA (custom CDF v22), BH FDR",
 "paper_results":"Fig 7 Venn diagrams of q<0.01 genes; counts not in text"},
 "reasoning":"S2.10.2.p1: limma, T and T+WBV vs C per tissue, adjusted p<0.01; no fold-change rule. S2.2.p1/S2.1.p1 design. Counts only in Fig 7 (not in text).","locator":"S2.10.2.p1","confidence":"high"},
"ownership":{"final":{"owned":True},"reasoning":"S2.10.2.p1 names GSE121972; metadata: 24 male mice, C/C+WBV/T/T+WBV, EDL/SOL/heart, GeneChip Mouse Gene 1.1 ST matches S2.10.1.p1.","confidence":"high"},
"alignment":{"key_column":None,
 "aliases":{"tumour":"characteristics_ch1.4.tumor bearing (yes/no)","wbv":"characteristics_ch1.5.whole-body vibration training (wbv) (yes/no)","tis":"characteristics_ch1.2.tissue","grp":"characteristics_ch1.3.combined treatment group"},
 "recode":{"tis":{"m. extensor digitorum longus (EDL)":"EDL","m. soleus (SOL)":"SOL","heart (HRT)":"HRT"},
           "grp":{"Control":"C","Control + WBV":"CW","Tumour bearing":"T","Tumour bearing + WBV":"TW"}},
 "combine":{},"patterns":{},"exclude_samples":{},
 "reasoning":"Matrix columns are GSM accessions equal to the metadata index (matrix built from per-sample VALUE tables in the family SOFT, exact ID)."},
"matrix":{"matrix_type":"log-transformed expression","recommended_method":"limma",
 "reasoning":"RMA (oligo) log2 intensities per data_processing; values ~3-14; gene-level matrix made by averaging transcript clusters sharing a symbol (prep scripts)."},
"design":{"factors":["grp"],"references":{"grp":"C"},"strata":["tis"],"organism":"Mouse","planned":planned,
 "final":{"analysis_type":"multi-group","design_column":"grp","contrasts":contrasts},
 "reasoning":"Four groups per tissue; tissues are analysed separately (paper per-tissue fits). Paper contrasts T vs C and T+WBV vs C kept; direct WBV contrasts (T+WBV vs T, C+WBV vs C) added as the actual exercise effect.",
 "candidates":[{"value":"tumour x wbv factorial with interaction","reason_rejected":"paper compares groups to C, not an interaction model; n small"}]},
"covariance":{"final":{"status":"not_required","blocking_terms":[],"covariates":[]},"reasoning":"Independent animals within each tissue; each mouse contributes one array per tissue and tissues are fitted separately. No batch information deposited."},
"method":{"final":{"method":"limma","formula":"~ grp (per tissue)","deviations":["Deposited matrix: oligo RMA on Gene 1.1 ST transcript clusters averaged to symbols; paper: AffyPLM RMA with custom CDF v22 (Entrez genes). Pairwise two-arm limma per contrast instead of one 4-group fit (variance pooled within each pair)."]},
 "reasoning":"S2.10.2.p1 limma on RMA data; limma as-is on log2 data."},
"threshold":{"final":{"paper_threshold":thr,"threshold_source":"paper","applied_threshold":thr},"reasoning":"S2.10.2.p1: BH-adjusted p < 0.01; no fold-change cutoff."},
"study":{"final":{"route":"paper_aligned"},"paper_counts":{},"paper_genes":{},"reasoning":"Paper reports counts only in Fig 7; no gene lists in text. Direct WBV contrasts are exploratory additions."}},
"discrepancies":[{"item":"preprocessing","paper":"AffyPLM RMA, custom CDF v22 (22,135 genes)","data":"GEO oligo RMA on transcript clusters; 22,349 symbols after averaging","disposition":"executable_with_deviation"}],
"executions":ex,
"enrichment":[]}]}
json.dump(spec,open("test/experiments/next_batch_run_20261201/runs_claude/PMID34732809/case_spec.json","w"),indent=1)


