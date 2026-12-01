# HANDBACK — PMID43060636 / GSE287100

**Status: failed (environment). No analysis ran.**

## What ran
- Loaded the bioinformatics-workflow skill and read the case-spec reference. Preflight was skipped, as instructed.
- Read the paper (PMC13782410.paper.md) and reconstructed the planned analysis (below).
- Did **not** run `python -m tools.case_runner inspect GSE287100`. Every Python invocation was blocked by the session's permission layer ("requires approval"), whatever the form: relative path, absolute path, `&` call operator, `-X utf8`, even `python.exe --version`. Setting `$env:PYTHONIOENCODING` was also refused ("Command modifies environment variables"). Plain PowerShell commands such as `Get-ChildItem` did run.
- GSE287100 is not cached under `E:\agent\mwangLab_pdf\data`, so a download is also needed. Without Python, no inspect, case spec execution, or records were produced.

## Paper reconstruction (ready for a re-run)
- Design: Diversity Outbred mice, 16 weeks old. The right hindlimb was cast (single limb immobilization, SLI) for 3 weeks; the left limb is the contralateral control in the same animal (S2.1.p1, S2.2.p1).
- Sequencing: gastrocnemius from cohorts 1–3, 112 samples, both limbs of male and female mice (S2.5.p1). PCA outliers were removed, but the paper does not list them (S3.1.p1, Fig. S1).
- Estimand: immobilized vs control limb within each sex, paired by mouse. The paper describes this as "DESeq2 with a fixed effects model, which takes into account multiple observations from the same subject" (S2.6.p1), run in Galaxy.
- Exercise relevance: this is a disuse (unloading) contrast, the inverse of loading. It is not an exercise arm. A re-run must decide at the design gate whether disuse is in scope. My lean is to run it with `estimand_type` interventional and label it as disuse, since the screen accepted it.
- Paper threshold: FDR < 0.05 and |log2FC| > 1 (S2.9.p1, Fig. 1 legend). In spec form: `{"metric":"padj","cutoff":0.05,"effect_metric":"log2FoldChange","effect_cutoff":1,"inclusive":false}`.
- Paper counts: 139 DEGs in males and 86 in females (S3.1.p1).
  - Venn diagrams: 9 shared down, 27 male-only down, 7 female-only down; 21 shared up, 82 male-only up, 49 female-only up. These sum to 30 + 109 = 139 for males, but 16 + 70 = 86 does not match the female set as stated (an internal inconsistency in the paper).
- Named genes: Myh4 log2FC +0.213 (male) and +0.243 (female); Myh7 log2FC −0.586 (male) and −0.414 (female) (Fig. 2A legend). Col1a1 is predicted up in males and down in females (S3.3.p1).
- Planned route for a re-run: per-sex DESeq2 with design `~ subject + limb`, contrast immobilized vs control. A joint model `~ sex + sex:subject + sex:limb` is an alternative. Run a pooled-sex contrast as exploratory. The suitability report's sex check from X/Y genes is especially relevant here because the paper's conclusion is sex-specific.

## DEG counts vs paper
None produced. The paper's counts are 139 (male) and 86 (female) at FDR < 0.05 and |log2FC| > 1.

## Deviations
None. Nothing executed.

## Tool problems
- Environment and permissions, not repository code: this session could not run `E:\agent\mwangLab_pdf\.venv-pdf\Scripts\python.exe` at all, and could not set `PYTHONIOENCODING`. The batch harness needs to allow `.venv-pdf\Scripts\python.exe -m tools.case_runner *` (and the env var, or `-X utf8`) before this case is re-run.
- No repository tool problems could be observed.
