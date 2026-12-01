# HANDBACK — PMID42450348 / GSE299436

## What ran
- Case-spec route (`case_spec.json`, `python -m tools.case_runner execute`). The validator returned 11 records and 0 errors. Status: completed, route `paper_aligned`.
- Data: `GSE299436_raw_counts_all_samples.txt.gz`. These are integer raw counts: 32,754 rat Ensembl genes × 16 samples of male F344 rat hippocampus, 4 per group (Young/Old × ET/SED).
- Alignment: exact match on the processed-file column name stated in the GEO `description` field (16/16). Age and treatment come from the GEO characteristics fields.
- **Primary (paper-aligned):** old exercise-trained (ET) vs old sedentary (SED), 4 vs 4 (TAB1). Method: DESeq2 (pydeseq2) `~ trt`, keeping genes with ≥10 counts in ≥2 samples (S4.3.p3), no covariates (S4.3.p4). 15,260 genes kept.
- **Exploratory:** the same route in young animals (young ET vs young SED). The paper does not use this contrast.
- No enrichment: the paper does not run per-dataset pathway analysis.

## DEG counts vs paper
The paper gives no per-dataset DEG threshold or count. Each dataset's full DE table (nominal p and log2FC) goes into a signed-z Stouffer aggregation (S4.3.p3, S4.4.p3). So the applied rule is the workflow default: BH padj < 0.05 with no fold-change cutoff. Nominal p < 0.05 is reported only as an audit count.

| Contrast | padj<0.05 (up/down) | nominal p<0.05 | Paper |
|---|---|---|---|
| Old ET vs Old SED (primary) | 3106 (1498/1608) | 4701 | not reported |
| Young ET vs Young SED (exploratory) | 3184 (1565/1619) | 4918 | not used |

Direction check against the paper's cross-study modules (S2.2.p2), in the old contrast:
- **M2 representatives (paper: lower in exercise datasets):** Wfikkn2 −1.37, Togaram2 −1.71, Adamtsl4 −1.30 and Slc2a12 −0.71 (log2FC) are all down at padj < 0.01. Id1 is −0.31 (padj 0.052). This agrees with the paper.
- **M1 representatives (Adgrl4, Zfp40, Aim2, Serinc3):** not significant. Mpeg1 is absent after the filter.

## Deviations
- pydeseq2 was used instead of Bioconductor DESeq2.
- The threshold is `workflow_default` because the paper has none.

## Caveats
- PC1 explains about 50% of the variance (log2 CPM) and separates ET from SED in both ages. Each stratum has about 3,100 padj-significant genes, which is unusually many for hippocampal exercise with n = 4. GEO has no batch field, so a processing or sequencing batch aligned with treatment cannot be ruled out. This is recorded in the study caveats.
- With 4 vs 4 per arm, power is low.

## Tool problems
- None blocking.
- The runner looked up the paper's gene symbols directly in a table indexed by rat Ensembl IDs, and the symbol mapping is not visible in the run summary.
- The suitability report does not flag the large treatment-aligned PC1 as a possible batch. That check had to be done by hand.
