# HANDBACK: PMID 43036167 / GSE334708

## What ran
- `case_runner inspect GSE334708`: 1 matrix, `GSE334708_readCounts_miRNAmature_sense.txt.gz` (1205 miRNAs × 14 libraries, 100% integer exceRpt raw counts). The 14 libraries are 7 protocol-adherent participants (JW1–JW7) × Pre/Post. GEO holds only the adherent participants, so no exclusion was needed.
- `prep_filter_meancpm.py`: applies the paper's filter (S2.5.p1: drop miRNAs with mean CPM < 1 over all 14 libraries). It keeps 650/1205 miRNAs and leaves the count values unchanged.
- `case_runner execute case_spec.json`: completed, validator 0 errors, suitability `analyzable`. Alignment was an exact match on the library name taken from the GEO title (14/14).
  - Primary: pydeseq2 `~ subject + time`, Post vs Pre (paired, blocked on participant).
  - Sensitivity: pydeseq2 `~ time` (unpaired).
- No enrichment. The paper's GO/KEGG (S3.3) is on miRTarBase targets of the two miRNAs, not on a DE ranking.

## Threshold
Paper (S2.5.p1): FDR < 0.05 and |log2FC| ≥ 1. It was applied exactly (`threshold_source: paper`). Audit rule: padj < 0.05 with no fold-change cutoff.

## DEG counts vs paper (paper: 2 down, 0 up: hsa-miR-516a-5p, hsa-miR-518b)
| Table | DEGs (paper rule) | Up/Down | Paper miRNAs |
|---|---|---|---|
| time_Post_vs_Pre_paired (primary) | 1 | 0/1 (hsa-miR-516b-5p, log2FC −2.59, padj 0.033) | miR-516a-5p log2FC −7.17, padj 0.61; miR-518b log2FC −6.40, padj 0.68 (raw p 0.025/0.043) |
| time_Post_vs_Pre_unpaired (sensitivity) | 2 | 0/2 | miR-518b log2FC −6.97, padj 0.025; miR-516a-5p log2FC −8.12, padj 0.045: **exact match to paper** |

So the paper's result comes back exactly when the model ignores pairing. When the model blocks on participant, the two miRNAs keep their large negative fold changes but lose FDR significance. The likely reason is that the counts are zero-inflated: both miRNAs are 0 in every Post sample and also 0 in 2/7 (516a) and 1–2/7 (518b) Pre samples. A related C19MC member, miR-516b-5p, reaches significance instead. This all suggests the authors used an unpaired `~ time` design.

## Deviations and caveats
- pydeseq2 was used instead of R DESeq2.
- The paper does not state its design formula. I chose the paired model as primary because it is the correct covariance for a pre/post estimand. The unpaired model is recorded as a sensitivity run.
- This is a single-arm pilot with no control group and n = 7 pairs. The change is associated with the intervention, not shown to be caused by it.
- The mean-CPM filter was done in a prep script (listed in `prep_scripts`) because the runner's filters do not include a mean-CPM rule.

## Tool problems
- No failures.
- Small gap: `filter_low_counts` in `tools/case_runner.py:133` / `:813` supports `min_cpm`+`min_samples`, `min_count`, `min_mean_count` and `min_value`, but not **mean CPM** (a common miRNA filter). A prep script was needed to apply it.
