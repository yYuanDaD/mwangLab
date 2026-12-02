# Suitability: GSE117654

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale expression (dCq, signed); route: limma; values: normalized_likely |
| Grouping | pass | time: 4 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_T0_vs_BC | simple | T0 (5), BC (5) | yes |
| time_T120_vs_BC | simple | T120 (5), BC (5) | yes |
| time_T300_vs_BC | simple | T300 (4), BC (5) | yes |
| time_T120_vs_T0 | simple | T120 (5), T0 (5) | yes |
| time_T300_vs_T0 | simple | T300 (4), T0 (5) | yes |
| time_T300_vs_T120 | simple | T300 (4), T120 (5) | yes |
