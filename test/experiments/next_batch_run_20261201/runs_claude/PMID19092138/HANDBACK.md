# HANDBACK — PMID19092138 / GSE12155

## What ran
- Paper (PMC2664554): 12 sedentary adults; EPC colony-forming units (EPC-CFUs) were cultured from blood at baseline and after 3 months of worksite exercise training. Arrays: Affymetrix HG-U133 Plus 2.0 (GPL570). The exercise analysis (S2.6.p1) is a pre/post comparison. The test was run in JMP 7.0 and the paper does not name it; it is most likely an ordinary paired t-test.
- Matrix: GEO has no series matrix, and `_RAW.tar` holds only CEL files. `prep_soft_matrix.py` rebuilt a 54675 × 24 matrix from the per-sample VALUE column in the family SOFT file. That column holds MAS5 signal after the S10 variance-stabilizing transform, which is the paper's input. The values are on a linear scale, so log2(x+1) was applied.
- Alignment: GSM ids matched exactly. Subject and time come from the title, e.g. `SG-83A` / `SG-83B`, where A = baseline and B = after exercise. All 24 agree with `source_name_ch1`.
- Design: paired; limma `~ subject + time`, post vs pre, with subject as the blocking unit. Suitability: analyzable. The contract validator reported 0 errors.
- Route: `declared_deviation`. limma's moderated t replaces JMP's (inferred) ordinary paired t, for which there is no executor.
- Enrichment: not run. The paper used DAVID, and the features are probe IDs.

## DEG counts vs paper
Paper threshold (S2.6.p1): P < 0.001 (raw) and fold change > 1.2, i.e. |log2FC| > 0.2630344. It was applied as stated (`paper_on_deviation_route`).

| | probe sets | up / down | unique genes |
|---|---|---|---|
| Paper | 29 | 5 / 20 (genes) | 25 |
| Ours, limma paired (record) | 100 | 87 / 13 | 77 |
| Audit: BH FDR < 0.05 | 0 | – | – |
| Post-hoc audit only: ordinary paired t on the same log2 matrix | 87 | 64 / 23 | – (59 shared with limma) |

Paper's named genes: only RIPK3 and IGKC pass under limma. Most of the others are down after exercise, with limma p between 0.005 and 0.03, but ordinary paired-t p ≤ ~0.001. That gives roughly 11 of 18 under the paired-t audit: GNAI3, RAP2C, RIPK3, CRLS1, IGKC, MRPL11, MRPL42, E2F6, NUP160, ADSL, PRELID1. C14orf100 (now RTRAF) and TMEM1 (now TRAPPC10) were not found under their old symbols. Details are in `paper_gene_check.csv`.

So the gap in direction and membership comes mostly from limma's variance moderation versus the paper's unmoderated paired test, not from the data. The paired-t numbers come from a post-hoc audit script (`paper_gene_check.py`) and are not a recorded result.

## Deviations
1. Test: limma moderated paired model instead of JMP's (likely ordinary) paired t-test.
2. Transform: log2(x+1) of the S10 values. The paper displays log10; the scale does not affect fold change.
3. Counts are at probe-set level. The paper's 25 genes come from 29 probe sets.

## Caveats (also in the study record)
- This is a single-arm pre/post design with no control group, so the change is not attributable to exercise alone.
- The raw P < 0.001 cut over 54675 probe sets expects about 55 false positives by chance. Nothing survives FDR control.

## Tool problems
1. `tools/limma_tools.py:26` / `:115`: `covariate_columns` is a comma-separated `str`. Passing a list (`["subject"]`) crashes with `AttributeError: 'list' object has no attribute 'strip'` instead of failing clearly at validation, and the case-spec docs (`references/case-spec.md` executions table) do not state the type. The first execute attempt failed on this; it was fixed in the spec.
2. `tools/case_runner.py` inspect: a GEO series with no series matrix (SOFT sample tables only, CEL-only RAW tar) gets no matrix candidate and no hint to build one from the SOFT VALUE columns. A manual prep script was needed.
3. The case runner's paper-gene lookup works on feature IDs only. With probe-ID microarrays every lookup returns null (e.g. `NUP160: null`); the runner does not map probes to symbols through the GPL annotation.
