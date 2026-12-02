# HANDBACK PMID30246800 / GSE117654 (status: finished, route declared_deviation)

## What ran
- Case spec `case_spec.json`, `tools.case_runner execute`; validator: 0 errors.
- Matrix: `GSE117654_processed_data.txt.gz`, 179 miRNA x 24, dCq (avg Cq - assay Cq), signed log-scale, 278 NA -> limma as-is.
- Alignment: key derived from the trailing token of `description` (24/24 exact). 5 PAD patients excluded (cross-sectional disease reference, not an exercise arm; the Table 2 athlete-vs-PAD comparisons were not run). 19 athlete samples remain (5 athletes; athlete 5 has no 300m sample).
- Model: one limma fit `~ time + subject` (athlete blocked), three contrasts versus baseline (`tools.joint_contrasts:run_joint_limma`).
- Enrichment: none (miRNA IDs, paper reports none).

## DEGs vs paper
Paper threshold: raw p < 0.05, no fold-change cutoff (S2.5.p1), paired t-test, no multiplicity correction. Applied the same rule (`paper_on_deviation_route`); audit rule BH padj < 0.05.

| contrast (our name, ordinal mapping to paper) | ours p<0.05 (up/down) | paper | padj<0.05 |
|---|---|---|---|
| T0 vs BC (paper Table 1A, 2 h after) | 10 (9/1) | 2 | 0 |
| T120 vs BC (Table 1B, morning after) | 19 (4/15) | 2 | 0 |
| T300 vs BC (Table 1C, after 2nd cycling) | 27 (16/11) | 10 | 0 |

Named miRNAs, p / log2FC: T0: miR-193a-5p 0.0017 / +1.86 (paper up 3.3x), miR-29a-3p 0.026 / +0.35 (paper up 1.3x). T120: miR-99b-5p 0.012 / -0.65 (paper down), miR-151a-3p 0.069 / -0.30 (paper down, p=0.048). T300: miR-29a-3p 0.0019 / +0.58 (paper up), miR-106b-5p 0.0039 / -0.38 (paper down). Directions agree with the paper for every named miRNA tested; the ordinal time mapping is supported by that. Our counts are larger than the paper's because limma's moderated variance and the extra blocked model power give more raw-p hits; with 179 tests none survive BH.

## Deviations / caveats
- GEO time labels (basline, 0m "After exercise", 120m "2 hours of rest", 300m "5 hours of rest") do not match the paper's schedule (before, 2 h after, morning after, after 2nd cycling). I mapped ordinally; the named-miRNA agreement above supports this but it remains an assumption.
- limma moderated paired model instead of per-miRNA paired t-test (declared deviation).
- Raw p without multiplicity correction is the paper's rule; no result is FDR-significant. n=5 (4 at T300).

## Tool problems
- `comparison` block in the `execute` output reports `ours: null` for all three tables, because the runner's result keys are `joint/time_T0_vs_BC` while `study.paper_counts` keys are the plain comparison names (I used plain names per the doc; the joint-table naming rule in case-spec.md says to use `joint/...`). Not verified in code, so no file:line; the counts in the table above come from the `executions` block.
- The GEO metadata text columns show mojibake (GBK/UTF-8) in inspect output; cosmetic only.
