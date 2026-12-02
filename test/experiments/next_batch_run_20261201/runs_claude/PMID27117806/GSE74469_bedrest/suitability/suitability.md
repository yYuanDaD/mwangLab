# Suitability: GSE74469_bedrest

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 RMA microarray intensities (ncRNA array, Affymetrix miRNA 4.1, GPL19117); route: limma; values: normalized_likely |
| Grouping | pass | time: 2 levels |
| Covariance | pass | not_required; subject: omit (one sample per subject per factor level set: an identifier, not a block); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_Post_vs_Pre_cond-HAMB | simple | HAMB/Post (10), HAMB/Pre (10) | yes |
| time_Post_vs_Pre_cond-HBR | simple | HBR/Post (12), HBR/Pre (12) | yes |
| time_Post_vs_Pre_cond-NBR | simple | NBR/Post (12), NBR/Pre (12) | yes |
