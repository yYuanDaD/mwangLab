# HANDBACK — PMID25605808 / GSE68161

## What ran
- Paper: Stanford et al. 2015 Diabetes (PMC4439563). Expression experiment = scWAT from male C57BL/6 mice, 11 days voluntary wheel running (EX, n=7) vs sedentary (SED, n=7) (S2.1.p2, S3.4.p1, FIG4).
- GEO GSE68161 matches (14 samples, 7/7, scWAT, Joslin, same MAS5 processing text). Only CEL files are deposited (RAW.tar); `inspect` found no matrix.
- `prep_matrix.py` built the matrix from the SOFT per-sample tables (VALUE = MAS 5.0 signal, the submitter's/paper's values): AFFX controls dropped, log2(max(x,1)), probe sets annotated with GPL1261 Gene Symbol, collapsed to one probe set per symbol (highest mean) → 21,814 genes × 14 samples (from 45,037 probe sets).
- Case spec route: alignment exact on GSM ids (14/14); suitability analyzable; limma `~ grp`, EX vs SED; Hallmark GSEA (preranked on moderated t). Contract validator: 0 errors.

## DEG counts vs paper
| Contrast | Rule | Ours (up/down) | Paper (up/down) |
|---|---|---|---|
| EX vs SED | P < 0.05 and Q < 0.25 (paper, S3.4.p1; Q taken as BH padj) | 2,338 (1,289 / 1,049) | 2,705 (1,549 / 1,156) |
| EX vs SED | audit raw P < 0.05 | 3,427 | — |

The joint rule equals padj < 0.25 alone here (every padj<0.25 gene has p<0.05). Our count is gene-level; the paper's is probably probe-set level, which explains part of the shortfall.

Paper-named up genes (S3.5.p1–p2): 12/16 pass the paper rule, all up (Ucp1 log2FC 4.8, Elovl3 2.4, Cox7a1 3.1, Cidea 2.3, Cox8b 2.1, Ppargc1a 1.1, Otop1, Elovl6, Cox4i1, Cs, Vegfa, Angptl2). Prdm16 (p=0.048, padj=0.31) and Tbx1 (padj=0.26) narrowly miss; **Dio2 and Tfam show no change (p>0.9)**, contrary to the paper — recorded in study caveats.

GSEA (Hallmark, separate from DE): top up-sets oxidative phosphorylation (NES 3.9), adipogenesis, fatty-acid metabolism, peroxisome; down IL6/JAK/STAT3 and G2M checkpoint — consistent with the paper's "metabolism, mitochondrial biogenesis" GSEA claim (paper used different gene sets).

## Deviations (declared)
- Method: paper does not name the microarray test or Q method (general stats: Student t, S2.10.p1); limma moderated t used; Q = BH.
- Gene-level collapse instead of probe-set level.
- Platform: paper text says U74Av2 (S2.7.p1), GEO deposit is GPL1261 (Mouse 430 2.0); analysis uses the deposited data.
- Paper's two-part threshold expressed as applied padj<0.25 + audit p<0.05 (runner takes one metric); joint count computed from the result table above.

## Tool problems
1. `case_runner inspect` cannot use a CEL-only series: `merge_raw_tar` reports `no_supported_members`, and there is no route that builds a matrix from the GEO SOFT per-sample `VALUE` tables (MAS5/RMA signals are commonly only there). Needed a hand-written prep script.
2. Threshold schema has no compound rule (P AND Q): the first attempt with a descriptive `paper_threshold` failed at `tools/native.py:1205` ("applied threshold differs from paper_threshold") only after all execution had run; the spec had to restate the paper rule as padj<0.25. A check at spec-validation time, plus a `secondary_metric` field, would avoid this.
3. Reading the SOFT .gz with default encoding fails on Windows (GBK `UnicodeDecodeError`) — callers must pass `encoding="utf-8"`.
