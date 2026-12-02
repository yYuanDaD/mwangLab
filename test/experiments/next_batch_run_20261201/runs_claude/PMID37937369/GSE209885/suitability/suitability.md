# Suitability: GSE209885

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log_transformed; route: limma; values: normalized_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 6 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_EX_vs_SED | simple | EX (3), SED (3) | yes |
