# Suitability: GSE68161

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale array intensity (log2 MAS5 signal, gene-level); route: limma on log2 intensities; values: normalized_likely |
| Grouping | pass | grp: 2 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 1/1 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference completed on 14 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: protein x sample intensity matrix (LFQ / TMT reporter); sample annotation. fields: sample ID; group / condition; TMT plex / batch; subject ID for repeated samples |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_EX_vs_SED | simple | EX (7), SED (7) | yes |
