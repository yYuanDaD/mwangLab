# HANDBACK PMID23555298 / GSE47881

STATUS: finished (decision valid, execution completed, route `declared_deviation`; validator 0 errors)

## What ran
- Paper (PMC3605101, DRET cohort): paired pre vs post 20-wk resistance training, vastus lateralis, U133+2 (S2.p1, S4.5.p4).
- GSE47881 is not cited by accession in the paper text, but ownership is confirmed by protocol text, 89 chips (44 pairs + 1 baseline) and GPL570.
- GEO ships only CEL files. I rebuilt the MAS5 matrix from the per-sample VALUE tables in the family SOFT (`prep/build_matrix.py` -> `prep/GSE47881_mas5_matrix.csv`, 54675 probes x 89, linear scale, no missing).
- Case spec route: exact alignment on the GSM index; `subject` and `time` derived from GEO characteristics.
- limma on log2(x+1) with subject blocking (`~ subject + time`), contrast post vs pre. Suitability verdict: analyzable.

## DEGs vs paper
- Ours: 245 probe-sets at BH padj < 0.05 (187 up, 58 down); 15 at padj < 0.01 (audit).
- Paper: ~700 regulated genes from paired SAM (S2.p1, Dataset S1). The paired-analysis FDR cutoff is not stated, so `threshold_source` = `workflow_default`.
- No paper gene list was extractable from the paper text, so there is no gene-level check.

## Deviations
- Paper used the 38 of 44 subjects with a training effect (6 non-gainers removed, S4.5.p4). Lean-mass change is not in GEO, so I used all 44 complete pairs. One baseline-only subject (NB021) is in the model but adds no pair information.
- limma replaces SAM. The paper's counts are after IPA gene mapping; ours are probe-sets.
- Enrichment not run (IPA upstream analysis is not reproducible here).

## Tool problems
- `tools.case_runner inspect` / `merge_raw_tar` finds no matrix for CEL-only arrays. Log: "no supported per-sample files in GSE47881_RAW.tar". It does not fall back to the SOFT sample VALUE tables, so a hand-written prep script was needed.
- `download_geo_data` does not write the SOFT-embedded expression values.
- The `paper_threshold` with `cutoff: null` was accepted by the validator.
- No other tool problems seen.
