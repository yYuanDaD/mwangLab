# Suitability: GSE208205

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 18 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_EX_vs_SED_ct-all | simple | all/EX (3), all/SED (3) | yes |
| grp_EX_vs_SED_ct-immune | simple | immune/EX (3), immune/SED (3) | yes |
| grp_EX_vs_SED_ct-tumor | simple | tumor/EX (3), tumor/SED (3) | yes |
