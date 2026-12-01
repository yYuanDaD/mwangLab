# HANDBACK — PMID42623301 / GSE344191

**Status: finished** (decision valid, execution completed; route `declared_deviation`). Validator: 12 records, 0 errors.

## What ran
- Paper: Exercise Modulates Microbial Metabolites and Induces Stromal Remodeling in Pancreatic Cancer (PMC13589411). RNA-seq = orthotopic KPC-4662 tumors (S2.9.p1, S3.4.p1). The paper reports DEGs for Ex vs Ctr **within Tac** and **within TacATBx** mice.
- Data: the only deposited matrix is `GSE344191_abundance.fpkm.txt.gz` (Cufflinks 2.0.2 FPKM, 23,402 genes x 29 tumors). Groups: Tac Ctr 4 / Ex 5, TacATBx 5/5, Jax 5/5.
- Prep: `prep_drop_excel_dup.py` dropped the Excel-date IDs that appear twice (`1-Mar`, `2-Mar`, 4 rows). The other date-mangled symbols (e.g. `10-Sep`) are unique, so they were kept.
- Alignment: the matrix columns 1..29 match `Library name: N` in `description` exactly (29/29). Exercise arm and cohort were parsed from `title`.
- Method: limma on log2(FPKM+1), fitted separately for each cohort (`strata: cohort`), formula `~ trt`. Genes were kept if FPKM >= 1 in at least 3 samples of the subset. Suitability verdict: analyzable, 3/3 comparisons.
- Enrichment: not run. The paper reports none for the RNA-seq data.

## DEGs vs paper
Paper threshold: **none stated** for the RNA-seq data. Applied: workflow default (BH padj < 0.05, no FC cutoff). Audit: raw p < 0.05, because the paper's general statistics use p < 0.05 (S2.19.p1).

| Contrast | role | padj<0.05 (up/down) | audit raw p<0.05 | paper |
|---|---|---|---|---|
| Ex vs Ctr, Tac | primary | 0 (0/0) | 61 | no total given; 7 iCAF genes up (Fig S4J) |
| Ex vs Ctr, TacATBx | primary | 1 (0/1) | 861 | no total given; 7 iCAF genes down (Fig S4K) |
| Ex vs Ctr, Jax | exploratory | 0 (0/0) | 228 | not analysed in paper |

Marker lookups (the paper does not name the 7 iCAF genes in its text):
- Tac: Il6 is flat (log2FC 0.00), and Cxcl1 and Lif are slightly down, all n.s. This does **not** reproduce the paper's iCAF genes going up in Tac.
- TacATBx: Il6 -0.59 (p=0.41), Cxcl1 -0.20 and Pdpn -0.57 (p=0.02, padj 0.61) point the same way as the paper's iCAF/CAF decrease. Lif is up (+0.51), and none of these reaches the FDR cutoff.

These gaps are recorded in the study caveats.

## Deviations
- The paper names no DE method and no threshold. I used limma on log2(FPKM+1), the matrix-policy route for FPKM, with the workflow-default threshold.
- The low-expression filter (FPKM >= 1 in >= 3 samples) is my choice; the paper states none.
- Jax Ex vs Ctr was run as an exploratory contrast.
- Two Excel-collided gene IDs were dropped.
- Small n (4–5 per arm). The paper's DEG totals are unknown, so counts cannot be compared; only the direction of the marker genes can be.

## Tool problems
- `.claude/skills/bioinformatics-workflow/references/case-spec.md:63` says limma two-arm args are "as DESeq2", which includes `alpha`. `tools/limma_tools.py:17` `run_limma_analysis` does not accept `alpha`. The first execute failed with a TypeError, so I removed `alpha` and the second execute passed.
- The case_runner `finish` summary reports `n_deg: 0` from the `headline_table` (the first execution, Tac). The TacATBx primary contrast has 1 DEG, so the summary row under-represents the second primary contrast.
- The inspect output flags Excel-date IDs but there is no built-in repair option; a prep script was needed.
