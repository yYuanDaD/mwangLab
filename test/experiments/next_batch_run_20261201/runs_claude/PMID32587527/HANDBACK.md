# HANDBACK PMID32587527 (GSE144627) — finished

## What ran
Case-spec route (`case_spec.json`, `python -m tools.case_runner execute`), validator: 18 records, 0 errors. Raw exceRpt miRNA counts (783 miRNAs x 29 libraries), human plasma exosomes, aligned exactly on `description` (29/29). 29 of the paper's 30 libraries are in GEO (S80_3hPost absent).
Method: DESeq2 (pydeseq2) per comparison, as in the paper (S2.12.p1).
- Baseline Trained vs Sedentary at Pre, unpaired (associational, cross-sectional).
- Within-group Post vs Pre and 3hPost vs Pre, four contrasts:
  - **primary:** subject-blocked (`~ subject + time`), a declared deviation;
  - **sensitivity:** unpaired, which is likely what the paper did (pairing not stated).
Suitability verdict: analyzable (6/6 comparisons). No enrichment (the paper's IPA/miRDB analysis is not reproducible from the tools).

## Threshold
Paper (S2.12.p1): Wald p <= 0.05 and |log2FC| >= 1, no multiplicity correction. Applied the same rule (pvalue 0.05, effect 1.0, inclusive). Audit: BH padj < 0.05 gives 0 hits in every table.

## DEG counts vs paper (up/down)
| Contrast | Paper | Unpaired (ours) | Subject-blocked (ours) |
|---|---|---|---|
| Trained vs Sedentary, Pre | 4 (3/1) | 3 (2/1) | n/a |
| Trained Post vs Pre | 7 (3/4) | 1 (0/1) | 5 (5/0) |
| Trained 3hPost vs Pre | 8 (5/3) | 4 (2/2) | 6 (3/3) |
| Sedentary Post vs Pre | 9 (8/1) | 7 (6/1) | 8 (7/1) |
| Sedentary 3hPost vs Pre | 4 (0/4) | 3 (0/3) | 2 (0/2) |

Baseline gene check: miR-486-5p (log2FC 2.28, p 0.033) and miR-215-5p (2.80, p 0.017) are called up in trained as in the paper. miR-941 (2.54, p 0.067) and miR-151b (-3.09, p 0.051) have the paper's direction but just miss p <= 0.05. miR-1247-5p is an extra down hit.

## Deviations and caveats
- Subject blocking is added for the primary time contrasts; the paper does not state pairing. The unpaired fits are kept as the paper-aligned sensitivity. Counts differ from the paper in both.
- The route is `declared_deviation`. Counts are exploratory-scale (n=5 per group, 4 subjects for sedentary 3hPost).
- The paper's exact normalization, pre-filtering and count tables are unknown. No low-count filter was applied; this probably explains the gap in the trained Post vs Pre count (1 vs 7).
- There is no non-exercise control arm (paper S4.p8), so the time contrasts show acute exercise vs own baseline with a diet/time confound. The baseline contrast is associational.
- No raw-p results survive BH correction in any contrast.

## Tool problems
- pydeseq2 emits "overflow encountered in exp" RuntimeWarnings (`.venv-pdf/Lib/site-packages/pydeseq2/utils.py:1088`) on sparse miRNA rows; results still completed.
- `padj` is ~0.9995 for every miRNA at baseline. This is expected with weak signal at n=5, but it is unlike the paper's reliance on raw p.
- Nothing else failed. I did not record file:line in `tools/` because there were no tool errors.
