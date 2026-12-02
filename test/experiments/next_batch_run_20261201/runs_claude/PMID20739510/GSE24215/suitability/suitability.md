# Suitability: GSE24215

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale normalized microarray (log2 intensities, median-baselined); route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | grp: 5 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 10/10 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 50 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_B10_vs_B0 | simple | B10 (10), B0 (10) | yes |
| grp_B40_vs_B0 | simple | B40 (10), B0 (10) | yes |
| grp_I0_vs_B0 | simple | I0 (10), B0 (10) | yes |
| grp_I10_vs_B0 | simple | I10 (10), B0 (10) | yes |
| grp_B40_vs_B10 | simple | B40 (10), B10 (10) | yes |
| grp_I0_vs_B10 | simple | I0 (10), B10 (10) | yes |
| grp_I10_vs_B10 | simple | I10 (10), B10 (10) | yes |
| grp_I0_vs_B40 | simple | I0 (10), B40 (10) | yes |
| grp_I10_vs_B40 | simple | I10 (10), B40 (10) | yes |
| grp_I10_vs_I0 | simple | I10 (10), I0 (10) | yes |
