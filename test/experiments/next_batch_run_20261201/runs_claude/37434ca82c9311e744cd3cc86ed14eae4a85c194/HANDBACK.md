# HANDBACK: GSE20319 (muscle) + GSE20536 (adipose), PMC2940764

Status: finished (both cases `valid` + `completed`, route `declared_deviation`; validator 0 errors).

## What ran
- Matrices: the deposited quantile-normalized per-sample VALUE columns of `*_family.soft.gz`, built by `prep_soft_matrix.py`. The paper analysed quantile-normalized, non-log data (S4.5.p1). The supplementary `*_non-normalized.txt.gz` was rejected. It is raw, and in GSE20319 its columns are "Sample N", not GSM ids.
- Design: active vs inactive co-twin within twin pair, `grp_ACT_vs_INACT`, estimand `associational`. A cross-sectional co-twin comparison is not an exercise intervention.
- Muscle: 10 pairs. Adipose: 6 pairs.
- Method: `limma ~ subject + grp` on log2(x+1) (paired, pair as blocking term). Alignment was exact on the metadata index, 100% coverage. Suitability verdict was `analyzable` for both.
- Enrichment: not run. Probe IDs are Illumina, and the paper's GSEA used C2 canonical sets.

## DEG counts vs paper
Threshold: the paper uses raw P<0.001 (main list), 0.01 and 0.05, with no FDR and no fold-change cutoff. Applied: pvalue < 0.001 (`paper_on_deviation_route`). Audit: pvalue < 0.05. Counts at P<0.01 were computed from the result tables. Padj < 0.05 gives 0 in both.

| tissue | P<0.001 ours (up/down) | paper (up/down) | P<0.01 ours / paper | P<0.05 ours / paper |
|---|---|---|---|---|
| muscle GSE20319 | 60 (35/25) | 45 (25/20) | 597 / 572 | 2922 / 2829 |
| adipose GSE20536 | 14 (4/10) | 47 (16/31) | 228 / 401 | 1797 / 2037 |

Muscle agrees closely at every cutoff. Adipose is lower at stricter cutoffs, and the paper itself notes low power with 6 pairs. Gene lists (Tables S2/S4) are not in the article text, so no gene-level comparison was made.

## Deviations
- Paper: ordinary one-sample t-test of per-pair linear FC vs 1 (SPSS). Ours: moderated paired t on log2 values. No executor exists for the paper's test.
- The paper's GSEA on 639 C2 canonical gene sets was not reproduced.
- Sex, zygosity and age are constant within pair, so the pair term absorbs them.

## Tool problems
- `tools.case_runner inspect` on GSE20319 failed with `ParserError: Expected 1 fields in line 6, saw 41`. The supplementary file has `#` comment lines and a "Sample N" header. It also lists no matrix, so the SOFT VALUE columns had to be extracted by a prep script. The file with GSM ids (GSE20536's) was found, but it holds raw un-normalized data. I did not locate the parser's file:line.
- The `.paper.md` template and the spec schema reject an `execution` gate (`Extra inputs are not permitted`), although the skill's gate list names `execution`. That is a doc/schema mismatch.
- `inspect` offers no route to the normalized per-sample VALUE tables in the SOFT. The `_RAW.tar` holds only the platform `.bgx.gz`.
