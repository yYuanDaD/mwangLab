# Suitability: GSE243228

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 RMA microarray intensities; route: limma; values: normalized_likely |
| Grouping | pass | trt: 2 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 2/2 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| trt_EX_vs_SED_sex-Female | simple | Female/EX (3), Female/SED (3) | yes |
| trt_EX_vs_SED_sex-Male | simple | Male/EX (3), Male/SED (3) | yes |
