# Suitability: GSE335793_by_arm

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 SST-RMA microarray signal; route: limma; values: normalized_likely |
| Grouping | pass | arm: 2 levels; time: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); sex: candidate_covariate (crossed with the design factors; include if the paper did or PCA shows it); arm: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model); sex: omit (makes the design rank deficient) |
| Sample size | pass | 5/5 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| arm_SIT_vs_CON_time-post | simple | post/SIT (12), post/CON (6) | yes |
| arm_SIT_vs_CON_time-pre | simple | pre/SIT (12), pre/CON (6) | yes |
| time_post_vs_pre_arm-CON | simple | CON/post (6), CON/pre (6) | yes |
| time_post_vs_pre_arm-SIT | simple | SIT/post (12), SIT/pre (12) | yes |
| arm_time_SIT_post_vs_CON_pre | interaction | SIT/post (12), CON/post (6), SIT/pre (12), CON/pre (6) | yes |
