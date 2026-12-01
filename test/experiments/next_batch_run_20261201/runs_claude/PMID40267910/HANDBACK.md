# HANDBACK — PMID 40267910 / GSE186251

**Status: finished** (decision valid, execution completed, route `declared_deviation`). Contract validator: 15 records, 0 errors.

## What ran
- **Paper.** S8.3.15.p1 and S2.4.p2 (PMC12147847): RNA-seq of skeletal muscle from CD47-/- mice, WT exercise mice (Ex, 8 weeks of treadmill training, S8.3.2.p1) and sedentary WT controls (Con). The paper reports only KEGG enrichment of Ex vs Con DEGs (Fig 3E, AMPK pathway). It gives no DEG count and no threshold. Its method was TopHat2 + Cuffdiff 2.1.1.
- **Data.** `GSE186251_matrix.txt.gz` holds HTSeq integer gene counts (GEO `data_processing`), with 15 columns. The KO1-3 samples are a genotype arm, so they were excluded. The remaining 12 samples (EX 6, SED 6) were aligned exactly on GEO `description`.
- **Primary.** DESeq2 (pydeseq2), `~ grp`, EX vs SED, with BH FDR < 0.05 and no fold-change rule (`workflow_default`, because the paper states no threshold).
- **Sensitivity.** DESeq2 `~ set + grp`. `set` = A (EX_1-3, SED_1-3) vs B (EX_6-8, SED_4-6), taken from the sample numbering. PCA on log2CPM puts 40% of variance on PC1, and PC1 separates set A from set B, not EX from SED. Apoa1 is detected only in set A. The set is balanced (3+3 in each), so it cannot confound the contrast. It is not documented anywhere, so the primary model leaves it out.
- **Enrichment.** Hallmark GSEA and Enrichr ORA (GO/KEGG) on both tables.

## DEG counts vs paper (paper threshold: none stated; applied BH FDR < 0.05)
| Table | Ours | Paper |
|---|---|---|
| grp_EX_vs_SED (primary) | 2 (0 up / 2 down) | not reported |
| grp_EX_vs_SED_setadj (sensitivity) | 13 (6 up / 7 down) | not reported |

- **Primary DEGs (Alb, Ahsg).** Both are liver transcripts and appear only in SED_1, SED_2 and SED_5, so they reflect contamination, not exercise biology.
- **Set-adjusted DEGs.** Il15 tops the list (log2FC +1.36, padj 4e-7). Others include Frzb, Gadd45b and Padi2.
- **Cd47.** The paper reports it lower in Ex (Fig 1E, qPCR). Here it has log2FC -0.11, padj 0.99: same direction, not significant.
- **Paper's Fig 3E (AMPK pathway) is not reproduced.** The primary model has too few DEGs for ORA. The set-adjusted KEGG ORA has no term at adj p < 0.05.
- **GSEA (Hallmark, both models).** Oxidative phosphorylation, fatty-acid metabolism, adipogenesis and TNFa/NF-kB are up in Ex (FDR < 0.001). This is consistent with the paper's mitochondrial/energetics message, but it is not the paper's analysis.

## Deviations
1. DESeq2 was run on HTSeq counts instead of Cuffdiff, because no BAMs or assemblies are deposited.
2. The threshold is the workflow default, because the paper gives none.
3. The set-adjusted sensitivity model was added on top of the paper's design.
4. Age differs: GEO says 12 months; the paper says 14 months, but that statement concerns the KO study.

## Tool problems
- `tools/deseq2_tools.py:192`: `res_df.to_csv(output_file)` writes the gene index without a column name, so the gene column reads back as `Unnamed: 0`. This is cosmetic.
- The `case_runner execute` output lists the samples I excluded on purpose under `exclude_samples_not_aligned`. That label suggests an alignment failure. Their `description` values (SK-K1..3) also don't match the matrix columns (KO1..3).
- The ORA on the primary table is recorded as failed ("Only 2 valid genes"). That is expected behaviour, not a bug.
