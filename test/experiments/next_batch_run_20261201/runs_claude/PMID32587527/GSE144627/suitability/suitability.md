# Suitability: GSE144627

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 2 levels; time: 3 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information); grp: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_Post_vs_3hPost_grp-Sedentary | simple | Sedentary/Post (5), Sedentary/3hPost (4) | yes |
| time_3hPost_vs_Pre_grp-Sedentary | simple | Sedentary/3hPost (4), Sedentary/Pre (5) | yes |
| time_Post_vs_Pre_grp-Sedentary | simple | Sedentary/Post (5), Sedentary/Pre (5) | yes |
| time_Post_vs_3hPost_grp-Trained | simple | Trained/Post (5), Trained/3hPost (5) | yes |
| time_3hPost_vs_Pre_grp-Trained | simple | Trained/3hPost (5), Trained/Pre (5) | yes |
| time_Post_vs_Pre_grp-Trained | simple | Trained/Post (5), Trained/Pre (5) | yes |
