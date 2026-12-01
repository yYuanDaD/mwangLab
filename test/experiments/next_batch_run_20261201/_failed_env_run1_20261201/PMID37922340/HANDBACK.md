# HANDBACK — PMID37922340 / GSE220181

**Status: failed (environment). No analysis ran.**

## What ran
- I loaded the skill (`.claude/skills/bioinformatics-workflow/SKILL.md`) and read `references/case-spec.md`.
- I read the paper in full (`PMC10860652.paper.md`).
- Nothing else ran. Every Python call was refused by the session's permission layer ("requires approval") and could not be approved in this non-interactive run. That included `python.exe --version` and the `tools.case_runner inspect GSE220181 --data-root E:/agent/mwangLab_pdf/data ...` call; plain `git status` and `Get-ChildItem` did run. `New-Item` for the run directory and setting `$env:PYTHONIOENCODING` were refused the same way.
- GSE220181 is not cached under `data/` (Glob `data/GSE220181*/**` found no files), so no matrix or metadata could be checked by hand either.
- No `case_spec.json`, no records and no DEG tables were produced. No gate was decided against the data, so this is **not** a scientific refusal.

## Paper reconstruction (for the rerun; from the paper only, not checked against GEO)
- Assay: whole quadriceps (Qd) bulk RNA-seq, ImmGen Smart-seq2 protocol. STAR → featureCounts → DESeq2 median-of-ratios normalization; then QC filters and Multiplot Studio (S4.7.p1).
- Exercise experiments that likely sit in GSE220181:
  1. **Primary exercise estimand.** Qd, sedentary vs 2-week voluntary wheel running (EXT), B6 mice, n=3 (Fig. 2D/E, S2.2.p2). The paper shows a volcano plot and Hallmark GSEA (OXPHOS, IFNγ and IFNα up). It reports **no DEG count**; the volcano is in FC/p space, and the threshold is not stated beyond "FDR" in the Fig. 2 abbreviations.
  2. Acute exercise time course, TA vs Qd, d0/d1/d3/d7 (?) after AEX, n=3 (Fig. 1J). Analyzed with maSigPro (p<0.05, FDR<0.05, r²≥0.65) and k-means clusters; it gives cluster sizes, not a DEG count.
  3. AEX in DTR− vs DTR+ (Treg ablation), Qd, d0/d1/d7 (Fig. 3G), with maSigPro. DTR− before vs after AEX is the exercise effect in control animals.
  4. EXT in DTR−/DTR+, sedentary vs trained, n=2 (Fig. 3H/I FC/FC), and DTR+ vs DTR− after EXT, n=3 (Fig. 6A/B). Fig. 6 is a genotype contrast, not an exercise contrast.
  5. Possibly anti-IFNγ vs IgG in DTR+ (fig. S8B), which is not an exercise contrast.
- Paper threshold: no single DEG rule for pairwise contrasts. maSigPro uses alpha 0.05 and FDR 5% (S4.7.p2). For pairwise sedentary-vs-EXT, use `workflow_default` (BH padj < 0.05) unless the GEO processing notes state otherwise.
- Suggested plan once the tools run:
  - **Primary:** DESeq2 on raw featureCounts, sedentary vs EXT 2wk in B6 Qd.
  - **Secondary:** acute time course, each day vs d0 within Qd (and within TA) in one joint DESeq2 model.
  - **Secondary:** DTR− sedentary vs EXT.
  - **Exploratory:** n=2 arms.
  - GSEA Hallmark on the primary contrast, to compare with Fig. 2E.
  - Check first whether GEO deposits raw counts or only normalized (GCT) values; with normalized values only, the route moves to limma on log2 values as a declared deviation.

## DEG counts vs paper
None computed. The paper itself reports no pairwise DEG counts, only maSigPro cluster sizes (Fig. 1J, 3G) and volcano or GSEA panels.

## Deviations
None. Nothing was executed.

## Tool problems
- Environment: Python execution was blocked by the agent harness's permission prompt in this non-interactive session. Rerun with the venv Python allow-listed (e.g. `E:\agent\mwangLab_pdf\.venv-pdf\Scripts\python.exe` in the permission allow rules), plus permission to set `PYTHONIOENCODING` (or use `python -X utf8`).
- No repository tool problem was observed, because no repository code ran.
