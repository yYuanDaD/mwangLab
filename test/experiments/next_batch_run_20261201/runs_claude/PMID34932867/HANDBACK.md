# HANDBACK — PMID34932867 / GSE175410 (RRBS methylation)

**Status: finished** (scripted methylation route; run completed; contract validated by `RunRecorder`; 0 external-LLM attempts)

## What ran
- Paper: Murach et al. 2022 *Aging Cell*, "Late-life exercise mitigates skeletal muscle epigenetic aging". Mouse muscle RRBS in three groups of n=5: young 4 mo sedentary (`young`), 24 mo sedentary (`oldsed`), and 24 mo with PoWeR wheel running from 22 to 24 mo (`oldex`). The paper fits a GLM over all groups with BH FDR < 0.05 and no effect cutoff (FIG1 and FIG2 legends). It compares each aged group with young and reads the exercise effect as attenuation of aging changes.
- Data: `GSE175410_RAW.tar` holds 15 Bismark `.cov.gz` files. The repository has no merger for these, so `scripts/build_beta.py` builds the matrix with no statistics: beta = meth/(meth+unmeth), keeping CpGs with ≥10 reads in all 15 samples. That leaves 953,711 CpGs.
  - The ≥10x-in-every-animal rule is the paper's stated mtDNA rule (S2.p4). It gives exactly **33 mtDNA CpGs, matching the paper's 33**.
- Alignment: exact match on GSM ID, 15/15. `grp` is taken from the title.
- Model: limma joint model `~ 0 + grp` on M-values (beta-to-M) fitted on all 15 samples (`tools.joint_contrasts:run_joint_limma`). It has three contrasts:
  - `oldex_vs_oldsed`: the primary exercise estimand.
  - `oldsed_vs_young` and `oldex_vs_young`: the paper's contrasts.
- Threshold: the paper rule, BH FDR < 0.05 with no effect cutoff (`paper_on_deviation_route`).
- Enrichment was **refused**: the CpG IDs have no CpG-to-promoter/gene annotation.

## Counts vs paper (BH FDR < 0.05)
| Contrast | Ours (all 953,711 CpGs) | Paper |
|---|---|---|
| oldex vs oldsed (exercise) | **48 CpGs (25 hyper / 23 hypo)**; 0 rDNA, 0 mtDNA | not reported per CpG (paper tests exercise only via DNAge t-test, FIG2c) |
| oldsed vs young (aging) | 6,365 (5,562 hyper / 803 hypo); rDNA 1,696 (1,695 hyper); mtDNA 0 | promoter 762 hyper / 103 hypo; exon 864/68; intron 2,261/271 (no genome-wide total); rDNA 360 (345 hyper / 15 hypo); mtDNA 0 of 33 |
| oldex vs young | 6,428 (5,553 hyper / 875 hypo); rDNA 1,853 (1,851 hyper); mtDNA 0 | only "unique" site lists (e.g. 85 unique rDNA sites, 78 hyper) |

- **Matches:**
  - Aging is dominated by hypermethylation, with hyper:hypo about 7:1 in ours and about 6–8:1 by region in the paper.
  - rDNA changes are almost entirely hypermethylation.
  - No mtDNA CpG is altered.
- **Differs:** rDNA has about 4.7× more significant sites than the paper (1,696 vs 360). The likely cause is that limma on M-values is more sensitive than the paper's count GLM on the very high-coverage multi-copy rDNA.
- **Not comparable:** the paper's promoter, exon, intron and CpG-island counts. They need a region annotation the repository lacks.

## Deviations
1. Method: limma on M-values instead of the paper's count-based GLM (Park 2014 / Wen 2021, methylSig-type). The repository has no executor for that model; this is recorded as `paper_route: blocked`.
2. Coverage filter: the paper gives none for nuclear CpGs, so the ≥10x-in-all-samples rule was taken from the paper's mtDNA rule.
3. The direct exercise contrast (oldex vs oldsed) is not tested per CpG in the paper. It was added as the primary exercise estimand, from the same model.
4. Tissue: GEO says tibialis anterior, the paper says gastrocnemius. The design is identical. This is recorded in `paper_data_discrepancies.json`, and ownership confidence is medium.
5. The request asked about gene expression, but this dataset is DNA methylation only. The results are differentially methylated CpGs, not gene expression.

## Tool problems
- `tools/geo_tar.py:184-189` (`merge_geo_tar`, called by `case_runner inspect`): returns `no_supported_members` for Bismark `.cov.gz` per-sample files. There is no RRBS/WGBS coverage-file merger anywhere in `tools/`, so I wrote `scripts/build_beta.py`. The case-spec runner therefore cannot handle RRBS GEO series directly.
- `tools/methylation_tools.py:50` (`run_methylation_da`): two-arm only, takes beta matrices only, and applies an undocumented M-value SD ≤ 0.02 site drop. Not used here (I used the joint route), but it has no coverage/count input.
- No CpG-to-gene/promoter annotation helper exists, so the enrichment gate and region-level paper comparisons are impossible (`native.feature_id_report` recognises CpG IDs but there is no mapper).

## Files
- `case_01/decisions.json`, `evidence.json`, `paper_reconstruction.json`, `paper_data_discrepancies.json`, `suitability/`
- `case_01/beta_build/` contains the beta matrix and the build report.
- `case_01/results/joint/` contains the DEG tables; `case_01/results/threshold_counts.json` contains the counts.
- `scripts/build_beta.py`, `scripts/driver.py`
