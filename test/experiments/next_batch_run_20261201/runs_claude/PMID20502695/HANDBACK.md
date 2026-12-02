# HANDBACK: PMID 20502695 / GSE19062

Status: finished (decision valid, execution completed, validator 0 errors). Route: declared_deviation.

## What ran
- Paper (PMC2872670): 18 men, eccentric exercise; biopsies BL, PS (control left leg), 3H, 48H (exercised right leg); Illumina HumanRef-8; paired t-test on log2 ratios, BH FDR < 0.05, no fold-change cutoff (S2.13.p2); E2 vs placebo had no effect so groups were collapsed (S3.4.p1).
- Data: GEO has 16 subjects x 4 time points = 64 arrays. Matrix is non-normalized linear Illumina intensity (probe IDs ILMN_*).
- Prep script `scripts/prep_GSE19062.py`: drops Detection Pval columns and a blank column, relabels `S<n> <T>` by explicit subject number and time label to match the metadata title key, and writes the GPL6255 probe-to-symbol table. It never aligns by position. Alignment was exact on the derived key, 64/64.
- Model: `run_joint_limma`, log2(x+1), `~ subject + time`, one model with three contrasts against BL: H3, H48, PS. Subject is a blocking term.
- Threshold: padj < 0.05 with no effect cutoff, the paper's rule (source `paper_on_deviation_route`).
- No enrichment. The paper used IPA and GoMiner, and the IDs are probes.

## DEG counts vs paper (BH FDR < 0.05, no FC cutoff)
| contrast | ours | paper |
|---|---|---|
| 3H vs BL | 1890 (600 up, 1290 down) | 611 (310 up, 301 down) |
| 48H vs BL | 1633 (989 up, 644 down) | 0 |
| PS vs BL | 0 | not reported |

- Gene checks at 3H (fold changes, probe symbols from GPL6255) agree with Table 5 in direction and size: ATF3 29.2 (paper 28.4), FOS 11.7 (14.8), MYC 11.3 (11.0), HBEGF 7.3 (7.0), DNAJB4 5.9 (6.1), RND3 4.8 (5.4), FOSB 3.4 (3.7). All have padj < 1e-9. STARS, XIRP1 and RCAN1 symbols are absent from the GPL6255 table, so they could not be looked up.
- Our counts differ from the paper's. At 3H we call about 3x more genes. At 48H we call 1633 genes where the paper reports none. Moderated t with subject blocking is more powerful than a plain paired t-test. The paper's normalization is unstated, and its data may have been filtered or normalized differently. The 48H direction also differs: we find ATF3 2.5-fold, ANKRD1 2.9-fold and HMOX1 2.0-fold at 48H, and the paper's RT-PCR also found HMOX1 elevated at 48H (3.5-fold). The paper's "all genes not different at 48H" is not reproduced.
- Among padj < 0.05 genes, 320 (3H) and 235 (48H) also have |FC| > 1.5. The paper used no FC cutoff, so this is only an observation.

## Deviations
1. limma moderated paired model instead of a plain paired t-test.
2. log2(x+1) of non-normalized intensities, with no between-array normalization (array medians are similar). The paper does not state its normalization.
3. 16 subjects in GEO vs 18 in the paper.
4. The exercised right leg is compared with the control left leg, so leg is aliased with exercise. This is the paper's design too, and it is listed in the study caveats.

## Tool problems
- `tools/case_runner.py:155` and `:1018`: `paper_counts` is described as "execution name -> paper's DEG count". For joint executions the comparison silently shows `ours: null` unless the key is `joint/<comparison>`, the table name. A mismatched key is not flagged. I fixed the keys and re-ran.
- `inspect` reported `alignment_keys: []`, and Illumina "Detection Pval" columns and a blank column sit in the matrix. A prep script was needed. There was no spec option to drop columns by pattern; `matrix_column_pattern` could not recode time labels into the metadata's labels.
- Enrichment with probe IDs was not run. The GPL6255 table was kept in `GPL6255_annot.csv`, but there is no spec field for a probe-to-gene mapping.
