# Suitability: GSE220191

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | not_required; sex: candidate_covariate (crossed with the design factors; include if the paper did or PCA shows it) |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 24 samples.; per-sex analysis: yes |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_ACE2_vs_ACE1 | simple | ACE2 (6), ACE1 (6) | yes |
| grp_ACE1_vs_CON | simple | ACE1 (6), CON (6) | yes |
| grp_EX_vs_ACE1 | simple | EX (6), ACE1 (6) | yes |
| grp_ACE2_vs_CON | simple | ACE2 (6), CON (6) | yes |
| grp_EX_vs_ACE2 | simple | EX (6), ACE2 (6) | yes |
| grp_EX_vs_CON | simple | EX (6), CON (6) | yes |
