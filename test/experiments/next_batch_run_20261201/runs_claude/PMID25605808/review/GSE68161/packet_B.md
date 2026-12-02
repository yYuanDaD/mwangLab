# Review packet B (the analysis' decisions): GSE68161

## Mechanical flags

- **pairing_key_candidate**: {"key": "title without the source_name_ch1 level", "across": "source_name_ch1", "pairs_or_sets": 7, "samples_linked": 14, "note": "a label combination links samples across this factor once each; check the paper for repeated samples per animal/person"}

## DEG counts under other rules vs the paper

| table | paper | applied | applied_rule | padj<0.05 | padj<0.05 & |lfc|>0.584963 | padj<0.05 & |lfc|>1 | padj<0.1 | pvalue<0.05 | pvalue<0.05 & |lfc|>0.584963 | pvalue<0.05 & |lfc|>1 | pvalue<0.01 | frac_p_gt_0.9 | frac_p_lt_0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| grp_EX_vs_SED | 2705 | 2338 | padj < 0.25 | 345 | 226 | 76 | 728 | 3427 | 1081 | 428 | 1320 | 0.067 | 0.157 |

## Samples per design level

### `grp`
- **EX** (7): GSM1664765 / scWAT_exercised_11days_rep1; GSM1664766 / scWAT_exercised_11days_rep2; GSM1664767 / scWAT_exercised_11days_rep3; GSM1664768 / scWAT_exercised_11days_rep4; GSM1664769 / scWAT_exercised_11days_rep5; GSM1664770 / scWAT_exercised_11days_rep6; GSM1664771 / scWAT_exercised_11days_rep7
- **SED** (7): GSM1664758 / scWAT_sedentary_11days_rep1; GSM1664759 / scWAT_sedentary_11days_rep2; GSM1664760 / scWAT_sedentary_11days_rep3; GSM1664761 / scWAT_sedentary_11days_rep4; GSM1664762 / scWAT_sedentary_11days_rep5; GSM1664763 / scWAT_sedentary_11days_rep6; GSM1664764 / scWAT_sedentary_11days_rep7

## Gates

### paper_reconstruction (valid, not_started)

final: {"accessions": ["GSE68161"], "assay": "Affymetrix expression microarray of scWAT (S2.7.p1), MAS 5.0 signal with global scaling to 1500", "inclusion": "scWAT from male C57BL/6 mice, 11 days voluntary wheel running vs age-matched sedentary (S2.1.p2, S3.4.p1); n = 7/group (FIG4 caption)", "factors": {"group": ["sedentary", "exercised"]}, "primary_estimand": "Effect of 11 days voluntary wheel running on scWAT gene expression (trained vs sedentary, independent animals)", "planned_contrasts": ["exercised vs sedentary scWAT (S3.4.p1; paper: 1,549 up and 1,156 down = 2,705 genes)"], "repeated_measure_unit": "none (one array per mouse)", "normalization": "MAS 5.0, global scaling to target 1500 (S2.7.p1)", "paper_method": "not stated for the microarray; general statistics are Student t tests (S2.10.p1); Q value implies a multiple-testing FDR estimate", "paper_threshold": {"metric": "pvalue_and_Q", "cutoff": 0.05, "q_cutoff": 0.25, "effect_metric": null, "effect_cutoff": null, "source_locator": "S3.4.p1"}, "paper_results": "1,549 up / 1,156 down; named up genes Ucp1, Prdm16, Cidea, Elovl3, Pgc1a, Cox8b, Dio2, Otopetrin, Tbx1, Tfam, CoxIV, Cox7a1, Elovl6, citrate synthase, Vegfa, Pdgf, Angptl2 (S3.5.p1-p2); GSEA up in metabolism, mitochondrial biogenesis etc."}

reasoning: S3.4.p1 defines the single microarray comparison (wheel-cage 11 d vs sedentary) and threshold P < 0.05 and Q < 0.25. Transplant experiments have no expression data.

### ownership (valid, not_started)

final: {"matrix_file": "E:\\agent\\mwangLab_pdf\\test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161_MAS5_log2_gene.csv", "owned": true, "checks": ["GEO series is scWAT sedentary vs exercised, 11 days, male C57BL/6, 12 weeks, 7+7 samples, matching S2.1.p2 and FIG4 n = 7/group", "contact Joslin Diabetes Center (paper's institute)", "data_processing text identical to S2.7.p1 (MAS5, target 1500)"], "accession": "GSE68161", "metadata_file": "E:\\agent\\mwangLab_pdf\\data\\GSE68161\\GSE68161_metadata.csv"}

reasoning: Design, n, tissue, processing and institute all match the paper's microarray. Paper says arrays were U74Av2 but GEO platform is GPL1261 (Mouse 430 2.0, 45,101 probe sets); recorded as discrepancy, likely a methods-text error since the deposited data are 430 2.0.

### alignment (valid, not_started)

final: {"method": "exact:metadata_index", "n_aligned": 14, "n_metadata": 14, "coverage": 1.0, "unmatched_matrix_columns": [], "unmatched_metadata_samples": [], "excluded_samples": {}, "derived_columns": {"source": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\aligned\\aligned_metadata.csv", "columns": {"grp": {"alias_of": "characteristics_ch1.0.group", "recode": {"sedentary": "SED", "exercised": "EX"}}}, "output": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\aligned\\design_metadata.csv", "sha256": "4f852d512153108fab549d47c39bd36da50bee1884b8e2a269cbbaef71f1adb7", "levels": {"grp": {"SED": 7, "EX": 7}}}}

reasoning: Matrix columns are GSM ids built from SOFT per-sample tables; metadata index is GSM id (exact). Group taken from characteristics 'group'.

### matrix (valid, not_started)

final: {"source": "GEO SOFT per-sample VALUE = 'MAS 5.0 signal'; log2 and collapsed to gene symbol (highest-mean probe set) by prep_matrix.py", "paper_input": "MAS 5.0 signal, global scaling 1500 (S2.7.p1)", "matrix_type": "log-scale array intensity (log2 MAS5 signal, gene-level)", "recommended_method": "limma", "profile": {"path": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\aligned\\aligned_matrix.csv", "sha256": "129603c4bd3ce215a20b16f939091cb715636c625e20ddfacfcfd19024bd6cdb", "n_features": 21814, "n_samples": 14, "annotation_columns_dropped": [], "duplicated_feature_ids": 0, "missing_values": 0, "negative_values": 0, "negative_fraction": 0.0, "min": 0.0, "max": 16.77520387402091, "median": 9.749031382040204, "integer_fraction": 0.0012, "candidates": ["log_scale"], "count_evidence": {"n_complete_features": 21814, "non_integer_fraction": 0.9988, "column_sum_min": 207361.94042281745, "column_sum_median": 208970.16770600935, "column_sum_max": 210210.5068770245, "column_sum_cv": 0.004686, "column_sums_equal": false, "column_sums_near_1e6": false, "dispersion": {"window": [0.5, 10.0], "n_genes": 11765, "median_var_to_mean": 0.0384, "pattern": "compressed"}, "verdict": "normalized_likely", "reasons": ["non-integer values on a log scale (log-CPM, log intensities)"]}}}

reasoning: Series has only CEL files in RAW.tar; the SOFT sample tables carry the submitter's MAS5 signals, which are the paper's input. MAS5 is linear scale, so log2 is applied in prep before limma. Collapsed to genes so named genes and enrichment are by symbol.

### design (valid, not_started)

final: {"analysis_type": "two-group", "design_column": "grp", "control": "SED", "treatment": "EX", "estimand_type": "causal (randomized housing with/without wheel)", "contrasts": [{"name": "grp_EX_vs_SED", "control": "SED", "treatment": "EX", "role": "primary"}], "suitability": {"verdict": "analyzable", "failed": [], "warnings": [], "report": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\suitability\\suitability.md", "n_comparisons": 1, "n_analyzable": 1}}

reasoning: Two independent groups of 7 mice (S2.1.p2, S3.4.p1). Only one grouping column; no time or other factors in GEO.

### covariance (valid, not_started)

final: {"status": "not_required", "blocking_terms": [], "covariates": [], "design_check": {"formula_equivalent": "~ C(grp)", "n_samples": 14, "n_columns": 2, "columns": ["Intercept", "grp_SED"], "rank": 2, "full_rank": true, "residual_df": 12, "levels": {"grp": {"SED": 7, "EX": 7}}, "cells": [{"cell": ["EX"], "n": 7}, {"cell": ["SED"], "n": 7}], "min_cell_size": 7, "missing_values": {}}, "confounding": [{"column": "title", "n_levels": 14, "status": "sample_identifier"}, {"column": "geo_accession", "n_levels": 14, "status": "sample_identifier"}, {"column": "status", "n_levels": 1, "status": "constant"}, {"column": "submission_date", "n_levels": 1, "status": "constant"}, {"column": "last_update_date", "n_levels": 1, "status": "constant"}, {"column": "type", "n_levels": 1, "status": "constant"}, {"column": "channel_count", "n_levels": 1, "status": "constant"}, {"column": "source_name_ch1", "n_levels": 2, "status": "complete_confounding", "crosstab": {"EX": {"scWAT, exercised, 11 days": 7, "scWAT, sedentary, 11 days": 0}, "SED": {"scWAT, exercised, 11 days": 0, "scWAT, sedentary, 11 days": 7}}}, {"column": "organism_ch1", "n_levels": 1, "status": "constant"}, {"column": "taxid_ch1", "n_levels": 1, "status": "constant"}, {"column": "characteristics_ch1.0.group", "n_levels": 2, "status": "complete_confounding", "crosstab": {"EX": {"exercised": 7, "sedentary": 0}, "SED": {"exercised": 0, "sedentary": 7}}}, {"column": "characteristics_ch1.1.strain", "n_levels": 1, "status": "constant"}, {"c ... [1530 more characters]

reasoning: One array per independent mouse; no batch, scan date or sex variation recorded (all male, 12 weeks).

### method (valid, not_started)

final: {"matrix_type": "log-scale array intensity (log2 MAS5 signal, gene-level)", "method": "limma (moderated t, ~ grp) on log2 MAS5 gene-level matrix", "formula": "~ grp", "paper_route": {"method": "unstated (likely Student t test with Q-value)", "status": "blocked", "reason": "paper does not name the microarray test or how Q was computed; limma is the validated two-group route for log-scale arrays"}, "deviations": ["limma moderated t instead of an unstated test (probably Student t)", "gene-level (highest-mean probe set per symbol) instead of presumably probe-set-level counts", "Q taken as BH-adjusted p"]}

reasoning: Matrix policy: log-scale array -> limma. The paper's exact test is not recoverable, so this is a declared deviation.

### threshold (valid, not_started)

final: {"paper_threshold": {"metric": "padj", "cutoff": 0.25, "effect_metric": "log2FoldChange", "effect_cutoff": null, "inclusive": false}, "threshold_source": "paper_on_deviation_route", "applied_threshold": {"metric": "padj", "cutoff": 0.25, "effect_metric": "log2FoldChange", "effect_cutoff": null, "inclusive": false}, "audit_threshold": {"metric": "pvalue", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": null, "inclusive": false}, "deviation_note": "Paper rule is P < 0.05 AND Q < 0.25; the runner takes one metric, so applied = BH padj < 0.25 and audit = raw p < 0.05; the joint count is computed from the result table in HANDBACK.md."}

reasoning: S3.4.p1: 'criteria of P < 0.05 and Q < 0.25'. No fold-change cutoff stated.

### execution (valid, completed)

final: {"method": "run_limma_analysis", "subset": "grp_EX_vs_SED", "role": "primary", "tool": "tools.limma_tools:run_limma_analysis", "n_samples": 14, "matrix": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\aligned\\aligned_matrix.csv", "formula": "~ grp", "outputs": ["test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\results\\grp_EX_vs_SED\\DEG_results_EX_vs_SED.csv"], "counts": {"grp_EX_vs_SED": {"applied": {"rule": "padj < 0.25", "n_tested": 21814, "n_significant": 2338, "n_up": 1289, "n_down": 1049, "deg_sanity": "ok"}, "audit": {"rule": "pvalue < 0.05", "n_tested": 21814, "n_significant": 3427, "n_up": 1757, "n_down": 1670, "deg_sanity": "ok"}}}}

reasoning: Two-group limma on log2 MAS5 gene-level signal for the paper's single contrast.

### enrichment (valid, completed)

final: {"organism": "Mouse", "subset": "grp_EX_vs_SED", "feature_id_type": "gene_symbol", "method": "GSEA preranked (gseapy prerank)", "gene_sets": "MSigDB Hallmark", "ranking_metric": "stat", "outputs": ["test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID25605808\\GSE68161\\results\\enrichment_grp_EX_vs_SED\\gsea\\DEG_results_EX_vs_SED_GSEA_Hallmark.csv"], "summary": "GSEA complete on 21814 Mouse genes ranked by 'stat'. 50 Hallmark sets tested, 39 significant at FDR q < 0.25. ### Top 10 UP (NES > 0, enriched in treatment): - HALLMARK_OXIDATIVE_PHOSPHORYLATION | NES=3.90 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_ADIPOGENESIS | NES=3.48 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_FATTY_ACID_METABOLISM | NES=3.28 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_MYOGENESIS | NES=2.48 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_BILE_ACID_METABOLISM | NES=2.37 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_PEROXISOME | NES=2.24 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_XENOBIOTIC_METABOLISM | NES=1.89 | NOM p=0.00e+00 | FDR q=5.46e-04 - HALLMARK_GLYCOLYSIS | NES=1.74 | NOM p=0.00e+00 | FDR q=2.01e-03 - HALLMARK_HYPOXIA | NES=1.56 | NOM p=3.58e-03 | FDR q=1.29e-02 - HALLMARK_REACTIVE_OXYGEN_SPECIES_PATHWAY | NES=1.43 | NOM p=4.91e-02 | FDR q=4.13e-02 ### Top 10 DOWN (NES < 0, depleted in treatment): - HALLMARK_E2F_TARGETS | NES=-2.52 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_INTERFERON_GAMMA_RESPONSE | NES=-2.45 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_INTERFERON_ALPHA ... [378 more characters]

reasoning: Paper ran GSEA (S3.4.p1); Hallmark GSEA on the full ranking as a comparable pathway readout.

### study (valid, completed)

final: {"route": "declared_deviation", "caveats": ["Platform discrepancy: paper text U74Av2, GEO GPL1261", "paper counts are likely probe-set level; ours are gene-level", "test and Q method unstated in paper", "Of 16 paper-named up genes, all with positive log2FC except Dio2 (~0) and Tfam (~0); Dio2 and Tfam are not changed here (p > 0.9), contrary to S3.5.p1; Prdm16 p=0.048 but padj=0.31 misses Q<0.25; 12/16 pass P<0.05 and Q<0.25 at gene level (Tbx1 padj=0.26 also just misses)"], "results": {"grp_EX_vs_SED": {"n_deg": 2338, "up": 1289, "down": 1049, "rule": "padj < 0.25", "audit_n": 3427}}, "paper_counts": {"grp_EX_vs_SED": 2705}, "comparison": {"grp_EX_vs_SED": {"ours": 2338, "paper": 2705}}, "paper_gene_check": {"grp_EX_vs_SED": {"Ucp1": {"AveExpr": 12.536, "log2FoldChange": 4.8183, "padj": 0.0136, "pvalue": 3.42e-05}, "Prdm16": {"AveExpr": 9.8584, "log2FoldChange": 0.4088, "padj": 0.312, "pvalue": 0.0476}, "Cidea": {"AveExpr": 13.2624, "log2FoldChange": 2.2515, "padj": 0.144, "pvalue": 0.0074}, "Elovl3": {"AveExpr": 10.3329, "log2FoldChange": 2.4191, "padj": 0.0101, "pvalue": 1.4e-05}, "Ppargc1a": {"AveExpr": 10.8112, "log2FoldChange": 1.1314, "padj": 0.0781, "pvalue": 0.00199}, "Cox8b": {"AveExpr": 14.1107, "log2FoldChange": 2.0775, "padj": 0.0855, "pvalue": 0.00234}, "Dio2": {"AveExpr": 10.1449, "log2FoldChange": 0.0073, "padj": 0.989, "pvalue": 0.967}, "Otop1": {"AveExpr": 11.0482, "log2FoldChange": 1.6052, "padj": 0.154, "pvalue": 0.00845}, "Tbx1": {"AveExpr": 9.4178, "log2 ... [695 more characters]

reasoning: Paper: 1,549 up + 1,156 down = 2,705 (S3.4.p1); named genes from S3.5.p1-p2 (all reported up).

## Suitability report lines (sex, confounding, warnings)

- | Check | Status | Detail |
- | Sex | no_markers | Sex inference completed on 14 samples.; per-sex analysis: no (one sex only) |

## Recorded paper-data discrepancies

[
  {
    "item": "array platform",
    "paper": "Affymetrix U74Av2 (S2.7.p1)",
    "data": "GPL1261 Mouse Genome 430 2.0 (45,101 probe sets)",
    "disposition": "executable_without_change"
  },
  {
    "item": "DE test",
    "paper": "not stated; P < 0.05 and Q < 0.25",
    "data": "MAS5 signals available",
    "disposition": "declared_deviation"
  }
]

## HANDBACK.md (start)

# HANDBACK — PMID25605808 / GSE68161

## What ran
- Paper: Stanford et al. 2015 Diabetes (PMC4439563). Expression experiment = scWAT from male C57BL/6 mice, 11 days voluntary wheel running (EX, n=7) vs sedentary (SED, n=7) (S2.1.p2, S3.4.p1, FIG4).
- GEO GSE68161 matches (14 samples, 7/7, scWAT, Joslin, same MAS5 processing text). Only CEL files are deposited (RAW.tar); `inspect` found no matrix.
- `prep_matrix.py` built the matrix from the SOFT per-sample tables (VALUE = MAS 5.0 signal, the submitter's/paper's values): AFFX controls dropped, log2(max(x,1)), probe sets annotated with GPL1261 Gene Symbol, collapsed to one probe set per symbol (highest mean) → 21,814 genes × 14 samples (from 45,037 probe sets).
- Case spec route: alignment exact on GSM ids (14/14); suitability analyzable; limma `~ grp`, EX vs SED; Hallmark GSEA (preranked on moderated t). Contract validator: 0 errors.

## DEG counts vs paper
| Contrast | Rule | Ours (up/down) | Paper (up/down) |
|---|---|---|---|
| EX vs SED | P < 0.05 and Q < 0.25 (paper, S3.4.p1; Q taken as BH padj) | 2,338 (1,289 / 1,049) | 2,705 (1,549 / 1,156) |
| EX vs SED | audit raw P < 0.05 | 3,427 | — |

The joint rule equals padj < 0.25 alone here (every padj<0.25 gene has p<0.05). Our count is gene-level; the paper's is probably probe-set level, which explains part of the shortfall.

Paper-named up genes (S3.5.p1–p2): 12/16 pass the paper rule, all up (Ucp1 log2FC 4.8, Elovl3 2.4, Cox7a1 3.1, Cidea 2.3, Cox8b 2.1, Ppargc1a 1.1, Otop1, Elovl6, Cox4i1, Cs, Vegfa, Angptl2). Prdm16 (p=0.048, padj=0.31) and Tbx1 (padj=0.26) narrowly miss; **Dio2 and Tfam show no change (p>0.9)**, contrary to the paper — recorded in study caveats.

GSEA (Hallmark, separate from DE): top up-sets oxidative phosphorylation (NES 3.9), adipogenesis, fatty-acid metabolism, peroxisome; down IL6/JAK/STAT3 and G2M checkpoint — consistent with the paper's "metabolism, mitochondrial biogenesis" GSEA claim (paper used different gene sets).

## Deviations (declared)
- Method: paper does not name the microarray test or Q method (general stats: Student t, S2.10.p1); limma moderated t used; Q = BH.
- Gene-level collapse instead of probe-set level.
- Platform: paper text says U74Av2 (S2.7.p1), GEO deposit is GPL1261 (Mouse 430 2.0); analysis uses the deposited data.
- Paper's two-part threshold expressed as applied padj<0.25 + audit p<0.05 (runner takes one metric); joint count computed from the result table above.

## Tool problems
1. `case_runner ins ... [742 more characters]
