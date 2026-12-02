# HANDBACK PMID30837897 / GSE125830

STATUS: refused (manual_review-type stop at the `matrix` gate; no analysis executed)

## What ran
- Read the paper (PMC6390296) and ran `case_runner inspect GSE125830` (data cached in data/GSE125830).
- Wrote `case_spec.json` with paper_reconstruction, ownership, alignment and matrix gates (matrix: `manual_review`, with stop_reason). `execute` could not record it (see tool problems), so there are no decision records and no DE tables.

## Why stopped
- GSE125830 holds only 6 Affymetrix HTA-2.0 CEL files (`GSE125830_RAW.tar`) plus metadata. There is no series-matrix or supplementary expression matrix. The repository has no CEL/RMA executor, and I did not hand-build normalization or a statistical model.
- The design itself is valid: associational VPG vs CG, 3 vs 3 arrays (each a pool of 6 men; S2.6.p1). It could run as limma on an RMA matrix, for example from R oligo/pd.hta.2.0 if that is produced as a prep script.
- Paper: associational estimand (trained vs untrained elderly men), not an intervention effect.

## DEG counts vs paper
- Ours: none (not run).
- Paper: 430 DEGs at p<0.05 and 190 at p<0.01 (S3.1.p1). Rule: TAC ANOVA p<0.05 (also 0.01) with FC>1.5 (S2.10.p2). Paper-named genes (RAD23A, HSPB6, RAB1B, TRAP1, SIRT2, HSPB1, RPL4, RPL36) not checked.

## Deviations
- Paper's TAC normalization (per-chip 50th percentile, per-gene median) would also not be reproducible even with an RMA matrix.

## Tool problems
- `tools/case_runner.py` spec validation (`cases.0.inputs`) requires exactly one of `matrix` or `raw_tar: true`, so a case that must be stopped because no matrix exists cannot be recorded. With `raw_tar: true` it raises NativeToolError at `tools/native.py:626` (`merge_raw_tar`, no_supported_members) before any gate is written, so records=0 and no stop record exists.
- Series with only CEL deposits have no route in the repo (the inspect note says "no_supported_members").
- Spec file note: `raw_tar` is set to true in case_spec.json only to reach execute.
