import pandas as pd, json, sys
run=sys.argv[1]
m=pd.read_csv(run+'/prep/GSE232700_merged_counts_raw.csv',index_col=0)
m=m.dropna()
m=m.astype(int)
m.to_csv(run+'/prep/GSE232700_complete_counts.csv')
print(m.shape)
cmp=[ # name, sex, ctrl, trt, paper count
 ("acute_base","TP1_Pre","TP1_PWO",None),
 ("train_rest","TP1_Pre","TP2_Pre",{"M":39,"F":12}),
 ("acute_trained","TP2_Pre","TP2_PWO",None),
 ("train_postacute","TP1_PWO","TP2_PWO",{"M":7,"F":32}),
]
execs=[];planned=[];pc={};contr=[]
for sex in ("M","F"):
    for n,c,t,p in cmp:
        nm=f"{n}_{sex}"
        planned.append(f"grp_{t}_vs_{c}_sex-{sex}")
        contr.append({"name":nm,"control":c,"treatment":t,"role":"primary"})
        execs.append({"name":"deseq2_"+nm,"tool":"tools.deseq2_tools:run_deseq2_analysis",
          "args":{"design_column":"grp","control_group":c,"treatment_group":t,"covariate_columns":"subject","alpha":0.05},"subset":{"sex":[sex]},
          "role":"primary","reasoning":f"paired (subject-blocked) {t} vs {c} within sex {sex}"})
        if p: pc["deseq2_"+nm]=p[sex]
for sex in ("M","F"):
    for n,c,t,p in cmp:
        nm=f"{n}_{sex}"
        execs.append({"name":"edger_"+nm,"tool":"tools.edger_tools:run_edger_analysis",
          "args":{"design_column":"grp","control_group":c,"treatment_group":t},"subset":{"sex":[sex]},
          "role":"sensitivity","reasoning":"paper's edgeR route, unpaired (tool has no blocking term); sensitivity to the paired model"})
        if p: pc["edger_"+nm]=p[sex]
CAV=["Counts reconstructed from deposited comparison tables; 421 of 574 miRNAs kept","n=5 per sex, exploratory","no non-training control; training effect is pre/post only","paper DE counts only given for the chronic comparisons"]
thr={"metric":"pvalue","cutoff":0.05,"effect_metric":"log2FoldChange","effect_cutoff":None,"inclusive":True}
spec={"run_dir":run,"request":"Analyze GSE232700 for PMID 38697940: how exercise affects gene expression as the paper intends.",
"decision_maker":"Claude Sonnet 5.5 session","platform":"claude-code","data_root":"E:/agent/mwangLab_pdf/data",
"cases":[{"case_id":"GSE232700","accession":"GSE232700",
"inputs":{"paper":["E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC11065700.paper.md"],
 "metadata":"GSE232700/GSE232700_metadata.csv","matrix":run+"/prep/GSE232700_complete_counts.csv","raw_tar":False,"prep_scripts":[run+"/prep/build_matrix.py",run+"/prep/make_spec.py"]},
"gates":{
"paper_reconstruction":{"final":{"accessions":["GSE232700"],
 "primary_estimand":"Within-sex change in plasma EV miRNA after 12 wk concurrent training (rest TP2 vs TP1) and after an acute resistance bout (PWO vs Pre, at baseline and after training); 8 within-sex comparisons, paired subjects n=5 men, 5 women",
 "planned_contrasts":["M/F TP1_PWO vs TP1_Pre (S2.5.p1)","M/F TP2_Pre vs TP1_Pre (rest, chronic; paper M 31 down+8 up=39, F 7+5=12; S4.3.p1)","M/F TP2_PWO vs TP2_Pre","M/F TP2_PWO vs TP1_PWO (M 7, F 32; S4.3.p1)"],
 "paper_threshold":{"metric":"pvalue","cutoff":0.05,"effect_metric":None,"effect_cutoff":None,"source_locator":"FIG4 (p <= 0.05 for volcano plots)"},
 "paper_method":"edgeR per comparison within sex (S2.5.p1)","repeated_measure_unit":"subject (same 5+5 subjects at four time points)","paper_input":"Qiagen GeneGlobe miRNA counts, miRBase v22"},
 "reasoning":"S2.5.p1 lists the 8 within-sex comparisons; FIG4 legend: edgeR, N=5, significance p<=0.05 (raw p, no FC cutoff); counts of DE miRNAs given in S4.3.p1 only for the 4 chronic comparisons.","confidence":"medium","locator":"S2.5.p1"},
"ownership":{"final":{"owned":True},"reasoning":"DA.p1 and S2.5.p1 name GSE232700; 40 GSMs = 10 subjects x 4 time points matching 5 men + 5 women x 4 timepoints."},
"alignment":{"key_column":"description","normalize_keys":True,
 "patterns":{"subject":["description","^([MF]\\d+)-TP"],"sex":["description","^([MF])\\d+-TP"],"time":["description","-(TP\\d)-"],"acute":["description","-(Pre|PWO)$"]},
 "combine":{"grp":["time","acute"]},"recode":{},"aliases":{},"exclude_samples":{},
 "matrix_column_pattern":None,
 "reasoning":"Matrix columns are e.g. M52.TP1.Pre (counts embedded in the deposited per-comparison edgeR tables, identical across files); metadata description is M52-TP1-Pre, equal under normalize_keys. subject/sex/time/acute derived from it; grp=time_acute."},
"matrix":{"matrix_type":"raw counts","recommended_method":"DESeq2",
 "reasoning":"Integer Qiagen GeneGlobe miRNA counts taken from the deposited edgeR comparison tables (the series has no single merged matrix). Each table keeps only miRNAs passing its own filter; the 421 miRNAs present in all 8 tables are kept."},
"design":{"factors":["grp"],"references":{"grp":"TP1_Pre"},"subject":"subject","organism":"Human","planned":planned,"strata":["sex"],
 "final":{"analysis_type":"paired within-sex multi-timepoint","design_column":"grp","control":"TP1_Pre","treatment":"TP2_Pre","contrasts":contr},
 "reasoning":"Each sex is analysed separately as in the paper; four planned comparisons per sex, each between two conditions of the same 5 subjects; no non-training control (S4.4.p1), so effects are within-person pre/post. Sex comparison itself not planned (paper's contrasts are within-sex)."},
"covariance":{"final":{"status":"required","blocking_terms":["subject"],"covariates":[]},
 "confounding_candidates":["subject"],"reasoning":"Same subjects at every time point; subject is a blocking term (paired). Paper's edgeR tool-level pairing is not stated."},
"method":{"final":{"method":"DESeq2 (pydeseq2 Wald) ~ subject + grp, per sex and comparison","formula":"~ subject + grp",
 "paper_route":{"method":"edgeR","status":"available_as_sensitivity","reason":"edgeR tool has no blocking term; run unpaired as sensitivity"},
 "deviations":["paired subject-blocked DESeq2 instead of edgeR; 421 miRNAs complete across files instead of per-comparison filtered sets"]},"transform":None,
 "reasoning":"Paired design requires blocking; paper edgeR details (pairing, filtering) not given. Both run."},
"threshold":{"final":{"paper_threshold":thr,"threshold_source":"paper_on_deviation_route","applied_threshold":thr,
 "audit_threshold":{"metric":"padj","cutoff":0.05,"effect_cutoff":None},"deviation_note":"Paper rule: raw p<=0.05, no FC cutoff (FIG4). Applied unchanged on the DESeq2 route; padj<0.05 as audit."},
 "reasoning":"FIG4 legend: p <= 0.05 significant, no FC cutoff."},
"study":{"final":{"route":"declared_deviation","caveats":CAV},"paper_counts":pc,"paper_genes":{},"reasoning":"Paired route differs from the paper edgeR; edgeR also run."}},
"discrepancies":[{"item":"Matrix","paper":"edgeR on miRNA counts per comparison","data":"No merged matrix; counts embedded in 8 per-comparison tables with different feature filters","disposition":"declared_deviation"}],
"executions":execs,"enrichment":[]}]}
json.dump(spec,open(run+'/case_spec.json','w'),indent=1)


