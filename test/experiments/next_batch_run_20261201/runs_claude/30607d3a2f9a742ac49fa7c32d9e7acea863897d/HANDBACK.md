# HANDBACK: GSE267903 (PMC11702923, PMID 39058663)

**Status: refused / stopped (manual_review) at `alignment`. No DE was run.**

## What ran
- `case_runner inspect GSE267903` (data already cached). It found no matrix. The series has 48 samples, and `GSE267903_RAW.tar` holds only 96 raw IDAT.gz files (Grn/Red per sample). There is no series matrix and no processed beta file.
- Case spec with gates `paper_reconstruction` and `ownership` (both valid), then `alignment` recorded as `manual_review`. The validator reported 0 errors, and the route is `stopped`.

## Why it stopped
- The paper's estimand is valid and would be analyzable:
  - Late-life PoWeR vs sedentary, saline-treated, female gastrocnemius.
  - Metadata shows 10 exercised vs 9 sedentary saline muscle samples.
  - The series also has NNMTi-treated groups and serum samples. These are outside the paper's estimand and would be excluded.
- The data are not usable here. The paper derived betas with SeSAMe and the Horvath mammalian (HorvathMammal40) manifest (S2.3.p1). R 4.6 on this machine has limma but not sesame, sesameData, minfi or illuminaio. No repository executor reads IDATs. A hand-written IDAT-to-beta step would be an unvalidated method, so I did not write one.
- To unblock, either install SeSAMe plus the mammalian manifest and produce the betas, or get the processed betas (the paper's Supplemental Table S1) from the authors. Then rerun with `limma_methylation` (beta to M-value, limma, PoWeR vs SED).

## DEG counts vs the paper
- Ours: none (not run).
- Paper: 4919 differentially methylated CpGs of about 36k measured (S3.1.p1). Threshold: nominal P < 0.05, with no multiple-comparison adjustment and no effect-size cutoff (S2.3.p1). The paper's method is the SeSAMe DML linear model with a t test.
- If rerun, the applied threshold should be raw p < 0.05, the paper's own rule. Add an FDR audit rule alongside it.

## Deviations
- None to the science. The case stopped before any analysis.
- Spec workaround: `inputs.matrix` points at the metadata CSV only as a placeholder, because the runner requires a matrix path. It was never aligned or profiled as counts (the stop precedes matching). `evidence.json` may therefore show a matrix profile of the metadata file. Ignore it.
- The accession is not printed in the paper text (the first 164 of 232 lines were read). Ownership is `medium` confidence, from matching organism, tissue, array, age and group sizes.

## Tool problems
- `tools/case_runner.py:739` (`_resolve_matrix`; `native.merge_raw_tar` at `tools/native.py:626`): with `raw_tar: true` the runner merges the tar before any gate is evaluated. For an IDAT-only series this raises `NativeToolError` and no records are written, so a refusal cannot be recorded. The spec validator also demands a `matrix` gate unless an earlier gate stops (spec_error "gate 'matrix' is missing"). I worked around both by stopping at `alignment` with a placeholder matrix path. Suggestion: allow `inputs` with no matrix when an earlier gate is `manual_review` or `refused`.
- `inspect` reports `matrices: []` with only the note `no_supported_members`. It does not say the tar contains IDATs, which would point straight to the cause.
