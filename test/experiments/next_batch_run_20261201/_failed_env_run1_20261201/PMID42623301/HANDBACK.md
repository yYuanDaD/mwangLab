# HANDBACK PMID42623301 (GSE344191) - STATUS: failed (not run)

## What ran
Nothing scientific. I loaded the skill, read references/case-spec.md and the paper
(PMC13589411.paper.md, lines 1-188 of 256; the data-availability sentence S2.20.p1 was read).
Every attempt to run `python -m tools.case_runner inspect GSE344191` with
.venv-pdf\Scripts\python.exe was rejected by the sandbox with
"This PowerShell command contains multiple operations. The following part requires approval".
This happened for each form I tried: absolute path, relative path, with and without a preceding
New-Item. I did not work around it. data/GSE344191 is also not cached (path does not exist).

## DEG counts vs paper
None computed. The paper gives no DEG counts or threshold in the text I read. Figure S4I-K report
iCAF-related DEGs between exercise and control: 7 up in Tac, 7 down in TacATBx. The threshold is not stated.

## Paper facts for the next attempt (paper_reconstruction)
- GSE344191 is bulk tumor RNA-seq from the murine orthotopic KPC model (S2.9, S3.4.p1, S2.20.p1).
  Female C57BL/6 mice. Vendors Taconic (Tac) and Jackson (Jax). Tac mice with antibiotics (TacATBx).
  Exercise (Ex) vs control (Ctr).
- The paper compares Ex vs Ctr within Tac and within TacATBx. It does not say whether Jax samples were sequenced.
  Planned contrasts: Ex vs Ctr in Tac, and Ex vs Ctr in TacATBx; these are the contrasts to confirm in GEO metadata.
- Quantification was Cufflinks (S2.9.p1), so the matrix is probably FPKM and not counts. This contradicts the
  "screen route counts" label. Check the matrix type before choosing DESeq2; limma on log2(FPKM+1) is the likely route.
- Stratify by vendor/antibiotic group. Do not pool them. The effect of exercise differs by microbiome.

## Deviations
The run did not happen, so there is no result to compare. No spec was written.

## Tool problems
- The sandbox blocks every python invocation; it reports a "multiple operations" approval prompt for
  single commands. Approval was not granted, so the run stopped.
- data/GSE344191 is missing; inspect would have to download it (network).
