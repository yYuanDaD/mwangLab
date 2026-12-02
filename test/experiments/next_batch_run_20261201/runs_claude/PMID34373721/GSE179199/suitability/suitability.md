# Suitability: GSE179199

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 normalized microarray intensity; route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_LOAD_vs_UNL | simple | LOAD (3), UNL (3) | yes |
