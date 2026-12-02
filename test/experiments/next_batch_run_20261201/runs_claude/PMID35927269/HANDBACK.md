# HANDBACK — PMID35927269 / GSE175622

**Status: finished.** One exercise contrast the paper planned ran. Three were refused because they are batch-aliased.

## What ran
- `inspect` found no processed matrix in GEO. The `_RAW.tar` holds Agilent Feature Extraction files, which the tar merger cannot parse.
- `prep_agilent_matrix.py` (in this run directory) builds the matrix from those files:
  - reads FE `gProcessedSignal` for ControlType 0 features;
  - keeps probes with `gIsWellAboveBG` in at least 3 arrays (32,258 of 55,681);
  - applies log2 and quantile normalization;
  - collapses probes to GENE_SYMBOL by keeping the highest-mean probe, giving 16,114 genes;
  - writes the result to `prepared/`.
- The case spec was then run with `case_spec.json` and `tools.case_runner execute`. Alignment was exact on GSM ids: 23/23 arrays.
- Design: 2 ages × 3 groups (CON / HIIT / MICT). The paper's exercise estimand is HIIT−CON and MICT−CON within each age (S2.3.p2, Fig. 4b).
- **Slide confounding.** Agilent slide barcodes show which groups share an 8×60K slide:

  | Slide | Groups on it |
  |---|---|
  | S46 | adult CON, adult HIIT |
  | S47 | old CON, adult MICT |
  | S48 | old HIIT, old MICT |

  - Adult HIIT vs adult CON is the only paper-planned exercise-vs-sedentary contrast whose arms share a slide.
  - Adult MICT−CON, old HIIT−CON and old MICT−CON are completely aliased with slide. They were **refused** and recorded in the design candidates and discrepancies.
  - Slide was declared a stratum, and each contrast was fitted by two-group limma within its slide.
- Executions:
  - `YHIIT_vs_YCON`: primary, slide S46.
  - `OMICT_vs_OHIIT`: exploratory regimen comparison, slide S48.
- Enrichment: GSEA on Hallmark gene sets.
  - Adult HIIT vs CON: OXPHOS NES 3.16, fatty-acid metabolism and adipogenesis up, all FDR ≈ 0.
  - Old MICT vs HIIT: nothing at FDR < 0.1.
  - ORA was not run (adult) or failed (old) because there were 0 or 1 DEGs.

## DEG counts vs paper
- Paper's threshold (S4.12.p1): z-test p < 0.05, FDR < 0.30, |z-ratio| > 1.5 and ANOVA P < 0.05. This rule applies to z-ratios and cannot be carried over to limma.
- Applied threshold: workflow_default, BH padj < 0.05 with no fold-change cutoff. An audit rule of padj < 0.30 mirrors only the FDR component of the paper's rule.
- The paper reports **no DEG counts**, only GO-term counts (29 shared HIIT−CON terms and 64 shared MICT−CON terms). So no count comparison is possible.

| Contrast | Ours (padj < 0.05) | Audit (padj < 0.30) | Paper |
|---|---|---|---|
| Adult HIIT vs CON (primary) | 0 | 0 | No count. Text says exercise had "minimal impact" in adults (S2.3.p2), which is consistent. |
| Old MICT vs old HIIT (exploratory) | 1 (Mab21l3 down) | 53 | No count |

- The paper's named genes (Trim63, Tcap, Tnnc2, …) come from the old-vs-adult MICT comparison. That comparison was not run: it is slide-aliased and it measures age, not exercise. Looked up in the old MICT vs HIIT table, none is significant.

## Deviations
- Method: limma moderated t instead of the paper's Z-normalization and z-ratio test. Normalization is quantile on log2 instead of per-array Z.
- The matrix was rebuilt from raw FE files, because GEO holds no processed matrix even though DA.p1 says one was deposited.
- Sample counts differ from Fig. 4a:
  - GEO has 4 adult HIIT arrays where Fig. 4a says n = 3. All 4 were kept because the excluded array is unknown.
  - Adult MICT has n = 3; MY_XR2 is absent from GEO.
- 3 of the 4 exercise-vs-control contrasts were refused (slide-aliased). Age contrasts were not run.

## Tool problems
1. `tools/geo_tar.py:295`: the `_RAW.tar` merger has no reader for Agilent Feature Extraction files. All 24 members end in `parse_error` / `no_count_members`, so a hand-written prep script was needed. A one-colour Agilent reader (gProcessedSignal + gIsWellAboveBG + GPL symbol map) would cover the many GPL13912 / 8×60K series.
2. `tools/suitability.py:377-393`, with `tools/native.py:572`: a candidate covariate in which the primary factor is nested (`primary_nested_in_candidate`) fails the entire case as `not_analyzable`. This happens even when the planned contrasts are within a single level of that covariate and so are unaffected. The workaround was `strata: ["slide"]` plus per-execution subsets.
   - A per-comparison verdict would be more accurate.
   - The runner error message does not suggest strata as the fix.
3. `tools/suitability.py:49`: the "Required data" row of the report says "gene x sample FPKM/RPKM/TPM matrix" for a log-intensity array matrix. Separately, the Data type row says "route: limma on log2(x+1)" although the matrix is already log2. These are cosmetic mislabels.
4. Minor: inspect's metadata dump shows mojibake (`鈥檚`, `掳`, `卤`) for UTF-8 characters in protocol fields. This is a display-only encoding issue.
