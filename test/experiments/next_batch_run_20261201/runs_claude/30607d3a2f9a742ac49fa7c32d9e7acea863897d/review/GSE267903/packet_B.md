# Review packet B (the analysis' decisions): GSE267903

## Mechanical flags

- none

## Stop reasons

- alignment (manual_review; claim type: other): GSE267903 deposits no beta/M-value matrix: GSE267903_RAW.tar holds only 96 raw IDAT.gz files (Grn/Red for 48 samples; no series matrix). Deriving betas needs SeSAMe with the Horvath mammalian-array manifest (HorvathMammal40), as the paper did (S2.3.p1). R 4.6 here has limma but not sesame/sesameData/minfi/illuminaio, and no repository executor reads IDATs; a hand-written preprocessing would be an unvalidated method. Unblock: install SeSAMe + mammalian manifest (or obtain the processed betas from the authors / Supplemental Table S1), then rerun. The design itself is analyzable: saline muscle PoWeR n=10 vs SED n=9.
## Gates

### paper_reconstruction (valid, not_started)

final: {"accessions": ["GSE267903"], "primary_estimand": "Effect of 8 weeks late-life PoWeR (voluntary progressive weighted wheel running) vs sedentary on gastrocnemius DNA methylation (36k Horvath mammalian array, saline-treated female mice, PoWeR n=10, SED n=9), then integrated with proteome via BETA", "planned_contrasts": ["PoWeR vs SED, saline-treated gastrocnemius, differential CpG methylation (S3.1.p1: 4919 DM CpGs, P<0.05)"], "paper_threshold": {"metric": "pvalue", "cutoff": 0.05, "effect_metric": null, "effect_cutoff": null, "source_locator": "S2.3.p1"}, "paper_method": "SeSAMe DML linear model / t test on beta values, no multiple-comparison adjustment", "paper_results": {"DM_CpGs": 4919}}

reasoning: S2.3.p1 and S3.1.p1: two-group SeSAMe DML on betas, P<0.05 unadjusted, 4919 DM CpGs of ~36k. Only saline-treated animals are reported (S2.2.p1); NNMTi-treated and serum samples in the series are outside the paper's estimand.

### ownership (valid, not_started)

final: {"matrix_file": "E:\\agent\\mwangLab_pdf\\data\\GSE267903\\GSE267903_metadata.csv", "owned": true, "accession": "GSE267903", "metadata_file": "E:\\agent\\mwangLab_pdf\\data\\GSE267903\\GSE267903_metadata.csv"}

reasoning: GSE267903 is the Horvath-array methylation series from the same lab, female C57BL/6N ~24.5 mo gastrocnemius, saline SED/PoWeR (metadata: 10 exercised saline, 9 sedentary saline muscle). Paper text does not print the accession, but organism, tissue, array, age and group sizes match S2.2.p1/S2.3.p1.

### alignment (manual_review, not_started)

final: {}

reasoning: No deposited matrix to align: RAW.tar holds only 96 IDAT.gz files (Grn/Red, 48 samples).


## Recorded paper-data discrepancies

[]

## HANDBACK.md (start)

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
- `tools/case_runner.py:739` (`_re ... [710 more characters]
