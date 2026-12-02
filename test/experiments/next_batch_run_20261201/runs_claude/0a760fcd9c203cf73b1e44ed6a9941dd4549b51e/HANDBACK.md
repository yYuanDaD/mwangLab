# HANDBACK — GSE110298 (PMID 30927700, PMC6901108)

**Status: finished (declared deviation).** Validator: 11 records, 0 errors. Route `declared_deviation`, estimand **associational** (cross-sectional late-life activity in post-mortem hippocampus, 34 aged cases), not an exercise intervention.

## What ran
- **Matrix.** GEO has no series matrix, and `_RAW.tar` holds only CEL files. `prep_soft_matrix.py` builds the matrix from the per-sample tables in the family SOFT file: VALUE = GC-RMA signal intensity, from GeneSpring 14 (quantile normalized, then per-probe baseline set to the median). Output: `GSE110298_gcrma_from_soft.csv`, 54,675 probesets × 34 samples, log2 scale, no missing values.
- **Alignment.** Exact match on GSM ids, 34/34. Derived columns:
  - `tier`: low 11 / mod 11 / high 12
  - `pa`: Actical counts/day ×10^5
  - `sex`: used only as a helper column
- **Suitability.** Analyzable, 3/3 comparisons.
- **Executions (limma, eBayes):**
  1. `tier`: joint `~ tier`, with planned contrasts `tier_high_vs_low` (primary) and `tier_mod_vs_low`. These are the paper's two-group tier comparisons (S2.6.p1).
  2. `pa_slope`: `~ pd.to_numeric(pa)`, coefficient = slope per 10^5 counts/day. This is the paper's primary estimand (S2.6.p1), fitted without the covariates.
- **Enrichment.** Not run. The IDs are probesets, and the paper's DAVID enrichment is on the anti-Aging/AD overlap set, which needs GSE11882.

## DEG counts vs paper
Paper threshold (S2.6.p1): two-sided **p ≤ 0.05**, no fold-change rule. Applied as stated (`paper_on_deviation_route`). The audit rule is BH FDR < 0.05.

| Table | p ≤ 0.05 (up/down) | FDR < 0.05 |
|---|---|---|
| pa_slope (continuous) | 10,349 (2,385 / 7,964) | 0 (min padj 0.19) |
| tier_high_vs_low | 6,801 (3,477 / 3,324) | 0 (min padj 0.09) |
| tier_mod_vs_low | 2,345 (705 / 1,640) | 0 |

**Paper counts.** The paper gives no activity-only count. Its reported numbers are overlaps with the GSE11882 Aging/AD analysis on 21,002 filtered probesets: 2,210 probesets significant in both, of which 2,093 are anti-Aging/AD (1,472 up with activity, 621 down) (S3.1.p2). Our counts are therefore not directly comparable. Our universe is also 2.6× larger, because the MAS5 Present-call filter could not be applied.

**Named genes.** The paper names 13 synaptic genes as increasing with activity (S2.10.p1, S3.3). All 13 are **up** in all three of our tables; see `paper_gene_lookup.csv`, which uses the best probe per gene with GPL570 symbols from the SOFT file.
- high vs low: all 13 at p < 0.025. Examples: SLC1A6 log2FC 1.71, p = 0.002; SSTR1 1.04, p = 0.0006; SYN2 1.13, p = 0.0035; GRIN2A 0.96, p = 0.016.
- slope: positive for all 13; 8 of 13 at p ≤ 0.05.

The direction agrees with the paper.

**Caveat.** Genome-wide, the slope table leans **down** (77% of significant probesets), while the paper's anti-Aging/AD set leans up (70%). The two sets differ, since the paper's is restricted to Aging/AD overlap genes on filtered probes. A likely contributor is that we have no adjustment for batch, RIN or PMI, and that absent or low-expression probes were not filtered out. This is recorded in the study caveats.

## Deviations
1. Batch, RIN and PMI adjustment omitted, because none is deposited in GEO (S2.6.p1 requires them).
2. limma moderated t replaces OLS `lm()` with robust SE (`infer()`), and no BKY q-values were computed.
3. No MAS5 Present-call filter. The deposited values are median-centred and come without flags, so all 54,675 probesets were tested instead of 21,002.
4. Continuous slope fitted without covariates. Tier contrasts come from one joint model rather than separate two-group regressions.

## Tool problems
- `tools/case_runner.py` inspect / `merge_raw_tar`: when there is no series matrix and the tar holds CEL files (`no_supported_members`), inspect does not offer the per-sample SOFT VALUE tables. A prep script was needed.
- `tools/limma_tools.py:88`: there is no continuous-predictor route. `select_valid_two_group_design` always requires a two-group `design_column`, so the slope used `sex` (female+male = all 34 samples) purely as a sample selector, with a formula override. Neither the multigroup plan nor the joint executors document numeric covariates of interest.
- `tools/de_common.py:45`: the result filename comes from the selector groups. As a result, the slope table is misleadingly named `results/pa_slope/DEG_results_male_vs_female.csv`, even though its contents are the pa slope.
- The runner's `paper_genes` lookup matches on row IDs only, so probeset-level arrays cannot be checked against gene symbols without a separate annotation step (done here in scratch: `paper_gene_lookup.csv`).
