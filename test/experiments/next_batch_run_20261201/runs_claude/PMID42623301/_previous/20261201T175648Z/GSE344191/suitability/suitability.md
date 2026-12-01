# Suitability: GSE344191

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | FPKM; route: limma on log2(x+1); count models are not valid; values: unclear |
| Grouping | pass | trt: 2 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 29 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| trt_Ex_vs_Ctr_cohort-Jax | simple | Jax/Ex (5), Jax/Ctr (5) | yes |
| trt_Ex_vs_Ctr_cohort-Tac | simple | Tac/Ex (5), Tac/Ctr (4) | yes |
| trt_Ex_vs_Ctr_cohort-TacATBx | simple | TacATBx/Ex (5), TacATBx/Ctr (5) | yes |
