# HANDBACK — PMID36399890 / GSE175390

**Comparison with the paper rests on the abstract only.** No full text was available; the evidence is the PubMed abstract (efetch, saved as `abstract_PMID36399890.txt`) and the GEO series record of GSE175390. The abstract states no DEG threshold, gives no DEG counts and names no miRNAs.

## What ran
- `case_runner inspect GSE175390` downloaded the series. The series has no matrix file: `_RAW.tar` holds only CEL files, so inspect returned `matrices: []`.
- Matrix: `prep_soft_matrix.py` builds `data/GSE175390/GSE175390_soft_rma_signal.csv` from the 24 GSM SOFT sample tables. These hold the submitter's TAC 4.0 "rma-dabg chp Signal" (log2 RMA). The 1250 probe sets were mapped to GPL21572 transcript names. I dropped 22 spike-ins and 10 copies of the 5.8S rRNA control, which leaves 1218 rat probe sets (728 mature miRNA, 490 stem-loop). Four stem-loops have two probe sets each (`_st` and `_x_st`); those rows are named `name|probeset`.
- Design: 2 × 4 factorial, sedentary (SED) vs exercised (EX) at 8/12/18/24 months, female rats, n=3 per cell, a different animal in every array.
  - Alignment matched exactly on GSM IDs, 24/24.
  - Suitability verdict: analyzable.
- Method: one limma cell-means model `~ 0 + C(cell)` over all 24 arrays (`tools.multigroup_tools:run_multigroup_analysis`). It gives EX vs SED within each age, plus the age-averaged exercise effect as a secondary result. No blocking: every array is an independent animal and no batch is recorded.
- Threshold: `workflow_default`, BH padj < 0.05 with no fold-change cutoff, because the paper's threshold is unknown. Audit rule: raw p < 0.05 and |log2FC| > 1 (TAC's common default), reported for audit only.
- The decision-contract validator reported 0 errors. Enrichment was not run: the IDs are miRNA names, not gene symbols.

## DEG counts vs the paper (paper threshold: not stated in the abstract)
| Contrast (EX vs SED) | padj<0.05 (up/down) | audit p<0.05 & \|log2FC\|>1 | Paper |
|---|---|---|---|
| 8 months | 101 (94/7) | 72 | not reported in abstract |
| 12 months | 34 (7/27) | 36 | not reported |
| 18 months | 119 (23/96) | 86 | not reported |
| 24 months | 5 (5/0) | 20 | not reported |
| average over ages (secondary) | 57 (34/23) | 12 | not reported |

The abstract only says that "a set of miRNAs changed their expression with exercise." That is qualitatively consistent with these results, but no quantitative comparison is possible.

## Deviations
- The route is `declared_deviation`. The paper's analysis (TAC 4.0, presumably limma/ANOVA with pairwise group comparisons) is inferred, not documented.
- I used one cell-means model with variance pooled across all 8 groups, not separate pairwise TAC comparisons.
- Control probe sets were removed before fitting.
- The per-age contrasts are my reading of "miRNA expression during the lifespan" combined with the GEO design. The abstract does not spell them out.
- n=3 per cell, so every per-age contrast has low power.

## Tool problems
- `tools/case_runner inspect` does not fall back to GSM SOFT sample tables when a series deposits no matrix and only CEL files. The merge step reports `no_supported_members` (`tools/geo_tar.py:189`), and the case cannot run without a hand-written prep script. Arrays processed by the submitter, like this one, are common.
- GPL21572 transcript names are not unique: stem-loops with `_x_st` duplicates, and the 5.8S rRNA probe copies. A naive probe-to-name mapping fails. The prep script handles this; no repository tool does.
