# HANDBACK — PMID39081972 / GSE203554

STATUS: failed (environment). No analysis ran.

## What ran
- I loaded the skill and read `references/case-spec.md`.
- I read the paper (PMC11285632.paper.md) and reconstructed its design (below).
- `case_runner inspect GSE203554` did **not** run. Every call to `.venv-pdf\Scripts\python.exe` was blocked by the
  session's permission layer ("requires approval"), and the approval never came. That included `python --version`,
  with or without `-X utf8` and with an absolute path. Setting `$env:PYTHONIOENCODING` was also rejected
  ("Command modifies environment variables"). Only read-only git commands ran.
- `data/GSE203554/` is empty or missing, so nothing was cached for a download-free run.
- I wrote no case_spec.json and ran no executors. No gate records exist.

## Paper reconstruction (for the rerun)
- Design (S2.13.p1, S3.1.p1): 5 groups of male dentate gyrus samples, 24 in total: WT n=5, APP/PS1 control (vehicle,
  dummy wheel) n=5, APP/PS1+BCI-838 n=5, APP/PS1+PE (running wheel) n=4, APP/PS1 combination n=5.
  This is effectively a 2×2 design (PE × drug) inside APP/PS1, plus a WT reference.
- Exercise estimand: APP/PS1+PE vs APP/PS1 control (primary). Secondary comparisons: combination vs APP/PS1+BCI-838
  (PE effect under drug) and combination vs APP/PS1+PE.
- Method (S2.11–S2.13): STAR + featureCounts raw counts, 18,357 genes, DESeq2 with 5 svaseq surrogate variables
  (S2.12.p1), BH FDR < 0.05, no fold-change cutoff. The analysis scripts are on GitHub
  (MesudeBicak/AlzheimersDiseaseResearch/BCI838vsExerciseAPPPS1Mice).
- Paper DEG counts (S3.4.p2–p4):
  - PE vs control: 7 (2 up / 5 down)
  - BCI-838 vs control: 319 (191 / 128)
  - combination vs control: 17 (7 / 10)
  - combination vs BCI-838: 0
  - combination vs PE: 772
  - APP/PS1 control vs WT: 60 (41 / 19)
- Planned route for the rerun: one joint DESeq2 model on all 5 groups. The task's screen route said limma; if the
  deposited matrix is raw counts, DESeq2 matches the paper. SVA is a declared deviation unless an SVA executor
  exists; see the paper-method R executors on branch slc0xw.
- Threshold: paper_threshold = padj < 0.05, no effect cutoff (source: paper).

## DEG counts vs paper
None computed (0/6 contrasts).

## Deviations
None. Nothing executed.

## Tool problems
- Environment: the Python interpreter `.venv-pdf\Scripts\python.exe` cannot be called in this session without
  interactive approval. Environment-variable assignment (`$env:PYTHONIOENCODING`) is blocked too. The run needs a
  session where the venv interpreter is allow-listed.
- GSE203554 is not cached under `E:\agent\mwangLab_pdf\data`, so a rerun also needs network access for `inspect`.
