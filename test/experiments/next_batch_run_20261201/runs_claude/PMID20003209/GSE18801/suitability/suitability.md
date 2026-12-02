# Suitability: GSE18801

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | RMA log2; route: limma; values: normalized_likely |
| Grouping | pass | grp: 3 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_ISO_vs_SED | simple | ISO (3), SED (3) | yes |
| grp_SWIM_vs_ISO | simple | SWIM (3), ISO (3) | yes |
| grp_SWIM_vs_SED | simple | SWIM (3), SED (3) | yes |
