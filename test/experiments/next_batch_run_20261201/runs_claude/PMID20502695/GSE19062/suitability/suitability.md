# Suitability: GSE19062

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | linear_normalized intensity (non-normalized Illumina bead summary); route: limma on log2(x+1); count models are not valid; values: unclear |
| Grouping | pass | time: 4 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_H3_vs_BL | simple | H3 (16), BL (16) | yes |
| time_H48_vs_BL | simple | H48 (16), BL (16) | yes |
| time_PS_vs_BL | simple | PS (16), BL (16) | yes |
| time_H48_vs_H3 | simple | H48 (16), H3 (16) | yes |
| time_PS_vs_H3 | simple | PS (16), H3 (16) | yes |
| time_PS_vs_H48 | simple | PS (16), H48 (16) | yes |
