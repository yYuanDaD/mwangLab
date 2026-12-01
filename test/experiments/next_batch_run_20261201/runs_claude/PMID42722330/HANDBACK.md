# HANDBACK — PMID 42722330 / GSE319401

**Status: finished** (decision `valid`, execution `completed`, route `paper_aligned`; contract validator 14 records, 0 errors).

## What ran
- Paper: swim training in OVX mice post-MI; RNA-seq of whole heart, 2x2 design (AAV9-Empty / AAV9-OE miR-21 x Control / Swim, all MI-3W), n = 6/group (S3.6.p1). Method DESeq (original, Anders & Huber 2010) on HTSeq counts; DEG rule **p < 0.05 and |log2FC| > 0.5** (raw p; S2.12.p1).
- Matrix: `GSE319401_counts_anno.txt.gz` (integer HTSeq counts, 21,878 genes × 23 samples). Aligned exactly on metadata `title` (23/24). GSM9517368 (MOS2039) is in GEO metadata but in no deposited matrix, so MOS n = 5.
- Groups come from the title prefix: MEC = Empty + Control, MES = Empty + Swim, MOC = OE + Control, MOS = OE + Swim. The prefixes match the GEO group column on every row.
- Primary exercise contrast **MES vs MEC** (swim effect, AAV-Empty). Secondary: MOS vs MOC (swim under miR-21 OE), MOS vs MES (miR-21 under swim; the paper's second Fig. 6A contrast), and MOC vs MEC. Each was run with R DESeq 1.38 `nbinomTest`, fitted separately on each pair of groups (`tools.r_de_tools:run_r_de`, engine `deseq1`, `pairwise_fit`), which is the paper's own route.
- Exploratory sensitivity: one pydeseq2 model `~ grp` on all 23 samples, all 6 pairwise comparisons.
- No enrichment, because neither the paper nor the request asks for pathways.

## DEG counts vs paper (paper threshold p < 0.05 & |log2FC| > 0.5)
The paper text gives no DEG totals, so the reference counts below come from the authors' DE tables deposited in GEO.

| Contrast | Ours (DESeq v1) | Authors' GEO table | Note |
|---|---|---|---|
| MES vs MEC (primary, exercise) | 1148 (419 up / 729 down) | 1177 | 1148 shared, 0 only ours; the 29 extra are ±Inf log2FC genes (see problem 1) |
| MOS vs MOC (exercise under miR-21 OE) | 167 | 170 | same cause (3 genes) |
| MOS vs MES | 468 | 479 | 468 shared; 11 ±Inf genes |
| MOC vs MEC | 1155 | 1167 | same cause (12 genes) |

- log2FC correlation with the authors' tables is r = 1.0, and p-values are identical. With the ±Inf genes kept, the counts would be 1177/170/479/1167, an exact reproduction.
- Audit rule (BH padj < 0.05, no FC cutoff): 699 genes for MES vs MEC.
- Exploratory joint DESeq2 gives larger counts (MES vs MEC 1557) because it uses a different test and shared dispersions. It is a sensitivity check only.
- Named genes (S3.6.p1, Fig. 6A):
  - MES vs MEC: all 16 are up with swim at the paper rule. Examples: Sox7 log2FC +0.56 (p 0.0034), Top2a +1.76, Ccna2 +1.71, Mest +1.62.
  - MOS vs MES: 15/16 are down at the paper rule. Igf2 misses (p = 0.051), which matches the authors' own table.

## Deviations
- None on the primary route; method and threshold are the paper's.
- MOS has n = 5 instead of the paper's 6, because MOS2039 was not deposited.
- Raw-p threshold with no multiple-testing correction is applied as the paper states it.
- Caveat: sample ID ranges hint that swim and sedentary Empty animals were collected at different times (MES all 20xx, MEC all 13xx). No batch is documented, so nothing was modelled; this is recorded in the study caveats.

## Tool problems
1. `tools/r_de.R:360` sets every non-finite DESeq v1 log2FoldChange (genes with zero counts in one group) to NA. The threshold step then drops them, so DEG counts fall below the paper's by exactly those genes (29/3/11/12). It should keep ±Inf, or flag them and count them under the effect rule.
2. `tools/case_runner.py:1017`: a single-contrast `run_r_de` execution produces the table name `<execution>/<contrast>`. `paper_counts` / `paper_genes` keyed by the execution name silently returned `"ours": null`, with no warning that the key matched no table, and I needed a second full run to fix it. An unknown key should raise an error or a warning.
3. Runtime: the joint pydeseq2 model across 23 samples × 6 comparisons took most of the ~11 min per `execute`. When it passed the tool's 10-minute foreground limit, it was moved to the background.
