# HANDBACK PMID29416570 (run label PMID29416570)

## What ran
- Spec: `case_spec.json`; `python -m tools.case_runner execute` completed, validator 44 records, 0 errors.
- GSE109475 (sRNA-seq, 24 samples, 9 U/T + 6 D participants), four cases, one per count matrix (miRNA, piRNA, tRNA, rmskGenome; rRNA matrix not analysed). One DESeq2 model per class (`run_joint_deseq2`, `~ subject + grp`, all 24 samples), contrasts Trained-vs-Untrained (primary), Detrained-vs-Untrained, Detrained-vs-Trained. Per-class dynamic CPM filter from the paper (CPM cutoff 0.2/2.7/0.5/2.9 in >=8 samples).
- Threshold: paper FDR < 0.1, no fold-change rule (S3.5.p1); applied padj < 0.1; audit padj < 0.05.
- GSE109474 (RRBS): stopped at `matrix` gate as `manual_review`, not run (reason below).
- No enrichment (piRNA/miRNA/repeat IDs are not gene symbols).

## DEG counts, ours vs paper (FDR<0.1)
| class / contrast | ours | paper |
|---|---|---|
| piRNA T vs U | 1 (down) | 5 |
| piRNA D vs U | 0 | 0 |
| miRNA T vs U / D vs U / D vs T | 0 / 0 / 0 | 0 / 1 / 2 |
| tRNA T vs U / D vs U / D vs T | 0 / 0 / 0 | 0 / 2 / 0 |
| repeats (rmsk) T vs U | 0 | 27 |
| rmsk D vs U / D vs T | 3 / 1 | not stated per contrast (38 total over any pair) |
Paper's piRNA D vs T not given as a count. Our counts are lower everywhere: fewer than the paper in every class with a paper count except where both are 0.

## Deviations
- Method: paper used edgeR GLM (participant + training); we ran DESeq2 with participant blocking (edgeR executor in the runner is two-arm only). Declared deviation (`route: declared_deviation`); DESeq2's BH/Wald is more conservative, likely main reason for the lower counts. Not verified with edgeR.
- Filter: paper applies the CPM cutoff relative to each class's total reads; we used `filter_low_counts` min_cpm on the class matrix (same idea).
- rRNA matrix skipped (not in paper results).
- GSE109474 not analysed: per-CpG methylated-read counts (1.44M rows, feature key = chromosome with 1,443,587 duplicated IDs), companion totalReads and BiSeq-smoothed predictedMeth. Paper estimand is BiSeq cluster DMRs with a patient term (330/303 DMRs at FDR 10%); the methylation route (beta matrix, unique CpG IDs, two arms, no covariates) cannot carry the paired design. It is also methylation, not gene expression.

## Tool problems
- `run_joint_deseq2` rejects `filter_low_counts` when it is placed in `args` (TypeError: unexpected keyword); it works as a sibling of `args` per case-spec.md section 3. The doc table row for the joint executor does not make this clear.
- `matrix.final` as `null` is rejected by the spec validator ("Input should be a valid dictionary") although the doc says gates need only `final`; a refused gate has to carry a dict. Minor doc issue.
- No file:line located (did not read tool source).
