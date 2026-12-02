# Suitability: GSE109657

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 expression (microarray, per-probe median-centred); route: limma; values: normalized_likely |
| Grouping | pass | time: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference completed on 22 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_post_vs_pre | simple | post (11), pre (11) | yes |
