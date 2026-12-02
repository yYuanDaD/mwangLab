# Suitability: GSE201202

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 RMA microarray intensities; route: limma; values: normalized_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; characteristics_ch1.4.donor mice: omit (one sample per subject per factor level set: an identifier, not a block); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_RT_vs_RS | simple | RT (6), RS (6) | yes |
