# Suitability: GSE110298

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 normalized microarray intensities; route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | tier: 3 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| tier_high_vs_low | simple | high (12), low (11) | yes |
| tier_mod_vs_high | simple | mod (11), high (12) | yes |
| tier_mod_vs_low | simple | mod (11), low (11) | yes |
