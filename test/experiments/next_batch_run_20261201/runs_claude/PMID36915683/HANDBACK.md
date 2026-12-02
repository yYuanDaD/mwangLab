# HANDBACK PMID36915683 (GSE201202)

**Status: finished** (decision valid, execution completed, validator 0 errors).

## What ran
- Paper: RS vs RT gastrocnemius microarray (Mouse Gene 1.0 ST), 6 vs 6, week-1 recipients of feces from trained (RT) or sedentary (RS) donors.
- GEO has no matrix file (CEL only). `prep_matrix.py` builds a probe-level matrix of the submitter's RMA log2 values from the per-sample tables in the family SOFT (28944 probes x 12), plus a probe annotation file.
- Alignment: exact on `geo_accession` (12/12). Groups from the title suffix RS/RT (matches the donor characteristic, 6/6).
- Method: limma moderated t on `~ grp`, RT vs RS, no covariates (independent animals).
- Enrichment: not run. Rows are probe IDs, and the paper used IPA.

## DEG counts vs paper
- Paper rule (S4.5.p1, FIG3A): p < 0.05 and FDR < 0.1, no fold-change cutoff. Paper counts: 3450 up and 3765 down probes (7215).
- Ours (BH padj < 0.1, probe level): **7209 = 3445 up / 3764 down**. The raw p < 0.05 audit gives 9423.
- The counts agree closely, so TAC and limma on the same RMA values give nearly the same probe set.

## Deviations
- limma moderated t instead of TAC one-way ANOVA (declared deviation).
- The runner holds one threshold metric. I applied padj < 0.1 and listed raw p < 0.05 as the audit, so the paper's joint rule (p < 0.05 and FDR < 0.1) is not applied literally.
- Estimand caveat: exercise is applied to the donors only, and the sampled recipients were not exercised. This is the effect of exercise-acclimated microbiota (associational, indirect), not of exercise on the sampled muscle. I ran it because it is the paper's primary contrast and the paper presents it as an exercise-mimicking effect. It is recorded in the study caveats.

## Tool problems
- `references/case-spec.md` says limma executions take the same args as DESeq2, including `alpha`. `tools/limma_tools.py:17-28` (`run_limma_analysis`) has no `alpha` parameter. Passing it raised a TypeError, so I removed it.
- The runner cannot express a joint rule (raw p and FDR) as one threshold.
- `inspect` returned no matrix for a CEL-only series even though the SOFT holds per-sample RMA VALUE tables. Building the matrix needed a custom prep script.
