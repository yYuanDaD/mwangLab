# HANDBACK PMID34857871 / GSE117070

STATUS: refused at `matrix` gate (decision_status `manual_review`; no records written, see Problems)

## What ran
- `case_runner inspect GSE117070`: 82 arrays (41 pre-training, 41 post-training; titles `participant.<id>.pre/post.training`), GPL570 (HG-U133+2), vastus lateralis. No processed matrix: only `GSE117070_RAW.tar` (Affymetrix CEL) and the metadata.
- Spec written to `case_spec.json` with gates paper_reconstruction, ownership, alignment, matrix (manual_review). `execute` did not produce records (see below). No DE was run.

## Why it stopped
1. No expression matrix. The pipeline in the paper (MAS5 absent filter, RMA, ComBat batch correction, JetSet probeset selection; S2.8.p1) needs R affy/oligo. Neither is installed (`Rscript` has only limma), and the repo has no CEL/RMA executor. A hand-written RMA is not allowed and would not reproduce the paper.
2. The paper's estimand is not a pre vs post DE. Expression is used as a baseline predictor of S_i and delta-S_i (S2.9.p1: LME regression, preranked GSEA, FDR < 0.05; S2.10.p1 regression). The S_i phenotype is not in GEO. The paper says CAMK2D/CAMK2G/HDAC4 "were not responsive to the training intervention" (Table 2 note). A paired pre/post limma (subject blocking, 41 pairs) would be exploratory only.
- To unblock: install affy/oligo (or a CEL->RMA executor), or obtain the authors' RMA matrix and batch labels.

## DEG counts vs paper
None run. The paper reports no pre vs post DEG count. Its threshold is FDR < 0.05 on GSEA gene sets (S2.9.p1); there is no gene-level DEG rule.

## Deviations
None executed.

## Tool problems
- `tools/case_runner` spec validation requires exactly one of `inputs.matrix` / `raw_tar: true` ("give exactly one of inputs.matrix or inputs.raw_tar: true"), so a case with no matrix cannot record a stop at the `matrix` gate.
- With `raw_tar: true`, `execute` raised before any gate was recorded: `tools/native.py:626` (`merge_raw_tar`, NativeToolError `no_supported_members`, CEL members unsupported). Result: 0 records, summary.csv only, case recorded as error rather than a refused/manual_review stop.
- `case_runner inspect` of a CEL-only series lists `matrices: []` with no hint that CEL needs an RMA route.
