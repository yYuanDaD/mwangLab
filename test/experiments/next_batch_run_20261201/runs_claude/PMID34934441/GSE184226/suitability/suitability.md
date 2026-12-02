# Suitability: GSE184226

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale array; route: limma; values: normalized_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 7/7 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_OVXEX_vs_OVX | simple | OVXEX (3), OVX (3) | yes |
| grp_OVX_vs_SHAM | simple | OVX (3), SHAM (3) | yes |
| grp_SHAMEX_vs_OVX | simple | SHAMEX (3), OVX (3) | yes |
| grp_OVXEX_vs_SHAM | simple | OVXEX (3), SHAM (3) | yes |
| grp_SHAMEX_vs_OVXEX | simple | SHAMEX (3), OVXEX (3) | yes |
| grp_SHAMEX_vs_SHAM | simple | SHAMEX (3), SHAM (3) | yes |
| grp_OVXEX_vs_SHAMEX | simple | OVXEX (3), SHAMEX (3) | yes |
