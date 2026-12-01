# HANDBACK — PMID34333829 / GSE164873

## What ran
- Route: case spec (`case_spec.json`) → `python -m tools.case_runner execute`. Status `completed`; contract validator: 0 errors (10 records).
- Study: cross-sectional whole-blood STRT RNA-seq. There are 27 children with overweight/obesity: 12 fit and 15 unfit, split by VO2peak cut-points. **Estimand is associational** (cardiorespiratory fitness), not the effect of an exercise intervention (paper S4.p7). The paper defines the comparison, so it was run rather than refused.
- Ownership: GSE164873 is named in S2.4.1.p1 and DA.p1. n=27, the 12/15 group split and the per-group sex split (fit 3M/9F, unfit 13M/2F) all match Table 1.
- Alignment: exact match on `source_name_ch1`, 27/27. Derived columns: `grp` (Fit/Unfit), `sex`, and `phv` (continuous peak height velocity).
- Matrix: the authors' `GSE164873_voomQuantiles_normalized.txt.txt.gz`. It holds log2-CPM values after quantile normalization, with a shared floor of -2.79 and identical per-sample maxima. This is the paper's stated limma input (S2.5.p2). The raw integer STRT counts file was not used.
- Primary execution: `grp_Fit_vs_Unfit` — limma (inmoose lmFit + eBayes), `~ sex + phv + Treatment`, coefficient Treatment (Fit vs Unfit). This is the paper's model (S2.5.p2).
- Exploratory execution: `grp_Fit_vs_Unfit_unadjusted` — limma `~ Treatment`. It shows the effect of the covariate adjustment. It is not interpretable on its own, because sex is nearly aliased with group.
- Enrichment: not run. The paper used DAVID on its DEG list, and with 0 DEGs there is nothing to give ORA. Feature IDs also carry a STRT index suffix (`A1BG_1`).

## DEG counts vs paper (paper threshold: BH FDR < 0.05, no fold-change rule; S2.5.p2)
| Table | Ours (FDR<0.05) | Paper |
|---|---|---|
| grp_Fit_vs_Unfit (adjusted, primary) | **0** (0 up / 0 down); min padj = 0.85 | 256 (145 up / 111 down) |
| audit: FDR<0.05 & \|log2FC\| ≥ 1.5 (Fig 2 "top genes") | 0 | 33 |
| grp_Fit_vs_Unfit_unadjusted (exploratory) | 0 | — |

- 579 genes have raw p < 0.05, out of 13,230 features.
- Our log2FC range is -2.52 to 4.18. The paper reports -5.83 to 6.55.

Named genes, as our log2FC / raw p, with the paper's direction:
- IL2RA: -1.18 / 0.17. Paper: down. Direction agrees, not significant.
- SCO2: +0.36 / 0.40. Paper: highest up. Direction agrees, weak.
- CREB3L3: +0.59 / 0.023. Paper: up. Agrees.
- GNAL: +0.49 / 0.024. Paper: up. Agrees.
- PPP2R5E: +0.55 / 0.16. Paper: up. Agrees.
- GRB2 is +0.23 and MAL is +0.04, both not significant.
- **GNG10: -0.43 (p 0.074), but the paper says up.** Contradicts the paper.
- **GNAO1: -0.10 (p 0.075), but the paper says up.** Contradicts the paper.

The paper's 256-gene result was not reproduced. That is true with or without the sex/PHV adjustment.

## Deviations
- The deposited normalized matrix has no voom precision weights, so limma was fitted unweighted. The paper's OSF scripts (https://osf.io/neuys/) probably ran voom with quantile normalization and weights on the counts, plus possibly gene filtering. That script was not available here.
- The repository's `run_limma_voom_analysis` takes no covariates and offers no quantile normalization, so the weighted, sex+PHV-adjusted voom route could not be run.
- The tool drops zero-variance features. All 13,230 were kept.
- Caveats recorded in the study gate:
  - The estimand is associational.
  - Sex and fitness group are heavily confounded: fit is 75% girls, unfit is 87% boys. The adjusted estimate rests on 3 fit boys and 2 unfit girls.

## Tool problems
1. `tools/suitability.py:410-418`: the suitability report says "sex: omit (makes the design rank deficient)" and "phv: omit (makes the design rank deficient)". In fact `~ sex + phv + grp` is full rank: patsy builds Intercept, sex[T.male], phv, Treatment, and limma fitted it. The cause is likely the design check treating continuous `phv` as a 25-level categorical: the runner's `levels` output lists phv as discrete strings. That makes the model rank deficient, so the report wrongly advises omitting the paper's required covariates.
2. `tools/case_runner.py:474-497` (`_gene_lookup`): the paper gene lookup returned null for every named gene. The STRT feature IDs carry a `_<index>` suffix (for example `SCO2_9xxx`), and the lookup only handles Ensembl IDs. The gene check above was done by hand after stripping the suffix.
3. `tools/stats_tools.py:240` / `tools/suitability.py:437`: sex inference reported "no_markers" for a human matrix. The marker lookup does not match suffixed IDs such as `DDX3Y_n` or `XIST_n`, so the paper's sex labels could not be checked against the expression data.
4. `tools/limma_voom_tools.py:79-89`: `run_limma_voom_analysis` has no covariate or design-formula argument and no quantile normalization option. A paper route of voom + quantile + covariates (common in limma papers) therefore cannot be expressed.
