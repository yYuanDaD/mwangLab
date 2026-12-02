"""Write case_spec.json for PMID27117806 / GSE74469 (two cases on one series)."""
import json
from pathlib import Path

import pandas as pd

RUN = "test/experiments/next_batch_run_20261201/runs_claude/PMID27117806"
PAPER = "E:/agent/mwangLab/test/experiments/paper_screen_20261124/multi_a/papers/PMC4848719.paper.md"
MATRIX = f"E:/agent/mwangLab_pdf/{RUN}/prep/GSE74469_rma_human_median7_by_mirna.csv"
META = "GSE74469/GSE74469_metadata.csv"
meta = pd.read_csv("E:/agent/mwangLab_pdf/data/GSE74469/GSE74469_metadata.csv", index_col=0)
post_ids = list(meta.index[meta["characteristics_ch1.5.time"] == "Post"])

FDR10 = {"metric": "padj", "cutoff": 0.10, "effect_metric": "log2FoldChange", "effect_cutoff": None, "inclusive": False}
PAPER_THR = {"metric": "FDR", "cutoff": 0.10, "effect_metric": None, "effect_cutoff": None,
             "source_locator": "S2.5.p7"}
AUDIT = {"metric": "padj", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": None}

paper_recon = {
    "final": {
        "accessions": ["GSE74469"],
        "primary_estimand": ("Within-subject change in vastus lateralis miRNA expression after 21 days of "
                             "normoxic horizontal bedrest (NBR Post D21 vs Pre D-6), i.e. the effect of "
                             "mechanical unloading/physical inactivity (the inverse of exercise loading)."),
        "planned_contrasts": [
            "NBR Post vs Pre, paired by subject (S3.p4; paper: 43 probe sets, 16 up / 27 down at FDR<10%; 19 mature: 16 up, 3 down, Tables 1-2)",
            "Pre-intervention biopsies over time, ~0 + Time + Subject: T2-T1, T3-T2, T3-T1 (S3.p3; paper: 78 probe sets over time, 35/36 T2 vs T1, 57 T3 vs T1)",
        ],
        "not_analyzed_by_paper": "HBR and HAMB pre/post were collected but not analysed because of baseline drift and a skewed intervention order (S3.p3, S4.p2).",
        "factors": {"condition": ["NBR", "HBR", "HAMB"], "time": ["Pre (D-6)", "Post (D21)"],
                    "intervention order": ["First", "Second", "Third"], "subject": "13 men"},
        "inclusion": ("72 samples from 13 subjects; 2 failed spike-in QC and 6 outliers excluded, plus their pair "
                      "partners in paired analyses; 9+9 NBR, 9+9+9 time course (S2.5.p1, S2.5.p4, S2.5.p6). The excluded "
                      "sample IDs are not named."),
        "features": "probe sets annotated as human (mature + pre-miRNA, 4603) with median log2 expression > 7 (253 probe sets) (S3.p1, S3.p3, S3.p4)",
        "normalization": "RMA in Affymetrix Expression Console 1.4.1 (S2.5.p5)",
        "paper_method": "limma, subject as factor (pre vs post); ~0 + Time + Subject for the time course; BH (S2.5.p7, S3.p3, S3.p4)",
        "paper_threshold": PAPER_THR,
        "paper_results": "NBR: 43 probe sets (16 up, 27 down); time: 78 probe sets",
    },
    "reasoning": ("Paper S2.2-S2.5 and S3.p3-p4 define the design; S3.p4 is the primary bedrest analysis. Bedrest is an "
                  "unloading / physical inactivity intervention, i.e. the reverse arm of the exercise question; "
                  "HAMB (ambulatory with 2x30 min low-intensity exercise daily, S2.3.p3) is the activity-preserving condition."),
    "confidence": "high", "locator": "S3.p4",
}
ownership = {"final": {"owned": True, "checks": [
    "S2.5.p7 names GSE74469", "GEO contact Eric Rullman = first author",
    "68 GSMs, vastus lateralis, male, condition/subject/intervention_number/time fields match S2.2-S2.4",
    "no series matrix deposited; per-sample RMA log2 VALUE tables in GSE74469_family.soft.gz pivoted by prep_matrix.py"]},
    "reasoning": "Accession is the paper's own deposit; values are the submitter's RMA output.", "confidence": "high"}
alignment_common = {
    "key_column": None,
    "patterns": {"subject": ["title", r"^(S\d+)_"],
                 "cond": ["title", r"\((NBR|HBR|HAMB)\)$"]},
    "aliases": {"time": "characteristics_ch1.5.time", "order": "characteristics_ch1.4.intervention_number"},
    "recode": {"order": {"First": "T1", "Second": "T2", "Third": "T3"}},
}
matrix_gate = {"matrix_type": "log2 RMA microarray intensities (ncRNA array, Affymetrix miRNA 4.1, GPL19117)",
               "recommended_method": "limma",
               "final": {"source": "GSM VALUE tables in family SOFT", "paper_input": "RMA log2 (S2.5.p5)"},
               "reasoning": "Values 0.4-15, non-integer; data_processing: RMA in Expression Console 1.4.1; paper used the same RMA output with limma.",
               "confidence": "high"}
threshold_gate = {"final": {"paper_threshold": PAPER_THR, "threshold_source": "paper",
                            "applied_threshold": FDR10, "audit_threshold": AUDIT},
                  "reasoning": "S2.5.p7: BH FDR < 10% deemed significant; no fold-change cutoff. Audit: padj < 0.05.",
                  "confidence": "high"}
limma_method = {"final": {"method": "limma (moderated t, empirical Bayes; inmoose)", "formula": "~ time + subject",
                          "paper_route": {"method": "limma, subject as factor", "status": "reproduced"},
                          "deviations": ["sample set: GEO has 12 NBR pairs, paper used 9 (outliers not identified); all 12 used",
                                         "feature filter computed on the 68 deposited samples (paper: its QC-passed set); 252 vs paper 253 probe sets"]},
                "transform": None, "reasoning": "Log-scale RMA input -> limma, as in the paper (S2.5.p7, S3.p4).",
                "confidence": "high"}

case_bedrest = {
    "case_id": "GSE74469_bedrest", "accession": "GSE74469",
    "inputs": {"paper": [PAPER], "metadata": META, "matrix": MATRIX, "raw_tar": False,
               "prep_scripts": [f"{RUN}/prep_matrix.py"]},
    "gates": {
        "paper_reconstruction": paper_recon, "ownership": ownership,
        "alignment": {**alignment_common, "exclude_samples": {},
                      "reasoning": "Matrix columns are GSM ids = metadata index (exact). subject and condition parsed from title; time from characteristics."},
        "matrix": matrix_gate,
        "design": {"factors": ["time"], "references": {"time": "Pre"}, "subject": "subject", "organism": "Human",
                   "strata": ["cond"],
                   "planned": ["time_Post_vs_Pre_cond-NBR"],
                   "final": {"estimand_type": "causal", "analysis_type": "paired two-group within condition stratum",
                             "design_column": "time", "control": "Pre", "treatment": "Post",
                             "contrasts": [
                                 {"name": "time_Post_vs_Pre_cond-NBR", "control": "Pre", "treatment": "Post", "role": "primary"},
                                 {"name": "time_Post_vs_Pre_cond-HBR", "control": "Pre", "treatment": "Post", "role": "exploratory"},
                                 {"name": "time_Post_vs_Pre_cond-HAMB", "control": "Pre", "treatment": "Post", "role": "exploratory"}]},
                   "candidates": [{"value": "pooled bedrest (NBR+HBR) vs HAMB interaction model",
                                   "reason_rejected": "paper declined it: baseline drift and order skew (10/13 did NBR before HBR) (S3.p3, S4.p2)"}],
                   "reasoning": ("Primary = NBR Post vs Pre within subject (S3.p4). HBR and HAMB pre/post are run separately as "
                                 "exploratory only; the paper did not analyse them. Each condition is a separate campaign so condition "
                                 "is a stratum, never crossed."),
                   "confidence": "high"},
        "covariance": {"final": {"status": "required", "blocking_terms": ["subject"], "covariates": []},
                       "confounding_candidates": ["order"],
                       "reasoning": ("Repeated biopsies in the same men -> subject as a fixed blocking factor, as the paper did (S3.p4). "
                                     "Intervention order is constant within a pre/post pair so it cannot confound the within-pair contrast."),
                       "confidence": "high"},
        "method": limma_method,
        "threshold": threshold_gate,
        "study": {"final": {"route": "declared_deviation",
                            "caveats": ["NBR sample set is 12 pairs vs paper's 9; the paper's 6 excluded outliers are not identified in GEO",
                                        "HBR and HAMB contrasts are exploratory; the paper did not analyse them",
                                        "paper counts 43 probe sets incl. pre-miRNAs; Tables 1-2 list the 19 mature ones"]},
                  "paper_counts": {"NBR_post_vs_pre": 43},
                  "paper_genes": {"NBR_post_vs_pre": [
                      "hsa-miR-128-3p", "hsa-miR-25-3p", "hsa-miR-199a-3p", "hsa-miR-199b-3p", "hsa-miR-15b-5p",
                      "hsa-miR-92a-3p", "hsa-miR-19b-3p", "hsa-miR-628-3p", "hsa-let-7i-5p", "hsa-miR-16-5p",
                      "hsa-let-7g-5p", "hsa-let-7d-5p", "hsa-let-7a-5p", "hsa-miR-125b-5p", "hsa-let-7c-5p",
                      "hsa-let-7b-5p", "hsa-miR-1227-5p", "hsa-miR-133a-5p", "hsa-miR-1207-5p"]},
                  "reasoning": "Paper's analysis reproduced on the deposited sample set; sample-set difference is a declared deviation.",
                  "confidence": "medium"},
    },
    "discrepancies": [
        {"item": "NBR sample set", "paper": "9 pairs after excluding 8 failed/outlier arrays and partners (S2.5.p6, S3.p4)",
         "data": "GEO deposits 12 NBR pairs (68 GSMs total, not 64); excluded IDs not named", "disposition": "declared_deviation"},
        {"item": "feature filter wording", "paper": "S3.p4 says 'median expression <log2 7' but S3.p1/S3.p3 say >7 (253 probe sets)",
         "data": "applied median > 7 -> 252 probe sets", "disposition": "executable_without_change"},
    ],
    "executions": [
        {"name": "NBR_post_vs_pre", "tool": "tools.limma_tools:run_limma_analysis",
         "args": {"design_column": "time", "control_group": "Pre", "treatment_group": "Post", "covariate_columns": "subject"},
         "subset": {"cond": ["NBR"]},
         "complete_pairs": {"subject": "subject", "condition": "time", "levels": ["Pre", "Post"]},
         "role": "primary", "reasoning": "S3.p4 limma pre vs post with subject factor."},
        {"name": "HBR_post_vs_pre", "tool": "tools.limma_tools:run_limma_analysis",
         "args": {"design_column": "time", "control_group": "Pre", "treatment_group": "Post", "covariate_columns": "subject"},
         "subset": {"cond": ["HBR"]},
         "complete_pairs": {"subject": "subject", "condition": "time", "levels": ["Pre", "Post"]},
         "role": "exploratory", "reasoning": "Not analysed in paper; same paired model."},
        {"name": "HAMB_post_vs_pre", "tool": "tools.limma_tools:run_limma_analysis",
         "args": {"design_column": "time", "control_group": "Pre", "treatment_group": "Post", "covariate_columns": "subject"},
         "subset": {"cond": ["HAMB"]},
         "complete_pairs": {"subject": "subject", "condition": "time", "levels": ["Pre", "Post"]},
         "role": "exploratory", "reasoning": "Not analysed in paper; ambulatory hypoxia with daily exercise."},
    ],
    "enrichment": [],
}

case_order = json.loads(json.dumps(case_bedrest))
case_order["case_id"] = "GSE74469_preorder"
g = case_order["gates"]
g["alignment"] = {**alignment_common,
                  "exclude_samples": {s: "Post biopsy; the time-course model uses pre-intervention biopsies only (S3.p3)" for s in post_ids},
                  "reasoning": "GSM index exact match; only the 34 Pre biopsies enter the order model."}
g["design"] = {"factors": ["order"], "references": {"order": "T1"}, "subject": "subject", "organism": "Human",
               "planned": ["order_T2_vs_T1", "order_T3_vs_T1", "order_T3_vs_T2"],
               "final": {"estimand_type": "causal", "analysis_type": "repeated-measures multi-level (pre-biopsy order)", "design_column": "order",
                         "contrasts": [
                             {"name": "order_T2_vs_T1", "control": "T1", "treatment": "T2", "role": "secondary"},
                             {"name": "order_T3_vs_T1", "control": "T1", "treatment": "T3", "role": "secondary"},
                             {"name": "order_T3_vs_T2", "control": "T2", "treatment": "T3", "role": "secondary"}]},
               "reasoning": ("S3.p3: ~0 + Time + Subject on the three pre-intervention biopsies (campaign order), three contrasts. "
                             "This is the paper's control for carry-over/washout, not an exercise effect; secondary."),
               "confidence": "high"}
g["covariance"] = {"final": {"status": "required", "blocking_terms": ["subject"], "covariates": []},
                   "confounding_candidates": ["cond"],
                   "reasoning": ("Subject blocking as in S3.p3. Condition at each campaign is partly confounded with order "
                                 "(counterbalance skewed, S3.p3), so order effects may contain condition carry-over; recorded, not modelled, as in the paper."),
                   "confidence": "medium"}
g["method"] = {"final": {"method": "limma (one model, subject-blocked; inmoose)", "formula": "~ order + subject",
                         "paper_route": {"method": "limma ~0 + Time + Subject", "status": "reproduced"},
                         "deviations": ["34 Pre biopsies from GEO vs paper's 27 (9+9+9); incomplete subjects kept, outliers unknown"]},
               "transform": None, "reasoning": "Same limma model as S3.p3 (cell-means vs treatment coding gives identical contrasts).",
               "confidence": "high"}
g["study"] = {"final": {"route": "declared_deviation",
                        "caveats": ["34 Pre biopsies vs paper's 27; time contrasts are a carry-over control, not an exercise effect",
                                    "order partly confounded with condition of the previous campaign"]},
              "paper_counts": {"preorder/order_T2_vs_T1": 35, "preorder/order_T3_vs_T1": 57},
              "paper_genes": {"preorder/order_T3_vs_T1": ["hsa-miR-628-3p", "hsa-miR-1227-5p", "hsa-miR-133a-5p"]},
              "reasoning": "Paper's time-course model on deposited Pre samples.", "confidence": "medium"}
case_order["discrepancies"] = [
    {"item": "pre-biopsy sample set", "paper": "9+9+9 (S2.5.p6)", "data": "12/13/9 Pre biopsies per order in GEO",
     "disposition": "declared_deviation"}]
case_order["executions"] = [
    {"name": "preorder", "tool": "tools.joint_contrasts:run_joint_limma",
     "args": {"comparisons": "planned", "covariates": ["subject"]},
     "role": "secondary", "reasoning": "S3.p3 one limma model over the three pre-biopsies with subject."}]

spec = {"run_dir": RUN,
        "request": ("Analyze GSE74469 (ncrna_array, screen route limma_array) for PMID 27117806 (PlanHab ... 21 days bed rest and "
                    "hypoxic confinement on human skeletal muscle miRNA expression): how exercise affects gene expression as the paper intends."),
        "decision_maker": "Claude Sonnet 5.5 (claude-code session)", "platform": "claude-code",
        "data_root": "E:/agent/mwangLab_pdf/data",
        "cases": [case_bedrest, case_order]}
Path(RUN, "case_spec.json").write_text(json.dumps(spec, indent=1), encoding="utf-8")
print("ok", len(post_ids))
