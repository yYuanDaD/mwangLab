# Suitability: case_01

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | beta; route: limma on M-values |
| Grouping | pass | grp: 3 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | pass | 4/4 comparisons have >= 3 per group |
| Required data | - | files: CpG x sample beta (or M-value) matrix; sample annotation. fields: sample ID; group / condition; array batch / slide; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_oldsed_vs_oldex | simple | oldsed (5), oldex (5) | yes |
| grp_oldex_vs_young | simple | oldex (5), young (5) | yes |
| grp_oldsed_vs_young | simple | oldsed (5), young (5) | yes |
| grp_oldex_vs_oldsed | simple | oldex (5), oldsed (5) | yes |
