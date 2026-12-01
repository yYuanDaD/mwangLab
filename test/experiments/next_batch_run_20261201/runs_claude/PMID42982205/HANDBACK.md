# HANDBACK — PMID42982205 / GSE343656

**The comparison with the paper rests on the abstract only.** No full text was available. The study map comes from the PubMed abstract (E-utilities efetch, saved as `pubmed_abstract.txt`) and the GEO series summary and overall_design. The abstract gives no DEG counts, no named genes, no DE method and no numeric threshold.

## What ran
- Route: case spec (`case_spec.json`) → `python -m tools.case_runner execute`. Status `completed`; the validator recorded 15 records with 0 errors. It was executed twice: the second run only added study caveats, and the first attempt is in `_previous/`.
- Data: `GSE343656_All_gene_count.csv`, 21,652 Ensembl genes × 54 libraries. The values are 100% integers, so the matrix was treated as raw counts. Samples were aligned by exact match of `title` (54/54). `grp` and `region` were parsed from the title.
- Design: 6 groups (C lean control, M obese sedentary, HA, LA, HR, LR) × 3 regions (hipp, cebr, cebe), with n=3 mice per cell. Regions were analysed as strata. Each mouse contributes one sample per region, so no blocking was needed within a region. The suitability report rated 45/45 comparisons analysable.
- Primary analysis (exercise effect): one DESeq2 model `~ grp` per region (`run_joint_deseq2`). Each exercise arm was compared with M, the obese non-exercise reference named in GEO. M vs C (the obesity effect) was run as a secondary comparison.
- Secondary analysis (the paper's Mode × Intensity factorial): limma on log2(CPM+1) with `~ 0 + C(grp)` per region. Contrasts:
  - interaction: (HA−LA) − (HR−LR)
  - mode main effect: aerobic vs resistance
  - intensity main effect: high vs moderate
- No enrichment was run, because the abstract reports no pathways.

## DEG counts
Threshold: the workflow default, BH padj < 0.05 with no fold-change rule. The abstract says only "FDR-significant" and gives no cutoff.

| Comparison | hipp | cortex | cerebellum |
|---|---|---|---|
| HA vs M | 1130 | 252 | 112 |
| LA vs M | 5913 | 284 | 64 |
| HR vs M | 426 | 62 | 132 |
| LR vs M | 5941 | 281 | 103 |
| M vs C (obesity) | 4614 | 1043 | 343 |
| Mode × Intensity interaction (limma) | 1983 | 131 | 261 |
| Mode main effect (limma) | 3261 | 100 | 152 |
| Intensity main effect (limma) | 7399 | 261 | 112 |

Paper counts: not available, because the abstract gives none.

Qualitative agreement with the abstract:
- Agrees: there are significant effects of mode, intensity and their interaction, and the hippocampus differs most.
- Contradicts: the abstract says no FDR-significant obesity DEGs are shared by all three regions. Here 49 genes are padj<0.05 in all three regions. That falls to 7 genes with |log2FC| > 0.585 and 1 gene with |log2FC| > 1. The paper probably used a stricter rule or a different method. This is recorded in the study caveats.

## Deviations
- The paper's DE method and threshold are unknown, so the workflow default was used. The route is recorded as `declared_deviation`.
- The factorial was fitted with limma on log2(CPM+1), because the DESeq2 executor refuses interaction contrasts.
- The abstract's 3-way Mode × Intensity × Region joint analysis was not reproduced. It needs mouse blocking crossed with region.
- Caveats:
  - n=3 per cell.
  - The hippocampus counts are very large. Hippocampus libraries cluster tightly by group, which may point to a group-wise processing batch that GEO does not record.
  - LAhipp_1 is a mild outlier (r 0.967–0.99 with the other samples). It was kept.

## Tool problems
- `tools/geo_tools.py:30`/`:36`: GEO metadata text is mojibake (`鈭80掳C` for "−80°C" in `extract_protocol_ch1`). This is likely the SOFT file being decoded with the Windows GBK locale on the way into `_metadata.csv`. It is cosmetic here.
- `case_runner` summary/finish: `headline_table` is simply the first table (`ex_hipp/grp_HA_vs_M_region-hipp`), and the top-level `n_deg` = 1130 reflects only that table. Also, `control` is blank and `treatment` concatenates the contrast names in multi-contrast cases. This can mislead anyone reading `summary.csv` alone.
- No executor failures.
