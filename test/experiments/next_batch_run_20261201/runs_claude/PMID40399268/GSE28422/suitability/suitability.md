# Suitability: GSE28422

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale array (MAS5 linear intensities, GPL570); route: limma; values: unclear |
| Grouping | pass | tp: 4 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 12/12 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 110 samples.; per-sex analysis: yes |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| tp_T2_vs_T1_age-Old | simple | Old/T2 (12), Old/T1 (12) | yes |
| tp_T3_vs_T1_age-Old | simple | Old/T3 (12), Old/T1 (12) | yes |
| tp_T4_vs_T1_age-Old | simple | Old/T4 (12), Old/T1 (12) | yes |
| tp_T3_vs_T2_age-Old | simple | Old/T3 (12), Old/T2 (12) | yes |
| tp_T4_vs_T2_age-Old | simple | Old/T4 (12), Old/T2 (12) | yes |
| tp_T4_vs_T3_age-Old | simple | Old/T4 (12), Old/T3 (12) | yes |
| tp_T2_vs_T1_age-Young | simple | Young/T2 (16), Young/T1 (15) | yes |
| tp_T3_vs_T1_age-Young | simple | Young/T3 (15), Young/T1 (15) | yes |
| tp_T4_vs_T1_age-Young | simple | Young/T4 (16), Young/T1 (15) | yes |
| tp_T3_vs_T2_age-Young | simple | Young/T3 (15), Young/T2 (16) | yes |
| tp_T4_vs_T2_age-Young | simple | Young/T4 (16), Young/T2 (16) | yes |
| tp_T4_vs_T3_age-Young | simple | Young/T4 (16), Young/T3 (15) | yes |
