# HANDBACK — PMID36499248 / GSE199465

**Status: finished** (route `paper_aligned`, validator 0 errors).

## What ran
- Paper (PMC9736074) design: male C57BL/6J mice, CT (chow), HFD, HFD+HIIT, HFD+EV-miRNA; Clariom S arrays of liver, sWAT and gastrocnemius, n = 4/group. TAC 4.0 SST-RMA, eBayes ANOVA; DEG rule: FC > 1.5 either way and raw p < 0.05 (FIG5A, S2.6.p1, GEO data_processing).
- Exercise estimand: **HIIT vs HFD within each tissue**. Both groups ate the HFD and only training differed. Tissue was treated as a stratum. Each tissue got one 4-level limma model `~ grp` (inmoose eBayes), with HIIT vs HFD as the primary contrast. Liver HFD vs CT (diet, not exercise) also ran as a check against the paper's counts.
- Matrix: GEO has no series matrix, and RAW.tar holds CEL files only. `prep_soft_matrix.py` built the log2 SST-RMA matrix (22206 transcript clusters × 47) from the GSM tables in the family SOFT file. It relabels rows with the GPL24242 gene symbol when that symbol is unique on the array, so each row is still one transcript cluster. Output files: `data/GSE199465/GSE199465_sstrma_from_soft[_symbol].csv`.
- GSM5973680 (Liver HFD rep3) was excluded. GEO says it failed QC, it has no data table, and the paper did not analyse it. Liver HFD n = 3.
- Threshold: the paper's rule, raw p < 0.05 and |log2FC| > 0.5849625 (strict). Audit rule: BH padj < 0.05 with no FC cutoff.
- No enrichment was run (the request did not ask for it).

## DEG counts vs paper (paper threshold)
| Table | Ours n (up/down) | Paper | audit padj<0.05 |
|---|---|---|---|
| Liver HIIT vs HFD | 1250 (580/670) | total only in Suppl. Fig S5B/C (not available) | 53 |
| sWAT HIIT vs HFD | 2265 (1368/897) | not in text; paper says sWAT has the most changes | 332 |
| Gastrocnemius HIIT vs HFD | 1010 (581/429) | not in text; paper says muscle has the fewest | 2 |
| Liver HFD vs CT (check) | 1996, up 1281 | up 1166 (S2.6.p1) | 424 |

- Paper (S2.6.p1): of the liver HFD-up genes, 395 of 1166 (34%) are downregulated by HIIT, and only 2 are further upregulated. Ours: 468 of 1281 (36.5%), and exactly **2** further up. These agree closely.
- The tissue ranking matches the paper (sWAT > liver > muscle).
- Named genes all go in the paper's direction:
  - Liver, HIIT vs HFD: Hsd3b4 +5.6 log2FC and Hsd3b5 +6.6, both up with HIIT (FIG6A). Srebf1 +0.92 (p = 0.041), up as S3.p6 states. Ccnd1 −2.9 and Cdkn1a −4.9, normalized as S2.7.p1 states.
  - Muscle: Pparg −1.15 and Foxo1 −1.10, down with HIIT (S2.7.p3).
- Almost all muscle DEGs rest on the raw-p rule: only 2 pass BH. They should be read as weak evidence. This caveat comes from the paper's threshold itself.

## Deviations
- The model ran in inmoose limma instead of TAC 4.0. Both are limma-style eBayes on a one-way model per tissue.
- The matrix came from the SOFT GSM tables, not a series matrix. The values are the authors' deposited SST-RMA values.
- `paper_counts` is empty in the spec because no HIIT/HFD totals appear in the paper text.

## Tool problems
- `inspect` cannot build a matrix when the only processed data are the GSM tables in the family SOFT file and RAW.tar holds CEL files. It only reports `no_supported_members` (`tools/geo_tar.py:189`) and returns `matrices: []`. This case needed a hand-written prep script. A "matrix from SOFT GSM VALUE tables" fallback would cover all GEO array series that lack a series matrix.
- There is no built-in probe/transcript-cluster → symbol relabelling for Affymetrix arrays in the case-spec route. Without one, paper gene lookups and enrichment are impossible on TC IDs. My first prep regex (`prep_soft_matrix.py`, my own bug, now fixed) took "(P21)" rather than "(Cdkn1a)", so Cdkn1a briefly went missing from the lookup. The DE counts did not change.
