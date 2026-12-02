# Suitability: GSE232700

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | pass | 14/14 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_TP1_PWO_vs_TP1_Pre_sex-F | simple | F/TP1_PWO (5), F/TP1_Pre (5) | yes |
| grp_TP2_PWO_vs_TP1_PWO_sex-F | simple | F/TP2_PWO (5), F/TP1_PWO (5) | yes |
| grp_TP2_Pre_vs_TP1_PWO_sex-F | simple | F/TP2_Pre (5), F/TP1_PWO (5) | yes |
| grp_TP2_PWO_vs_TP1_Pre_sex-F | simple | F/TP2_PWO (5), F/TP1_Pre (5) | yes |
| grp_TP2_Pre_vs_TP1_Pre_sex-F | simple | F/TP2_Pre (5), F/TP1_Pre (5) | yes |
| grp_TP2_Pre_vs_TP2_PWO_sex-F | simple | F/TP2_Pre (5), F/TP2_PWO (5) | yes |
| grp_TP1_PWO_vs_TP1_Pre_sex-M | simple | M/TP1_PWO (5), M/TP1_Pre (5) | yes |
| grp_TP2_PWO_vs_TP1_PWO_sex-M | simple | M/TP2_PWO (5), M/TP1_PWO (5) | yes |
| grp_TP2_Pre_vs_TP1_PWO_sex-M | simple | M/TP2_Pre (5), M/TP1_PWO (5) | yes |
| grp_TP2_PWO_vs_TP1_Pre_sex-M | simple | M/TP2_PWO (5), M/TP1_Pre (5) | yes |
| grp_TP2_Pre_vs_TP1_Pre_sex-M | simple | M/TP2_Pre (5), M/TP1_Pre (5) | yes |
| grp_TP2_Pre_vs_TP2_PWO_sex-M | simple | M/TP2_Pre (5), M/TP2_PWO (5) | yes |
| grp_TP2_PWO_vs_TP2_Pre_sex-F | simple | F/TP2_PWO (5), F/TP2_Pre (5) | yes |
| grp_TP2_PWO_vs_TP2_Pre_sex-M | simple | M/TP2_PWO (5), M/TP2_Pre (5) | yes |
