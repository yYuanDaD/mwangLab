# Suitability: GSE203554

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 5 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | pass | 10/10 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 24 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_BCI_vs_APP | simple | BCI (4), APP (5) | yes |
| grp_COMBO_vs_APP | simple | COMBO (5), APP (5) | yes |
| grp_PE_vs_APP | simple | PE (5), APP (5) | yes |
| grp_WT_vs_APP | simple | WT (5), APP (5) | yes |
| grp_COMBO_vs_BCI | simple | COMBO (5), BCI (4) | yes |
| grp_PE_vs_BCI | simple | PE (5), BCI (4) | yes |
| grp_WT_vs_BCI | simple | WT (5), BCI (4) | yes |
| grp_PE_vs_COMBO | simple | PE (5), COMBO (5) | yes |
| grp_WT_vs_COMBO | simple | WT (5), COMBO (5) | yes |
| grp_WT_vs_PE | simple | WT (5), PE (5) | yes |
