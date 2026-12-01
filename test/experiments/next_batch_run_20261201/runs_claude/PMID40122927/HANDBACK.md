# HANDBACK — PMID40122927 / GSE309457

**Status: finished** (route `declared_deviation`; validator 13 records, 0 errors)

## What ran
- Paper: voluntary wheel exercise in chronic-MPTP male C57BL/6J mice; RNA-seq of substantia nigra, 3 MPTP vs 3 MPTP+PE, HTSeq + DESeq2 (S4.9.p1); Fig. 3A volcano for MPTP vs MPTP+PE with Alox12 down (S2.3.p1).
- GEO GSE309457: 9 samples, M (MPTP), P (MPTP+PE), V (vehicle), n=3 each; the only matrix is `GSE309457_gene_sample_FPKM.txt.gz` (Ensembl IDs).
- Matrix decision: **FPKM** (file name, the `_FPKM_stat` bin file, ~75% non-integer values, column sums ~3.3e5). GEO `data_processing` says "raw counts", but the values show that is wrong. The paper's DESeq2-on-counts route is blocked.
- Method: limma (eBayes) on log2(FPKM+1), `~ grp`, reference M.
  - `joint`: one model on all 9 samples. Planned contrast is `grp_P_vs_M` (exercise effect). `grp_V_vs_M` and `grp_V_vs_P` are exploratory; the latter is not an exercise estimand because MPTP is confounded.
  - `sens_P_vs_M_6samples`: two-arm fit on only the 6 samples the paper describes.
- Threshold: the paper states no RNA-seq DEG threshold, so `workflow_default` (BH padj < 0.05, no FC cutoff) was used. The audit threshold is raw p < 0.05, matching the paper's general "P<0.05" rule (S4.17.p1), which is for t-test/ANOVA assays.
- Enrichment on `joint/grp_P_vs_M`: Hallmark GSEA completed. Top positive (up with exercise): MYC_TARGETS_V1 (NES 2.11, FDR 0), OXPHOS (NES 1.49, FDR 0.044). ORA failed because there were only 3 DEGs (2 valid after ID conversion). That is expected, not a tool bug. The paper's GO/KEGG on lipid oxidation and iron binding is not directly comparable.

## DEG counts vs paper
| Table | padj<0.05 (applied) | raw p<0.05 (audit) | Paper |
|---|---|---|---|
| joint/grp_P_vs_M (primary) | 3 (0 up / 3 down) | 1508 | count not reported (volcano only) |
| sens_P_vs_M_6samples | 0 | 1444 | — |
| joint/grp_V_vs_M (exploratory, MPTP effect) | 3 | 1650 | — |
| joint/grp_V_vs_P (exploratory) | 0 | 2120 | — |

- Paper gene Alox12 (P vs M): log2FC −0.13 (down, **same direction as the paper**), p = 0.0054, padj = 0.81 (joint); p = 0.021 in the 6-sample fit. It is very lowly expressed (mean log2 ≈ 0.2). It is significant only by raw p, not FDR.
- 2 of the 3 padj-significant genes (ENSMUSG00000015437, ENSMUSG00000095780) are near-zero genes with exactly 0 in every P and V sample. These are low-expression, zero-variance artefacts; no low-expression filter was applied to the FPKM matrix. ENSMUSG00000039323 (log2FC −0.77) is the only robust hit, and it is equally lower in V vs M, so it reflects the MPTP state rather than exercise specifically.

## Deviations
1. limma on log2(FPKM+1) replaces DESeq2 on HTSeq counts, because counts were not deposited (only SRA PRJNA1332253).
2. The primary model includes the 3 vehicle samples that the paper does not describe as sequenced. A 6-sample sensitivity fit was run as well.
3. Threshold is the workflow default because the paper gives none. The paper's DEG count is unknown, so no count comparison is possible.
4. Platform: the paper says HiSeq, GEO says NovaSeq 6000. This does not affect the analysis.

## Tool problems
- `tools/case_runner.py` (finish record): `n_contrasts` = 2 and `treatment` lists only the contrasts declared in `design.final.contrasts`, while `comparisons: "all"` produced a third table (`grp_V_vs_P`). The record undercounts the tables that ran. A spec-side mismatch made this possible, but the runner did not flag it.
- DEG tables for Ensembl-ID matrices carry no gene-symbol column, so paper gene lookup and reading top hits need a manual ID mapping. The runner's `paper_gene_check` did resolve Alox12, so a mapping exists internally but is not written to the tables.
- There is no low-expression filter option for FPKM inside a joint limma execution unless `filter_low_counts` `min_value` is set per execution. I did not set it, so zero-variance near-zero genes reach the top (see above). This is my omission, noted for the reviewer.
- Data issue, not a tool issue: GEO `data_processing` mislabels the FPKM file as "raw counts". Inspect's candidate `linear_normalized or estimated_counts` was correct but did not resolve the ambiguity; the decision came from the values.
