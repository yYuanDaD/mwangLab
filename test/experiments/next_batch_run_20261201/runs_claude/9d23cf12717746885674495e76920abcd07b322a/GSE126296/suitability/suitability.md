# Suitability: GSE126296

Verdict: **partially_analyzable**; check: sex

| Check | Status | Detail |
|---|---|---|
| Data type | pass | linear intensity (PLIER signal, microarray); route: limma on log2 intensities; values: unclear |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | mismatch | Sex inference completed on 28 samples.; mismatch: GSM3595769; per-sex analysis: yes |
| Required data | - | files: protein x sample intensity matrix (LFQ / TMT reporter); sample annotation. fields: sample ID; group / condition; TMT plex / batch; subject ID for repeated samples |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_post_vs_pre | simple | post (14), pre (14) | yes |
