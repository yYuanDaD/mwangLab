import json, os
R = "test/experiments/next_batch_run_20261201/runs_claude/PMID37988600"
PAPER = "E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC11031218.paper.md"
RES = "52 55 57 59 63 64 68 69 70 71 74".split()
LRE = "51 53 54 56 60 65 73".split()
resp_map = {**{s: "RES" for s in RES}, **{s: "LRE" for s in LRE}}
excl = json.loads('{"GSM4913974": "subject 50", "GSM4913982": "subject 58", "GSM4913985": "subject 61", "GSM4913986": "subject 62", "GSM4913990": "subject 66", "GSM4913991": "subject 67", "GSM4913996": "subject 72", "GSM4913999": "subject 50", "GSM4914007": "subject 58", "GSM4914010": "subject 62", "GSM4914014": "subject 66", "GSM4914019": "subject 72"}')
excl = {k: "excluded by paper S1.2.p1 (" + v + ")" for k, v in excl.items()}

PAPER_THR = {"metric": "pvalue", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": None, "inclusive": True, "source_locator": "S2.2.p1"}
APPLIED = {"metric": "pvalue", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": None, "inclusive": True}
AUDIT = {"metric": "padj", "cutoff": 0.05, "effect_cutoff": None}

planned_contrasts = [
    "RES: w10 vs w0 (S2.2.p1; paper ~1600 DEGs, P<=.05)",
    "LRE: w10 vs w0 (S2.2.p1; paper ~1600 DEGs, P<=.05; 248 shared with RES)",
    "RES vs LRE at w0 (S2.3.p1; paper 970 DEGs)",
    "RES vs LRE at w10 (S2.3.p3; paper 1312 DEGs)"]

def case(acc, matrix, mtype, rec_method, align, transform, method, thr_block, ex, prep, extra_disc, study_caveats, paper_counts, paper_genes, genes_org="Human"):
    return {
        "case_id": acc, "accession": acc,
        "inputs": {"paper": [PAPER], "metadata": f"{acc}/{acc}_metadata.csv", "matrix": matrix, "raw_tar": False, "prep_scripts": [prep]},
        "gates": {
            "paper_reconstruction": {"final": {
                "accessions": ["GSE161749", "GSE161750", "GSE244359"],
                "primary_estimand": "Within-person effect of 8 weeks supervised endurance training (w0 vs w10) on vastus lateralis expression/methylation, separately in high responders (RES, n=11) and low responders (LRE, n=7) of insulin sensitivity; plus RES vs LRE at w0 and w10.",
                "planned_contrasts": planned_contrasts,
                "paper_threshold": PAPER_THR,
                "paper_method": "limma t test (S1.6.p1); SST-RMA gene-level from TAC (S1.2.p1); EPIC processed with meffil/ChAMP (S1.3.p1)",
                "inclusion": "18 of 25 study-2 participants (subjects 50,58,61,62,66,67,72 excluded; S1.2.p1)",
                "factors": ["time (w0,w10)", "responder group (RES,LRE)", "subject"],
            }, "reasoning": "Abstract/S2.1.p1/S2.2.p1/S2.3: DEGs per group for training, and group differences at each time. Pairing not stated; the same subjects are measured twice so the subject is treated as a blocking unit.", "locator": "S2.2.p1", "confidence": "medium"},
            "ownership": {"final": {"owned": True, "checks": ["DA.p1 names GSE161749, GSE161750, GSE244359", "subject set after the paper's exclusions equals 18 subjects x 2 time points", acc_own[acc]]},
                          "reasoning": acc_own[acc], "confidence": "high"},
            "alignment": align,
            "matrix": {"matrix_type": mtype, "recommended_method": rec_method, "reasoning": mtx_reason[acc], "confidence": "high"},
            "design": {
                "factors": ["time", "resp"], "references": {"time": "w0", "resp": "LRE"}, "subject": "subject", "organism": "Human",
                "planned": ["time_w10_vs_w0"],
                "final": {"analysis_type": "paired longitudinal within group, plus cross-sectional group comparison at each time",
                          "design_column": "time", "control": "w0", "treatment": "w10",
                          "contrasts": [
                              {"name": "RES_w10_vs_w0", "control": "w0", "treatment": "w10", "role": "primary"},
                              {"name": "LRE_w10_vs_w0", "control": "w0", "treatment": "w10", "role": "primary"},
                              {"name": "w0_RES_vs_LRE", "control": "LRE", "treatment": "RES", "role": "secondary"},
                              {"name": "w10_RES_vs_LRE", "control": "LRE", "treatment": "RES", "role": "secondary"}]},
                "reasoning": "Four paper-defined comparisons, each in its own subset (stratified by resp or time); training effects use subject blocking; group comparisons at fixed time are between-subject.", "confidence": "medium"},
            "covariance": {"final": {"status": "required", "blocking_terms": ["subject"], "covariates": [{"name": "subject", "disposition": "blocking term for the paired w0/w10 contrasts"}]},
                           "reasoning": "Same 18 individuals biopsied before and after training: paired design. Sex not added: paper reports no transcriptome/methylome separation by sex (S2.1.p1).", "confidence": "medium"},
            "method": {"final": method, "transform": transform, "reasoning": mtd_reason[acc], "confidence": "high"},
            "threshold": thr_block,
            "study": {"final": {"route": "paper_aligned" if acc == "GSE161750" else "exploratory", "caveats": study_caveats},
                      "paper_counts": paper_counts, "paper_genes": paper_genes,
                      "reasoning": "See caveats."},
        },
        "discrepancies": extra_disc,
        "executions": ex,
        "enrichment": [],
    }

acc_own = {
    "GSE161750": "GSE161750 holds 48 Clariom S arrays for subjects 50-74, baseline/post training; responder labels are not in this series and come from GSE244359 (same subjects, group field).",
    "GSE244359": "36 EPIC arrays = 18 subjects x (w0,w10) with gender/group fields; matches paper's 18 participants and 7 LRE/11 RES.",
}
mtx_reason = {
    "GSE161750": "Sample tables in the SOFT carry SST-RMA log2 gene-level values (range ~2-14); GEO data_processing: TAC SST-RMA. No supplementary processed matrix, so one was built from the SOFT tables (prep script).",
    "GSE244359": "Sample tables carry EPIC beta values in [0,1] (ChAMP). Beta to M-value, then limma.",
}
mtd_reason = {
    "GSE161750": "Paper: limma t test. Log-scale array -> limma moderated t with subject blocking for paired contrasts.",
    "GSE244359": "Paper: limma on methylation; beta->M then limma with subject blocking.",
}

def mk_align(acc):
    base = {"key_column": None, "recode": {}, "exclude_samples": {}, "aliases": {}}
    if acc == "GSE161750":
        base["patterns"] = {"time": ["title", r"^Muscle_(Baseline|Post_Training)"],
                            "subject": ["source_name_ch1", r"subject (\d+)$"],
                            "resp": ["source_name_ch1", r"subject (\d+)$"]}
        base["recode"] = {"time": {"Baseline": "w0", "Post_Training": "w10"}, "resp": resp_map}
        base["exclude_samples"] = excl
        base["reasoning"] = "Matrix columns are GSM ids = metadata index. time from title; subject from source_name; responder group assigned per subject from GSE244359 characteristics (group). Subjects excluded by the paper removed (S1.2.p1)."
    else:
        base["patterns"] = {"time": ["title", r"^Muscle_(Baseline|Post_Training)"],
                            "subject": ["source_name_ch1", r"subject (\d+)$"],
                            "resp": ["characteristics_ch1.3.group", r"^(RES|LRE)$"]}
        base["recode"] = {"time": {"Baseline": "w0", "Post_Training": "w10"}}
        base["reasoning"] = "Matrix columns are GSM ids = metadata index. The timepoint field is inconsistent (T1/T4/w0/w10), so time comes from the title."
    return base

def lim(name, subset, dcol, ctl, trt, cov, role="primary"):
    a = {"design_column": dcol, "control_group": ctl, "treatment_group": trt}
    if cov: a["covariate_columns"] = "subject"
    return {"name": name, "tool": "tools.limma_tools:run_limma_analysis", "args": a, "subset": subset, "role": role,
            "reasoning": f"{name}: limma on the {subset} subset" + (" with subject blocking" if cov else "")}

def execs(acc):
    return [lim("RES_w10_vs_w0", {"resp": ["RES"]}, "time", "w0", "w10", True),
            lim("LRE_w10_vs_w0", {"resp": ["LRE"]}, "time", "w0", "w10", True),
            lim("w0_RES_vs_LRE", {"time": ["w0"]}, "resp", "LRE", "RES", False, "secondary"),
            lim("w10_RES_vs_LRE", {"time": ["w10"]}, "resp", "LRE", "RES", False, "secondary")]

spec = {"run_dir": R, "request": "Analyze GSE161750 and GSE244359 for PMID 37988600 (Skeletal Muscle Gene Expression Signatures of Obese High and Low Responders to Endurance Exercise Training): how exercise affects gene expression as the paper intends.",
        "decision_maker": "Claude Sonnet 5.5 session", "platform": "claude-code", "data_root": "data", "cases": []}

pc = {"RES_w10_vs_w0": 1600, "LRE_w10_vs_w0": 1600, "w0_RES_vs_LRE": 970, "w10_RES_vs_LRE": 1312}
pg = {"RES_w10_vs_w0": ["CS", "CPT2", "SLC25A5", "COL4A1", "COL6A3"], "LRE_w10_vs_w0": ["COL4A1", "COL6A3"],
      "w0_RES_vs_LRE": ["POLA2", "POLD3", "POLE2", "STK40", "ZCWPW2", "FOXRED1"], "w10_RES_vs_LRE": ["COL1A1", "ITGA5", "LAMA3", "REEP6"]}

c1 = case("GSE161750", "E:/agent/mwangLab_pdf/" + R + "/prep/GSE161750_gene_mean_log2.csv", "log2 SST-RMA gene-level microarray (log-scale)", "limma",
          mk_align("GSE161750"), None,
          {"method": "limma moderated t (inmoose)", "formula": "~ time + subject (training) ; ~ resp (group comparisons)", "paper_route": {"method": "limma t test", "status": "reproduced"}},
          {"final": {"paper_threshold": PAPER_THR, "threshold_source": "paper", "applied_threshold": APPLIED, "audit_threshold": AUDIT}, "reasoning": "S2.2.p1: DEGs at P <= .05, no fold-change cutoff stated; audit at BH padj<0.05."},
          execs("GSE161750"), R + "/prep_matrices.py",
          [{"item": "Biopsy state", "paper": "resting biopsies 60 min after OGTT (S1.2.p1)", "data": "GEO treatment protocol: muscle biopsies taken one hour after a 30 min training bout; sample names B_AC/T_AC (acute)", "disposition": "executable_without_change; recorded as caveat (GSE161749 may hold resting biopsies)"},
           {"item": "Matrix source", "paper": "TAC SST-RMA gene-level", "data": "no processed matrix file; matrix rebuilt from SOFT sample tables, transcript clusters mapped to symbols from platform RefSeq text, multiple clusters per symbol averaged, unmapped dropped", "disposition": "declared_deviation (minor)"},
           {"item": "Responder labels", "paper": "RES/LRE", "data": "absent in GSE161750; taken from GSE244359 by subject id", "disposition": "executable_without_change"}],
          ["GEO says biopsies were taken after an acute exercise bout (B_AC, T_AC) while the paper describes resting biopsies; contrasts are therefore training effect on the post-acute-bout state. Pairing in the paper is unstated; the subject-blocked model may give different counts from an unpaired t test. Probe->gene collapse by mean and dropped unmapped clusters."],
          pc, pg)
c2 = case("GSE244359", "E:/agent/mwangLab_pdf/" + R + "/prep/GSE244359_beta.csv", "methylation beta values (EPIC)", "limma on M-values",
          mk_align("GSE244359"), "beta_to_m",
          {"method": "limma moderated t on M-values (inmoose)", "formula": "~ time + subject (training) ; ~ resp (group comparisons)", "paper_route": {"method": "limma t test (ChAMP)", "status": "reproduced_approximately"}},
          {"final": {"paper_threshold": {"metric": None, "cutoff": None, "effect_cutoff": None, "source_locator": "S1.6.p1", "note": "no methylation DMP threshold or count stated"}, "threshold_source": "workflow_default", "applied_threshold": {"metric": "padj", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": None}}, "reasoning": "Paper gives no methylation threshold or count; workflow default BH padj<0.05."},
          execs("GSE244359"), R + "/prep_matrices.py",
          [{"item": "Methylation counts", "paper": "no DMP counts reported", "data": "n/a", "disposition": "exploratory"}],
          ["Paper reports no methylation DMP counts or threshold; results are exploratory with default threshold."], {}, {})
spec["cases"] = [c1, c2]
json.dump(spec, open(R + "/case_spec.json", "w"), indent=1)
print("ok")



