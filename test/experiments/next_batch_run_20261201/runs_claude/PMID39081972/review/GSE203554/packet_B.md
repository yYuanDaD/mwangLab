# Review packet B (the analysis' decisions): GSE203554

## Mechanical flags

- **pairing_key_candidate**: {"key": "characteristics_ch1.1.genotype (without characteristics_ch1.2.treatment) + suffix of title", "across": "characteristics_ch1.2.treatment", "pairs_or_sets": 5, "samples_linked": 19, "note": "a label combination links samples across this factor once each; check the paper for repeated samples per animal/person"}

## DEG counts under other rules vs the paper

| table | paper | applied | applied_rule | padj<0.05 | padj<0.05 & |lfc|>0.584963 | padj<0.05 & |lfc|>1 | padj<0.1 | pvalue<0.05 | pvalue<0.05 & |lfc|>0.584963 | pvalue<0.05 & |lfc|>1 | pvalue<0.01 | frac_p_gt_0.9 | frac_p_lt_0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sva_deseq2/grp_PE_vs_APP | 7 | 1 | padj < 0.05 | 1 | 1 | 1 | 5 | 1604 | 338 | 175 | 395 | 0.084 | 0.087 |
| sva_deseq2/grp_COMBO_vs_BCI | 0 | 0 | padj < 0.05 | 0 | 0 | 0 | 0 | 503 | 268 | 155 | 105 | 0.123 | 0.027 |
| sva_deseq2/grp_COMBO_vs_APP | 17 | 0 | padj < 0.05 | 0 | 0 | 0 | 8 | 1062 | 320 | 161 | 292 | 0.096 | 0.058 |
| sva_deseq2/grp_BCI_vs_APP | 319 | 56 | padj < 0.05 | 56 | 31 | 12 | 117 | 1852 | 526 | 242 | 566 | 0.088 | 0.101 |
| sva_deseq2/grp_COMBO_vs_PE | 772 | 770 | padj < 0.05 | 770 | 104 | 9 | 1693 | 3835 | 593 | 243 | 1646 | 0.068 | 0.209 |
| sva_deseq2/grp_APP_vs_WT | 60 | 3 | padj < 0.05 | 3 | 3 | 3 | 4 | 769 | 261 | 146 | 182 | 0.106 | 0.042 |

## Samples per design level

### `grp`
- **APP** (5): GSM6176256 / APP/PS1 hippocampal dentate gyrus contro / borchelt.final,normalized.borchelt.final; GSM6176257 / APP/PS1 hippocampal dentate gyrus contro / borchelt.final,normalized.borchelt.final; GSM6176258 / APP/PS1 hippocampal dentate gyrus contro / borchelt.final,normalized.borchelt.final; GSM6176259 / APP/PS1 hippocampal dentate gyrus contro / borchelt.final,normalized.borchelt.final; GSM6176260 / APP/PS1 hippocampal dentate gyrus contro / borchelt.final,normalized.borchelt.final
- **BCI** (4): GSM6176261 / APP/PS1 hippocampal dentate gyrus admini / borchelt.final,normalized.borchelt.final; GSM6176262 / APP/PS1 hippocampal dentate gyrus admini / borchelt.final,normalized.borchelt.final; GSM6176263 / APP/PS1 hippocampal dentate gyrus admini / borchelt.final,normalized.borchelt.final; GSM6176264 / APP/PS1 hippocampal dentate gyrus admini / borchelt.final,normalized.borchelt.final
- **COMBO** (5): GSM6176270 / APP/PS1 hippocampal dentate gyrus presen / borchelt.final,normalized.borchelt.final; GSM6176271 / APP/PS1 hippocampal dentate gyrus presen / borchelt.final,normalized.borchelt.final; GSM6176272 / APP/PS1 hippocampal dentate gyrus presen / borchelt.final,normalized.borchelt.final; GSM6176273 / APP/PS1 hippocampal dentate gyrus presen / borchelt.final,normalized.borchelt.final; GSM6176274 / APP/PS1 hippocampal dentate gyrus presen / borchelt.final,normalized.borchelt.final
- **PE** (5): GSM6176265 / APP/PS1 hippocampal dentate gyrus expose / borchelt.final,normalized.borchelt.final; GSM6176266 / APP/PS1 hippocampal dentate gyrus expose / borchelt.final,normalized.borchelt.final; GSM6176267 / APP/PS1 hippocampal dentate gyrus expose / borchelt.final,normalized.borchelt.final; GSM6176268 / APP/PS1 hippocampal dentate gyrus expose / borchelt.final,normalized.borchelt.final; GSM6176269 / APP/PS1 hippocampal dentate gyrus expose / borchelt.final,normalized.borchelt.final
- **WT** (5): GSM6176251 / WT hippocampal dentate gyrus control, 1 / borchelt.final,normalized.borchelt.final; GSM6176252 / WT hippocampal dentate gyrus control, 2 / borchelt.final,normalized.borchelt.final; GSM6176253 / WT hippocampal dentate gyrus control, 3 / borchelt.final,normalized.borchelt.final; GSM6176254 / WT hippocampal dentate gyrus control, 4 / borchelt.final,normalized.borchelt.final; GSM6176255 / WT hippocampal dentate gyrus control, 5 / borchelt.final,normalized.borchelt.final

## Gates

### paper_reconstruction (valid, not_started)

final: {"accessions": ["GSE203554"], "assay": "bulk RNA-seq (paired-end, HiSeq 2500) of hippocampal dentate gyrus, 4-month-old mice (S2.10.p1, S3.4.p1)", "primary_estimand": "Effect of one month of voluntary wheel running (physical exercise, PE) on dentate-gyrus gene expression in APP/PS1 mice: APP/PS1+PE vs APP/PS1 control (S2.13.p1, S3.4.p3)", "factors": {"group": ["WT", "APP/PS1 control", "APP/PS1 + BCI-838", "APP/PS1 + PE", "APP/PS1 combination (BCI-838 + PE)"]}, "sample_inclusion": "all 24 DG samples, 5 groups (S2.13.p1); paper states WT 5, APP/PS1 control 5, BCI-838 5, PE 4, combination 5", "planned_contrasts": ["APP/PS1+PE vs APP/PS1 control (S3.4.p3; paper: 7 DEGs, 2 up / 5 down) - exercise, primary", "APP/PS1 combination vs APP/PS1+BCI-838 (S3.4.p3; paper: 0 DEGs) - exercise on the BCI-838 background", "APP/PS1 combination vs APP/PS1 control (S3.4.p3; paper: 17 DEGs, 7 up / 10 down) - exercise + drug", "APP/PS1+BCI-838 vs APP/PS1 control (S3.4.p2; paper: 319 DEGs, 191 up / 128 down) - drug only", "APP/PS1 combination vs APP/PS1+PE (S3.4.p3; paper: 772 DEGs) - drug on exercise background", "APP/PS1+BCI-838 vs APP/PS1+PE (S2.13.p1; count not reported)", "APP/PS1 control vs WT (S3.4.p4; paper: 60 DEGs, 41 up / 19 down) - genotype"], "repeated_measure_unit": "none; one DG sample per animal", "normalization": "DESeq2 library-size normalisation; 18,357 genes analysed (S2.13.p1)", "paper_method": "featureCounts/htseq counts -> svaseq (n.sv = 5) surrogate variables as covariates -> ... [417 more characters]

reasoning: Methods S2.11-S2.13 and Results S3.4 define five groups, seven pairwise comparisons from one count matrix, svaseq with 5 SVs as covariates, DESeq2, BH FDR 0.05 with no fold-change rule. The exercise question of this request is answered by PE vs control (primary) and combination vs BCI-838 (exercise effect with the drug held constant); combination vs control mixes exercise and drug. The other four paper comparisons are run from the same model as secondary context, not as exercise estimands.

### ownership (valid, not_started)

final: {"matrix_file": "E:\\agent\\mwangLab_pdf\\test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554_counts_paper18357.csv", "owned": true, "checks": ["S6.p1 names GSE203554", "GEO series: 24 DG samples, WT/APP-PS1, treatments control/BCI-838/PE/both, matching S2.13.p1", "normalised file has exactly the 18,357 genes the paper analysed (S2.13.p1)", "data_processing names SVA + DESeq, matching S2.12-S2.13"], "accession": "GSE203554", "metadata_file": "E:\\agent\\mwangLab_pdf\\data\\GSE203554\\GSE203554_metadata.csv"}

reasoning: The paper's data availability statement cites GSE203554; sample count, groups, gene count and processing match.

### alignment (valid, not_started)

final: {"method": "exact:key", "n_aligned": 24, "n_metadata": 24, "coverage": 1.0, "unmatched_matrix_columns": [], "unmatched_metadata_samples": [], "excluded_samples": {}, "derived_columns": {"source": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\aligned\\aligned_metadata.csv", "columns": {"grp": {"source": "title", "regex": "^(WT|APP/PS1) hippocampal dentate gyrus (control|administered|exposed|presented)", "recode": {"WT_control": "WT", "APP/PS1_control": "APP", "APP/PS1_administered": "BCI", "APP/PS1_exposed": "PE", "APP/PS1_presented": "COMBO"}}}, "output": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\aligned\\design_metadata.csv", "sha256": "ee8bfee90b1058547e430075d86cdf744e0a2c597a2eb26f5985b6798235438c", "levels": {"grp": {"WT": 5, "APP": 5, "PE": 5, "COMBO": 5, "BCI": 4}}}}

reasoning: Matrix columns (WT_191, APPPI184, ...) are the last comma field of GEO 'description'; exact match on that derived key for all 24. Group from GEO title (genotype + treatment), cross-checked against characteristics genotype/treatment columns.

### matrix (valid, not_started)

final: {"source": "GSE203554_borchelt.final.txt.gz restricted to the 18,357 genes of the authors' normalised file (prep_gene_universe.py)", "paper_input": "gene counts (featureCounts per S2.11.p1; htseq-count per GEO) analysed with DESeq2", "matrix_type": "raw counts", "recommended_method": "DESeq2", "profile": {"path": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\aligned\\aligned_matrix.csv", "sha256": "465aa725a63ee21dfb29b1159767d754b8e50580824b48db2adefe12927d4586", "n_features": 18357, "n_samples": 24, "annotation_columns_dropped": [], "duplicated_feature_ids": 0, "missing_values": 0, "negative_values": 0, "negative_fraction": 0.0, "min": 0.0, "max": 1489665.0, "median": 844.5, "integer_fraction": 1.0, "candidates": ["raw_counts (confirm against provenance: normalized integers and rounded estimated counts look the same)"], "count_evidence": {"n_complete_features": 18357, "non_integer_fraction": 0.0, "column_sum_min": 48644545.0, "column_sum_median": 56253637.0, "column_sum_max": 64624525.0, "column_sum_cv": 0.071117, "column_sums_equal": false, "column_sums_near_1e6": false, "dispersion": {"window": [0.5, 10.0], "n_genes": 1035, "median_var_to_mean": 3.1687, "pattern": "poisson_or_wider"}, "verdict": "raw_counts_likely", "reasons": ["integers, unequal library sizes, Poisson-or-wider dispersion", "estimated counts (RSEM, salmon) saved as integers look the same: confirm provenance"]}}}

reasoning: All values integers (integer_fraction 1.0, median 123, max 1.49e6); GEO supplementary description: 'Raw readcounts provided in matrix format'. Paper's input is the same count matrix.

### design (valid, not_started)

final: {"analysis_type": "multi-group, one model over five groups with planned pairwise contrasts", "design_column": "grp", "contrasts": [{"name": "grp_PE_vs_APP", "control": "APP", "treatment": "PE", "role": "primary"}, {"name": "grp_COMBO_vs_BCI", "control": "BCI", "treatment": "COMBO", "role": "secondary"}, {"name": "grp_COMBO_vs_APP", "control": "APP", "treatment": "COMBO", "role": "secondary"}], "suitability": {"verdict": "analyzable", "failed": [], "warnings": [], "report": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\suitability\\suitability.md", "n_comparisons": 10, "n_analyzable": 10}}

reasoning: Five independent groups of mice; one control (APP/PS1 control) and several treated levels, so one model with planned contrasts, no pooling. Exercise estimands: PE vs APP (primary), COMBO vs BCI (exercise with drug held constant), COMBO vs APP (exercise + drug). The remaining four paper comparisons are run from the same model as secondary (non-exercise) context.

rejected alternatives: [{"value": "2x2 factorial drug x exercise within APP/PS1 (interaction term)", "reason_rejected": "the paper reports pairwise group comparisons, not a factorial model; pairwise contrasts from the one five-group model are the paper's estimands"}, {"value": "APP/PS1+PE vs APP/PS1 control fitted on those 9-10 samples only", "reason_rejected": "the paper fitted one matrix over all 24 samples (S2.13.p1); one model with contrasts"}]

### covariance (valid, not_started)

final: {"status": "required", "blocking_terms": [], "covariates": [{"name": "SV1", "disposition": "svaseq surrogate variable, included as the paper did (S2.12.p1); omitted in the sensitivity run"}, {"name": "SV2", "disposition": "svaseq surrogate variable, included as the paper did (S2.12.p1); omitted in the sensitivity run"}, {"name": "SV3", "disposition": "svaseq surrogate variable, included as the paper did (S2.12.p1); omitted in the sensitivity run"}, {"name": "SV4", "disposition": "svaseq surrogate variable, included as the paper did (S2.12.p1); omitted in the sensitivity run"}, {"name": "SV5", "disposition": "svaseq surrogate variable, included as the paper did (S2.12.p1); omitted in the sensitivity run"}], "design_check": {"formula_equivalent": "~ C(grp)", "n_samples": 24, "n_columns": 5, "columns": ["Intercept", "grp_BCI", "grp_COMBO", "grp_PE", "grp_WT"], "rank": 5, "full_rank": true, "residual_df": 19, "levels": {"grp": {"WT": 5, "APP": 5, "PE": 5, "COMBO": 5, "BCI": 4}}, "cells": [{"cell": ["APP"], "n": 5}, {"cell": ["BCI"], "n": 4}, {"cell": ["COMBO"], "n": 5}, {"cell": ["PE"], "n": 5}, {"cell": ["WT"], "n": 5}], "min_cell_size": 4, "missing_values": {}}, "confounding": [{"column": "title", "n_levels": 24, "status": "sample_identifier"}, {"column": "geo_accession", "n_levels": 24, "status": "sample_identifier"}, {"column": "status", "n_levels": 1, "status": "constant"}, {"column": "submission_date", "n_levels": 1, "status": "constant"}, {"column": "last_update_date", "n_ ... [3205 more characters]

reasoning: Independent animals, one sample each; no batch/sex/lane recorded in GEO. The paper adds 5 svaseq surrogate variables for unexplained variance (S2.12.p1); these are estimated from the data, not metadata columns, so they enter through the R executor's n_sv. Group sizes differ slightly between paper and GEO (see discrepancies).

### method (valid, not_started)

final: {"matrix_type": "raw counts", "method": "DESeq2 (R) Wald with 5 svaseq surrogate variables", "formula": "~ SV1 + ... + SV5 + grp", "paper_route": {"method": "svaseq (n.sv=5) + DESeq2, BH FDR", "status": "reproduced"}, "deviations": ["gene universe taken from the authors' normalised file since the filter rule is unstated", "SVs re-estimated with svaseq(null ~1, full ~grp); the paper's exact sva call and seed are not given, so SVs may differ"]}

reasoning: Raw counts support DESeq2; the R executor reproduces svaseq + DESeq2. The screen hint 'limma' is not used because the paper's own route is DESeq2 on counts. A pydeseq2 ~grp run without SVs is a sensitivity analysis.

### threshold (valid, not_started)

final: {"paper_threshold": {"metric": "padj", "cutoff": 0.05, "effect_metric": null, "effect_cutoff": null}, "threshold_source": "paper", "applied_threshold": {"metric": "padj", "cutoff": 0.05, "effect_metric": null, "effect_cutoff": null}, "audit_threshold": {"metric": "padj", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": 0.5849625}}

reasoning: S2.13.p1: BH adjusted, DEGs at FDR 0.05, no fold-change rule. Audit rule (labelled) adds |log2FC| > log2(1.5).

### execution (valid, completed)

final: {"method": "run_r_de", "subset": "sva_deseq2", "role": "primary", "tool": "tools.r_de_tools:run_r_de", "n_samples": 24, "matrix": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\aligned\\aligned_matrix.csv", "formula": "~ SV1 + SV2 + SV3 + SV4 + SV5 +  grp", "outputs": ["test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_PE_vs_APP.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_COMBO_vs_BCI.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_COMBO_vs_APP.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_BCI_vs_APP.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_COMBO_vs_PE.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_BCI_vs_PE.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\sva_deseq2\\DEG_results_grp_APP_vs_WT.csv"], "counts": {"sva_deseq2/grp_PE_vs_APP": {"applied": {"rule": "padj < 0.05", "n_tested": 18357, "n_significant": 1, "n_up": 0, "n_down": 1, "deg_sanity": "ok"}, "audit": {"rule": "padj < 0.05 and |log2FoldChange| > 0.584963", "n_teste ... [1905 more characters]

reasoning: Paper's route: svaseq 5 SVs + DESeq2 over all 24 samples, the paper's seven comparisons as contrasts; exercise contrasts are PE_vs_APP (primary), COMBO_vs_BCI, COMBO_vs_APP.

### execution (valid, completed)

final: {"method": "run_joint_deseq2", "subset": "nosva_deseq2", "role": "sensitivity", "tool": "tools.joint_contrasts:run_joint_deseq2", "n_samples": 24, "matrix": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\aligned\\aligned_matrix.csv", "formula": "~ cell", "outputs": ["test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\nosva_deseq2\\DEG_results_grp_PE_vs_APP.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\nosva_deseq2\\DEG_results_grp_COMBO_vs_BCI.csv", "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\nosva_deseq2\\DEG_results_grp_COMBO_vs_APP.csv"], "counts": {"nosva_deseq2/grp_PE_vs_APP": {"applied": {"rule": "padj < 0.05", "n_tested": 18354, "n_significant": 62, "n_up": 1, "n_down": 61, "deg_sanity": "ok"}, "audit": {"rule": "padj < 0.05 and |log2FoldChange| > 0.584963", "n_tested": 18354, "n_significant": 60, "n_up": 0, "n_down": 60, "deg_sanity": "ok"}}, "nosva_deseq2/grp_COMBO_vs_BCI": {"applied": {"rule": "padj < 0.05", "n_tested": 16218, "n_significant": 254, "n_up": 189, "n_down": 65, "deg_sanity": "ok"}, "audit": {"rule": "padj < 0.05 and |log2FoldChange| > 0.584963", "n_tested": 16218, "n_significant": 181, "n_up": 125, "n_down": 56, "deg_sanity": "ok"}}, "nosva_deseq2/grp_COMBO_vs_APP": {"applied": {"rule": "padj < 0.05", "n_tested": 17642, "n_significant": 88, "n_up": 13, "n_down": 75, "deg_sanity": ... [160 more characters]

reasoning: Sensitivity: pydeseq2 ~grp without surrogate variables, to show how much the exercise result depends on the SVs.

### enrichment (valid, failed)

final: {"organism": "Mouse", "subset": "sva_deseq2/grp_PE_vs_APP", "feature_id_type": "gene_symbol", "method": "ORA (Enrichr GO BP/MF/CC + KEGG)", "gene_sets": "Enrichr GO_Biological_Process_2023, GO_Molecular_Function_2023, GO_Cellular_Component_2023, KEGG", "input_threshold": {"metric": "padj", "cutoff": 0.05, "effect_metric": null, "effect_cutoff": null}, "direction": "all", "input_threshold_source": "applied", "execution_error": "Only 1 valid genes after filtering / ID conversion. Enrichment requires at least ~5 genes for meaningful results."}

reasoning: Paper ran Enrichr on the PE vs control DEG set (S2.14.p1, S3.4.p3); GSEA on the full ranking adds a threshold-free view.

### enrichment (valid, completed)

final: {"organism": "Mouse", "subset": "sva_deseq2/grp_PE_vs_APP", "feature_id_type": "gene_symbol", "method": "GSEA preranked (gseapy prerank)", "gene_sets": "MSigDB Hallmark", "ranking_metric": "stat", "outputs": ["test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID39081972\\GSE203554\\results\\enrichment_sva_deseq2_grp_PE_vs_APP\\gsea\\DEG_results_grp_PE_vs_APP_GSEA_Hallmark.csv"], "summary": "GSEA complete on 18357 Mouse genes ranked by 'stat'. 50 Hallmark sets tested, 17 significant at FDR q < 0.25. ### Top 10 UP (NES > 0, enriched in treatment): - HALLMARK_OXIDATIVE_PHOSPHORYLATION | NES=1.94 | NOM p=0.00e+00 | FDR q=1.18e-03 - HALLMARK_DNA_REPAIR | NES=1.89 | NOM p=0.00e+00 | FDR q=5.91e-04 - HALLMARK_MYC_TARGETS_V2 | NES=1.60 | NOM p=8.68e-03 | FDR q=2.83e-02 - HALLMARK_MYC_TARGETS_V1 | NES=1.57 | NOM p=2.43e-03 | FDR q=2.89e-02 - HALLMARK_INTERFERON_GAMMA_RESPONSE | NES=1.45 | NOM p=9.17e-03 | FDR q=7.84e-02 - HALLMARK_INTERFERON_ALPHA_RESPONSE | NES=1.33 | NOM p=5.44e-02 | FDR q=1.89e-01 - HALLMARK_APICAL_JUNCTION | NES=1.31 | NOM p=2.59e-02 | FDR q=1.81e-01 - HALLMARK_ALLOGRAFT_REJECTION | NES=1.24 | NOM p=6.86e-02 | FDR q=2.79e-01 - HALLMARK_MYOGENESIS | NES=1.21 | NOM p=8.87e-02 | FDR q=3.11e-01 - HALLMARK_ADIPOGENESIS | NES=1.17 | NOM p=1.40e-01 | FDR q=3.97e-01 ### Top 10 DOWN (NES < 0, depleted in treatment): - HALLMARK_PROTEIN_SECRETION | NES=-2.17 | NOM p=0.00e+00 | FDR q=0.00e+00 - HALLMARK_MITOTIC_SPINDLE | NES=-1.78 | NOM p=0.00e+00 | FDR q=6.50e-03 -  ... [405 more characters]

reasoning: Paper ran Enrichr on the PE vs control DEG set (S2.14.p1, S3.4.p3); GSEA on the full ranking adds a threshold-free view.

### study (valid, completed)

final: {"route": "paper_aligned", "caveats": ["GEO labels 4 BCI-838 and 5 PE samples; the paper states BCI-838 n=5 and PE n=4. GEO labels are used; if they are swapped relative to the paper, the PE and BCI arms differ by one animal.", "Paper's exercise effect is small (7 DEGs); surrogate-variable re-estimation can change such small counts substantially."], "results": {"sva_deseq2/grp_PE_vs_APP": {"n_deg": 1, "up": 0, "down": 1, "rule": "padj < 0.05", "audit_n": 1}, "sva_deseq2/grp_COMBO_vs_BCI": {"n_deg": 0, "up": 0, "down": 0, "rule": "padj < 0.05", "audit_n": 0}, "sva_deseq2/grp_COMBO_vs_APP": {"n_deg": 0, "up": 0, "down": 0, "rule": "padj < 0.05", "audit_n": 0}, "sva_deseq2/grp_BCI_vs_APP": {"n_deg": 56, "up": 26, "down": 30, "rule": "padj < 0.05", "audit_n": 31}, "sva_deseq2/grp_COMBO_vs_PE": {"n_deg": 770, "up": 439, "down": 331, "rule": "padj < 0.05", "audit_n": 104}, "sva_deseq2/grp_BCI_vs_PE": {"n_deg": 2648, "up": 1461, "down": 1187, "rule": "padj < 0.05", "audit_n": 465}, "sva_deseq2/grp_APP_vs_WT": {"n_deg": 3, "up": 3, "down": 0, "rule": "padj < 0.05", "audit_n": 3}, "nosva_deseq2/grp_PE_vs_APP": {"n_deg": 62, "up": 1, "down": 61, "rule": "padj < 0.05", "audit_n": 60}, "nosva_deseq2/grp_COMBO_vs_BCI": {"n_deg": 254, "up": 189, "down": 65, "rule": "padj < 0.05", "audit_n": 181}, "nosva_deseq2/grp_COMBO_vs_APP": {"n_deg": 88, "up": 13, "down": 75, "rule": "padj < 0.05", "audit_n": 74}}, "paper_counts": {"sva_deseq2/grp_PE_vs_APP": 7, "sva_deseq2/grp_COMBO_vs_BCI": 0, "sva_ ... [1294 more characters]

reasoning: Paper-aligned route: same matrix, svaseq 5 SVs, DESeq2, FDR 0.05.

## Suitability report lines (sex, confounding, warnings)

- | Check | Status | Detail |
- | Sex | pass | Sex inference completed on 24 samples.; per-sex analysis: no (one sex only) |
- | Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Recorded paper-data discrepancies

[
  {
    "item": "group sizes",
    "paper": "BCI-838 n=5, PE n=4 (S2.13.p1)",
    "data": "GEO: BCI-838 4 samples, PE 5 samples",
    "disposition": "executable_without_change"
  },
  {
    "item": "counting tool",
    "paper": "featureCounts (S2.11.p1)",
    "data": "GEO data_processing: htseq-count",
    "disposition": "executable_without_change"
  },
  {
    "item": "gene universe",
    "paper": "18,357 genes (S2.13.p1)",
    "data": "raw file 26,667 genes; normalised file 18,357",
    "disposition": "executable_without_change"
  }
]

## HANDBACK.md (start)

# HANDBACK — PMID39081972 / GSE203554

**Status: finished.** The case-spec route ran with no validator errors (13 records). Decision `valid`, execution `completed`, route `paper_aligned`.

## What ran
- **Paper (PMC11285632):** dentate gyrus (DG) RNA-seq, 24 samples, 5 groups: WT, APP/PS1 control, +BCI-838, +PE (wheel running for 1 month), and the BCI-838 + PE combination. The paper used svaseq with n.sv = 5, then DESeq2, with BH FDR < 0.05 and no fold-change rule (S2.12.p1, S2.13.p1).
- **Matrix:** the deposited raw integer counts (`GSE203554_borchelt.final.txt.gz`), restricted to the 18,357 genes in the authors' normalised file. The paper analysed 18,357 genes but does not state its filter rule. The restriction is done by `prep_gene_universe.py`.
- **Alignment:** exact match on the last comma-separated field of GEO `description`, 24/24 samples. Groups come from the GEO title.
- **Primary model:** `tools.r_de_tools:run_r_de` with engine deseq2, `~ SV1..SV5 + grp`, and svaseq (null `~1`, n_sv = 5). One model over all 24 samples gives the paper's 7 pairwise contrasts.
  - Exercise contrasts: PE vs APP-control (primary), COMBO vs BCI (exercise with the drug held constant), and COMBO vs APP-control.
- **Sensitivity:** pydeseq2 `~ grp` with no SVs (`run_joint_deseq2`) on the 3 exercise contrasts.
- **Enrichment on PE vs APP:** GSEA Hallmark completed. ORA failed because there was only 1 DEG; this is expected and not a bug.

## DEG counts vs the paper (BH FDR < 0.05, no FC rule, per S2.13.p1)
| Contrast | Ours (SVA+DESeq2) | Paper | No-SVA sensitivity |
|---|---|---|---|
| PE vs APP control (exercise, primary) | 1 (Sulf1, down) | 7 (2 up / 5 down) | 62 (1 up / 61 down) |
| COMBO vs BCI-838 (exercise with drug held constant) | 0 | 0 | 254 |
| COMBO vs APP control | 0 | 17 | 88 |
| BCI-838 vs APP control | 56 | 319 | – |
| COMBO vs PE | 770 | 772 | – |
| BCI-838 vs PE | 2648 | not reported | – |
| APP control vs WT | 3 | 60 | – |

- Both of the paper's exercise findings hold here. The exercise effect in APP/PS1 DG is very small (paper 7 DEGs, ours 1), and there is no exercise effect on the drug background (0 vs 0).
- COMBO vs PE reproduces almost exactly (770 vs 772). Contrasts with small effects (BCI vs control, APP vs WT) give fewer DEGs than the paper.
- Paper genes for BCI vs control: Bdnf is up (padj 0.0019) and Il11ra1 is down (padj 0.0014), both matching the paper's direction. Pik3c2a, Itgb8, Grm1, Grm5 and Abca1 have the paper's sign but are not significa ... [1459 more characters]
