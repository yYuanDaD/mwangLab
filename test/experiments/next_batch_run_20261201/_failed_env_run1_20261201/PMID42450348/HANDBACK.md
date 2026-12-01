# HANDBACK — PMID42450348 / GSE299436

STATUS: failed (environment: could not execute Python)

## What ran
- Loaded the bioinformatics-workflow skill and the case-spec reference. Preflight skipped, as instructed.
- Read the paper (PMC13362261.paper.md) and reconstructed what it says about this accession (below).
- `python -m tools.case_runner inspect GSE299436 ...` did **not** run. Every PowerShell call to the
  interpreter, including `E:\agent\mwangLab_pdf\.venv-pdf\Scripts\python.exe --version`, came back with
  "This PowerShell command contains multiple operations. The following part requires approval", and in
  this non-interactive session no approval was given. I did not try to get around the permission gate.
  GSE299436 is not cached under `E:\agent\mwangLab_pdf\data` (no `data/GSE299436/`), so nothing was
  downloaded, inspected, aligned or analyzed. No case_spec.json was written or executed, and no decision
  records exist.

## Paper reconstruction (for the rerun)
- Role: one of 13 primary bulk discovery accessions, in the intervention-like class (exercise–aging context).
  TAB1 row: Rat, hippocampus, bulk RNA-seq counts, "Old exercise vs. old sedentary", 4 vs 4.
- Estimand: old exercise vs old sedentary (reference = old sedentary). If a young group exists, it is outside
  the paper's contrast and would be exploratory only.
- Method (S4.3.p3): count matrices use DESeq2 with `~ analysis_group` only. Features are kept with at least
  10 counts in at least 2 samples (`filter_low_counts: {"min_count": 10, "min_samples": 2}`). No covariates
  or batch terms (S4.3.p4). The limma-voom rule for fewer than 6 samples did not apply to any analyzed dataset.
- Threshold: the paper gives no per-dataset DEG threshold. Nominal p and the log2FC sign feed the signed-z
  aggregation (S4.4.p3). Use `workflow_default` (BH padj < 0.05, no FC cutoff) and say so.
- Paper DEG counts for this dataset: **none reported**. Results are only cross-study aggregates (for example
  Ndufa10, Nemf up and Dnah12, Pcdh12, Fzd10, Cdkn1c down in the intervention-like direction; M1 genes
  Adgrl4, Zfp40, Aim2, Serinc3, Mpeg1; M2 genes Wfikkn2, Slc2a12, Togaram2, Adamtsl4, Id1). These could serve
  as direction lookups, not as a per-dataset benchmark.

## DEG counts vs paper
None computed. The paper has no per-dataset count to compare against.

## Deviations
None. Nothing was executed.

## Tool problems
- Environment/permissions: Python can't be invoked from this session because every interpreter call needs
  approval, and none is granted non-interactively. This blocks `tools.case_runner` entirely. This is not a
  repository code defect.
- Repository tools: none observed, since nothing ran.
