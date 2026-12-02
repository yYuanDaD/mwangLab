# Suitability: GSE199465

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log_scale; route: limma; values: normalized_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 18/18 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 47 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_EV_vs_CT_tissue-Gastrocnemius | simple | Gastrocnemius/EV (4), Gastrocnemius/CT (4) | yes |
| grp_CT_vs_HFD_tissue-Gastrocnemius | simple | Gastrocnemius/CT (4), Gastrocnemius/HFD (4) | yes |
| grp_HIIT_vs_CT_tissue-Gastrocnemius | simple | Gastrocnemius/HIIT (4), Gastrocnemius/CT (4) | yes |
| grp_EV_vs_HFD_tissue-Gastrocnemius | simple | Gastrocnemius/EV (4), Gastrocnemius/HFD (4) | yes |
| grp_HIIT_vs_EV_tissue-Gastrocnemius | simple | Gastrocnemius/HIIT (4), Gastrocnemius/EV (4) | yes |
| grp_HIIT_vs_HFD_tissue-Gastrocnemius | simple | Gastrocnemius/HIIT (4), Gastrocnemius/HFD (4) | yes |
| grp_EV_vs_CT_tissue-Liver | simple | Liver/EV (4), Liver/CT (4) | yes |
| grp_CT_vs_HFD_tissue-Liver | simple | Liver/CT (4), Liver/HFD (3) | yes |
| grp_HIIT_vs_CT_tissue-Liver | simple | Liver/HIIT (4), Liver/CT (4) | yes |
| grp_EV_vs_HFD_tissue-Liver | simple | Liver/EV (4), Liver/HFD (3) | yes |
| grp_HIIT_vs_EV_tissue-Liver | simple | Liver/HIIT (4), Liver/EV (4) | yes |
| grp_HIIT_vs_HFD_tissue-Liver | simple | Liver/HIIT (4), Liver/HFD (3) | yes |
| grp_EV_vs_CT_tissue-sWAT | simple | sWAT/EV (4), sWAT/CT (4) | yes |
| grp_CT_vs_HFD_tissue-sWAT | simple | sWAT/CT (4), sWAT/HFD (4) | yes |
| grp_HIIT_vs_CT_tissue-sWAT | simple | sWAT/HIIT (4), sWAT/CT (4) | yes |
| grp_EV_vs_HFD_tissue-sWAT | simple | sWAT/EV (4), sWAT/HFD (4) | yes |
| grp_HIIT_vs_EV_tissue-sWAT | simple | sWAT/HIIT (4), sWAT/EV (4) | yes |
| grp_HIIT_vs_HFD_tissue-sWAT | simple | sWAT/HIIT (4), sWAT/HFD (4) | yes |
