# Suitability: GSE164873

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 normalized expression (voom log2-CPM, quantile normalized); route: limma(-trend) on log-CPM (log2(CPM+1) when linear); count models are not valid; values: normalized_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; sex: candidate_covariate (crossed with the design factors; include if the paper did or PCA shows it); phv: candidate_covariate (crossed with the design factors; include if the paper did or PCA shows it); sex: omit (makes the design rank deficient); phv: omit (makes the design rank deficient) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: gene x sample CPM or log-CPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_Fit_vs_Unfit | simple | Fit (12), Unfit (15) | yes |
