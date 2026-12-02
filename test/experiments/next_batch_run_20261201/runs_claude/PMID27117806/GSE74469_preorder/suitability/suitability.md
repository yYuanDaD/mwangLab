# Suitability: GSE74469_preorder

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 RMA microarray intensities (ncRNA array, Affymetrix miRNA 4.1, GPL19117); route: limma; values: normalized_likely |
| Grouping | pass | order: 3 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| order_T2_vs_T1 | simple | T2 (13), T1 (12) | yes |
| order_T3_vs_T1 | simple | T3 (9), T1 (12) | yes |
| order_T3_vs_T2 | simple | T3 (9), T2 (13) | yes |
