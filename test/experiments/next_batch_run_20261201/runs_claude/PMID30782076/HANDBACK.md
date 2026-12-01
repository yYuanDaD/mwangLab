# HANDBACK — PMID30782076 / GSE115156

**The comparison with the paper rests on the abstract only.** No full text was available. The plan was rebuilt from the PubMed abstract (`abstract_PMID30782076.txt`, efetch) and the GEO series description (`geo_GSE115156_series.txt`).

## What ran
- Route: case spec (`case_spec.json`), then `python -m tools.case_runner execute`. Status `completed`; validator found 12 records and 0 errors.
- Data: `GSE115156_umi_counts.txt.gz`, 32,883 rat Ensembl genes × 8 samples. These are CEL-Seq2 UMI counts (HISAT2 + HTSeq, UMIs deduplicated), all integers.
- Alignment: matrix column `N1-L1` was matched to metadata title `L1N1: Spinal cord` through derived keys N1..T4 (exact match, 8/8). The group letter N/T agrees with the GEO characteristic "without/with training".
- Design: two groups, trained (TR, n=4) vs untrained (UT, n=4). All rats had a T9 hemisection and were sampled 23 days after injury. The animals are independent, so no blocking was needed. Suitability: `analyzable`.
- Method: DESeq2 (pydeseq2 Wald), `~ grp`, alpha 0.05.
- Enrichment: GSEA (Hallmark, rat mapped to mouse gene sets) completed. ORA on up genes was `not_run` because 0 genes passed the threshold.

## DEGs vs paper
| Contrast | Ours (padj<0.05) | Ours, audit (padj<0.05 & \|log2FC\|>1) | Paper |
|---|---|---|---|
| Trained vs untrained | 0 (0 up / 0 down) | 0 | 650 up, >2-fold (GEO summary); no significance rule stated |

- The paper states no significance rule; only a ">2-fold increase" is given, in the GEO summary. The applied threshold is therefore `workflow_default` (BH padj < 0.05, no fold-change cutoff).
- Lowest padj was 0.9996. Only 62 of 12,545 tested genes had raw p < 0.05, which is fewer than the ~627 expected by chance alone. The data show no detectable training effect under a count model.
- Fold change alone: 1,588 genes have log2FC > 1 with no p filter, and 23 also have raw p < 0.05. The paper's 650 most likely comes from a fold-change rule with an expression filter that the abstract does not give. Without the full text this cannot be reproduced exactly.
- Lrrc4 (NGL-2), the paper's headline gene: log2FC +1.22, matching the paper's direction (up in trained). It has very low expression (baseMean 6.6), raw p 0.045 and padj 1.0, so it is not significant.

## Deviations
- The paper's DE method is not stated, so DESeq2 was used as the validated count route (`declared_deviation`).
- The threshold is the workflow default rather than the paper's, because the paper's rule is unstated. Our counts are total DEGs; the paper's 650 counts up-regulated genes only.

## Caveats
- The libraries are very shallow: about 142k–298k UMIs per sample and about 8–10k detected genes. Trained libraries are smaller on average (~176k vs ~242k). This gives n=4 per arm very little power.
- The paper's 36 synapse-related GO genes could not be checked. The abstract does not list them, and ORA could not run with 0 DEGs.

## Tool problems
- None blocking. pydeseq2 printed repeated `RuntimeWarning: overflow encountered in exp` (`.venv-pdf/Lib/site-packages/pydeseq2/utils.py:1088`) during fitting of very-low-count genes. This is benign, and the run completed.
