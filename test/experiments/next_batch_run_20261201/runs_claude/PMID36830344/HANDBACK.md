# HANDBACK — PMID36830344 / GSE220191

## What ran
- Case-spec route (`case_spec.json`, `python -m tools.case_runner execute`), status **completed**, validator 17 records / 0 errors, suitability `analyzable` (6/6 comparisons).
- Data: the deposited file `GSE220191_4_genes_fpkm_expression.txt.gz` holds both `FPKM.*` and `count.*` blocks; the integer `count.*` block was used (`matrix_column_pattern ^count\.(.+)$`), aligned exactly to metadata `title` (24/24).
- Sex: GEO has no sex field, though the paper used 3M/3F per group (S2.2.p1). `prep_sex_metadata.py` inferred sex from chrY genes (Kdm5d, Eif2s3y, Uty): A, B and C each 3M/3F, D 2M/4F (D1, D5 male). This matches the paper's design for the exercise arms.
- Exercise estimand (paper S2.11.p1): B treadmill (7 wk incremental training + final exhaustive run) vs A sedentary control, rat quadriceps.
- Primary: DESeq2 `~ grp` on all 24 samples, contrast EX vs CON. Secondary (paper's treatment contrasts, not exercise): ACE1 vs EX, ACE2 vs EX from the same model.
- Sensitivity: DESeq2 `~ sex + grp`; limma-trend on log2(CPM+1) for CON+EX (the screen route). Exploratory: per-sex DESeq2 with n=3 vs 3.
- Enrichment on the primary table: ORA (GO/KEGG via Enrichr, mouse libraries for rat) and Hallmark GSEA.

## DEG counts vs paper
Paper threshold (S2.8.p1): FC > 1.5 or FC < 0.667 and raw p < 0.05. Applied as p < 0.05 with up log2FC > 0.5849625 and down log2FC < -0.5842413. The audit rule is BH padj < 0.05 with no FC cutoff.

| Table | Ours (up/down) | Paper (up/down) | Audit padj<0.05 |
|---|---|---|---|
| primary EX vs CON | 574 (360/214) | 346 (221/125) | 78 |
| secondary ACE1 vs EX | 506 (179/327) | 363 (144/219) | 82 |
| secondary ACE2 vs EX | 608 (290/318) | 458 (248/210) | 226 |
| sens_sex EX vs CON | 599 (390/209) | — | 96 |
| sens_limma EX vs CON | 191 (135/56) | — | 4 |
| explor male / female | 1474 / 593 | — | 701 / 33 |

- Our counts run about 1.3–1.7× the paper's.
- The up/down balance matches the paper's in all three paper contrasts: EX vs CON is mostly up, ACE1 vs EX mostly down, ACE2 vs EX roughly even.
- The paper's DE tool is unknown, which probably explains the gap.

Named genes, EX vs CON:
- Slc27a2: log2FC +0.30, p = 0.88. The direction agrees with the paper's "increased" (S4.p6), but the change is not significant.
- Apoc3 (+0.35, p = 0.92) and Lpl (+0.19, p = 0.62): no change.
- Fabp1: p = NA, because DESeq2 flagged a Cook's outlier. Its counts are driven by two samples (A2 = 981, B3 = 1007; the others are 2–72).

The paper's PPAR claim is not reproduced at the transcript level:
- KEGG ORA: PPAR signaling 2/85, adjusted p = 0.79.
- Top ORA terms: IL-17, MAPK and TNF signaling.
- Top GSEA term: TNFA_SIGNALING_VIA_NFKB (positive in EX). This fits an acute exhaustive-exercise stress response.

## Deviations
- The paper does not name its DE software; DESeq2 on the deposited counts is the declared choice. The paper's raw-p rule was kept exactly as the applied threshold.
- Sex was inferred rather than annotated, and used only in the sensitivity and exploratory runs. The primary model is pooled, as in the paper.
- The catgut contrasts were run as secondary tables. They estimate acupoint treatment, not exercise.
- Caveat: tissue was taken after the final exhaustive run, so training effects cannot be separated from acute exhaustion.

## Tool problems
- No blocking problems.
- Minor: pydeseq2 emits `RuntimeWarning: overflow encountered in exp` (`.venv-pdf/Lib/site-packages/pydeseq2/utils.py:1088`) during fitting. It is printed to the console rather than captured in the runner log. Results were unaffected.
- Minor: inspect reports the 48-column mixed file as one matrix (integer_fraction 0.616, type "linear_normalized or estimated_counts"). It does not flag the separate `count.*` block as raw counts; the hint comes only from `column_groups`.
