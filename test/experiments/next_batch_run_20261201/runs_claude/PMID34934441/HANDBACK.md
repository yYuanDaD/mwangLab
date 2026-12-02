# HANDBACK — PMID34934441 / GSE184226

STATUS: finished (route `declared_deviation`, decision valid, execution completed, validator 0 errors)

## What ran
- Paper: PMC8649853. Agilent mouse lncRNA array, 4 groups (SHAM, SHAM+EX, OVX, OVX+EX), 3 femurs each, 12 GSM.
- GEO has no matrix file. `prep_matrix.py` builds `GSE184226_gene_matrix.csv` from the per-sample "normalized signal" tables in the series SOFT (GeneSpring-normalised log-scale, range -7.5..9.9). Control probes dropped, duplicate IDs averaged, 97,836 features.
- The platform GPL22782 has no gene symbols, so features are Agilent probe, NONMMUT and `ri|` IDs.
- Alignment: GSM index, exact, 12/12. Groups come from the title prefix (O1=OVX+EX, O2=OVX, S1=SHAM+EX, S2=SHAM), checked against `source_name_ch1`.
- Method: one limma model `~0+grp` (`run_joint_limma`) with the 4 planned pairwise contrasts. Exercise contrasts are the primary ones: OVX+EX vs OVX and SHAM+EX vs SHAM. OVX vs SHAM and OVX+EX vs SHAM+EX are context.
- Suitability: analyzable, 7/7 comparisons. No covariates (independent animals, no batch recorded).
- Enrichment: not run (no gene symbols).

## Threshold
Paper (S2.4.p1): FC >= 2 and P < 0.05, with no multiplicity correction. Applied: raw p < 0.05 and |log2FC| >= 1 (source `paper_on_deviation_route`). Audit: BH padj < 0.05 with no fold-change cutoff.

## DEG counts vs paper (applied rule; audit count in brackets)
| contrast | ours (up/down) | paper (up/down) | audit padj<0.05 |
|---|---|---|---|
| OVX+EX vs OVX | 1044 (755/289) | 238 (181/57) | 0 |
| SHAM+EX vs SHAM | 1788 (645/1143) | 225 (64/161) | 0 |
| OVX vs SHAM | 2469 (947/1522) | 668 (231/437) | 11 |
| OVX+EX vs SHAM+EX | 3804 (2983/821) | 1293 (1242/51) | 338 |

The counts are not reproduced: ours are 2-5x the paper's. Possible reasons are that GeneSpring's test is unnamed and the paper's probe-level filtering is undocumented. No probe in either exercise contrast survives BH, so the exercise result is exploratory (n=3 per arm).

Paper genes: H19, Gm35194 and LOC105246953 cannot be looked up because the platform has no symbols. NONMMUT014677 is up in OVX+EX vs OVX (log2FC 1.33, raw p 0.0027, padj 0.69). This is the same direction as the paper's Table I (FC 2.51 up).

## Deviations
1. Moderated-t limma instead of the unnamed GeneSpring pairwise test. The paper route is recorded as blocked.
2. The matrix is rebuilt from the SOFT sample tables, with probe-level IDs and duplicate probes averaged.
3. The paper's named lncRNAs and the GO/KEGG enrichment cannot be reproduced without gene or lncRNA annotation.
4. The model is joint across 4 groups, so variance is pooled, whereas the paper tested pairwise.

## Tool problems
- `tools.case_runner inspect` finds no matrix for this series. It reports `merge_raw_tar: no_count_members` and skips 13/13 tar members with `parse_error:ParserError`. The `_RAW.tar` holds Agilent Feature Extraction files, and the series has no supplementary matrix. The SOFT sample tables are the only usable values, so a manual prep script was needed. I did not locate the file:line in the tool code.
- The GPL platform table marker is lowercase (`!platform_table_begin`), which broke my first prep attempt. This was my script's problem, not a tool's.
- `case_runner` writes `control` as empty in `finish` for joint runs. This is cosmetic.
