# Suitability: GSE220181_AEX_DTR

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | time: 3 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | partial | 1/6 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 15 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_d1_vs_d0_geno-neg | simple | neg/d1 (3), neg/d0 (3) | yes |
| time_d7_vs_d0_geno-neg | simple | neg/d7 (2), neg/d0 (3) | no |
| time_d7_vs_d1_geno-neg | simple | neg/d7 (2), neg/d1 (3) | no |
| time_d1_vs_d0_geno-pos | simple | pos/d1 (3), pos/d0 (2) | no |
| time_d7_vs_d0_geno-pos | simple | pos/d7 (2), pos/d0 (2) | no |
| time_d7_vs_d1_geno-pos | simple | pos/d7 (2), pos/d1 (3) | no |
