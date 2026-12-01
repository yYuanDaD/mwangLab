# Suitability: GSE319401

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference completed on 23 samples.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_MES_vs_MEC | simple | MES (6), MEC (6) | yes |
| grp_MOC_vs_MEC | simple | MOC (6), MEC (6) | yes |
| grp_MOS_vs_MEC | simple | MOS (5), MEC (6) | yes |
| grp_MOC_vs_MES | simple | MOC (6), MES (6) | yes |
| grp_MOS_vs_MES | simple | MOS (5), MES (6) | yes |
| grp_MOS_vs_MOC | simple | MOS (5), MOC (6) | yes |
