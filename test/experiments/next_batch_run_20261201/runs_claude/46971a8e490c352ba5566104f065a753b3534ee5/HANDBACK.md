# HANDBACK — GSE68585 / PMID 27518102 (PMC4982681)

**Status: finished** (`summary.csv`: completed, validator 0 errors, route `declared_deviation`)

## What ran
- GEO has no series matrix for GSE68585, and the `_RAW.tar` holds Agilent Feature Extraction files that the tar merger cannot parse. So `prep_soft_matrix.py` builds the 41,093-probe × 20-sample matrix from the per-sample VALUE tables in `GSE68585_family.soft.gz`. Those values are GeneSpring quantile-normalized log2 signal; each probe is shifted to median ≈ 0, and the shift cancels within each probe. The GPL6480 `GENE_SYMBOL` column is added as an annotation column.
- Design: 5 patients × {pre-, post-transplant} × {rest, 30 min post-exercise}. Exercise (`time`: ex vs rest) is the factor. Transplant state (`tx`) is a stratum. Patient (`subject`) is the blocking term.
- Two primary executions use limma `~ subject + time` (paired), one per transplant stratum: `time_ex_vs_rest_preTx` and `time_ex_vs_rest_postTx`. Suitability came back `analyzable`.
- I did not run the resting post- vs pre-transplant contrast (S3.4.2, 612 probes). It measures the effect of transplant, not exercise. I also did not run enrichment, because the request does not ask for pathways and the table rows are probe IDs.

## DEG counts vs paper
The threshold is the paper's own rule: >1.5-fold with nominal P ≤ 0.05 (S3.4.1.p1, S3.4.2.p1), applied as `pvalue <= 0.05` and `|log2FC| > 0.5849625`. Like the paper, these counts are probes.

| Contrast | Ours (up/down) | Paper | Audit: BH FDR < 0.05 |
|---|---|---|---|
| Exercise, pre-transplant | 1663 (937/726) | 1693 | 25 |
| Exercise, post-transplant | 1301 (762/539) | 1176 | 24 |

Table 3 genes (we take the probe with the lowest P; the paper's fold changes and P values are in brackets):
- **Pre-transplant:**
  - NR4A1: FC 3.94, P=0.0023 [3.93, 0.0082]
  - PIM1: 2.06, P=0.011 [2.07, 0.021]
  - EDN1: 2.06, P=0.034 [2.07, 0.047]
  - CDKN1A: 2.42, P=0.034 (A_23_P59210) and 3.59, P=0.049 [2.42 / 3.65]
  - FKBP1A: 1.47, P=0.077 [1.49, 0.075]
- **Post-transplant:**
  - NR4A1: 4.31, P<1e-4 [4.32, 5.1e-5]
  - PIM1: 2.15, P=1e-4 [2.15, 2.1e-4]
  - CDKN1A: 3.64 and 2.39 [3.56 / 2.38]
  - EDN1: 2.33, P=0.017 [2.33]
  - FKBP1A: 1.53, P=0.025 [1.52, 0.028]
  - PRKCB: 0.60, P=0.016 [0.61, 0.022]

Every direction matches the paper, and the fold changes are almost identical. No gene contradicts the paper.

## Deviations
- **Test:** the paper does not name its statistical test or say whether it paired samples (GeneSpring). I used a paired limma moderated t-test, recorded as a declared deviation with the paper's threshold kept.
- **Matrix source:** the matrix comes from the SOFT sample tables, not a series matrix file.
- **Not reproducible:** the healthy-control regressions (Fig 3) and the healthy-control columns of Table 3 use external normative data that is not in GSE68585.
- **Small sample:** n = 5 per stratum. Almost nothing passes FDR, so the paper's nominal-P counts carry a high false-positive share.

## Tool problems
1. `tools/limma_tools.py:115`: when `covariate_columns` is passed as a JSON list (`["subject"]`), it crashes with `AttributeError: 'list' object has no attribute 'strip'`. The case runner's spec validation did not catch this type mismatch. I worked around it by passing the string `"subject"`.
2. `tools/case_runner.py:1024-1032`: when the result table is indexed by probe ID, `paper_gene_check` returns `null` for every paper gene. It does not use the matrix's annotation (`GENE_SYMBOL`) column. I looked up the genes by hand.
3. `tools/geo_tar.py:295` (`no_count_members`): `inspect` cannot parse the Agilent FE `.txt.gz` files (ParserError), and it has no fallback to the VALUE tables in the family SOFT file. Any series without a series matrix needs a hand-written prep script.
