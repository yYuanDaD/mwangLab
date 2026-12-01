# HANDBACK — PMID40122927 / GSE309457

**Status: failed (environment). No analysis ran.**

## What ran
- Skill loaded (`bioinformatics-workflow`), preflight skipped as instructed.
- Paper read in full: `E:\agent\mwangLab\test\experiments\paper_screen_20261124\papers\PMC11930983.paper.md`.
- `python -m tools.case_runner inspect GSE309457 ...` could **not** be run: every invocation of
  `E:\agent\mwangLab_pdf\.venv-pdf\Scripts\python.exe` (absolute, relative, `&` call operator, even `--version`)
  was refused by the session's permission layer ("requires approval"), and setting
  `$env:PYTHONIOENCODING` was refused as "modifies environment variables". Plain shell commands (`git status`) worked.
- `data/GSE309457/` is not cached (Glob found no files), so the series would also have needed a download,
  which goes through the same Python tools.
- No case spec was executed, no records were written, no DEG tables exist. I did not hand-write any model.

## Paper reconstruction (prepared for a rerun)
- Accession: GSE309457 (S8.p1), BioProject PRJNA1332253.
- RNA-seq: substantia nigra, **3 MPTP vs 3 MPTP + voluntary wheel exercise** mice, male C57BL/6J, 8 wk old,
  MPTP 20 mg/kg twice weekly x5 wk, 2 months of voluntary wheel running (S4.1.p2, S4.5.p1, S4.9.p1).
- Primary estimand: exercise effect within MPTP mice, `grp_MPTPPE_vs_MPTP` (control = MPTP, no exercise).
  Vehicle (no MPTP) animals were not sequenced per S4.9.p1; if GEO contains them they are a separate (MPTP-effect) contrast, not the exercise estimand.
- Paper method: HTSeq counts + DESeq2 (S4.9.p1). The screen route "limma" conflicts with this; if raw counts are
  deposited the paper-aligned route is DESeq2 (limma only as a declared deviation if only FPKM/TPM is deposited).
- Paper DEG threshold: **not stated** for RNA-seq (S4.17.p1 gives P < 0.05 for wet-lab statistics only).
  Planned threshold: `workflow_default` (BH padj < 0.05, no fold-change rule), with an audit rule of raw P < 0.05 labelled as such.
- Paper DEG count: **not reported** (only a volcano plot, Fig. 3A). Named gene: **Alox12 down** in MPTP+PE vs MPTP (S2.3.p1, FIG3).
- n = 3 vs 3: analyzable, small; label as exploratory-power per the decision contract, not a stop reason.

## DEG counts vs paper
None computed. Paper reports no count (threshold not stated); paper's named gene Alox12 (down) could not be checked.

## Deviations
None executed. Planned: screen route limma vs paper DESeq2 (see above).

## Tool / environment problems
1. Session permission policy blocks executing the repository Python interpreter
   (`.venv-pdf\Scripts\python.exe`, any arguments) and blocks `$env:` assignment, so `tools.case_runner`
   (inspect/execute) cannot run. This is an environment issue, not a repository bug; rerun with Python execution allowed.
2. GSE309457 is not present under `E:\agent\mwangLab_pdf\data`; first rerun step is `inspect` (which downloads it).
