# HANDBACK — PMID38003633 / GSE243228

**Status: finished** (route `declared_deviation`; contract validator: 11 records, 0 errors)

## What ran
- Paper: Maternal Exercise Prior to and during Gestation Induces Sex-Specific Alterations in the Mouse Placenta (PMC10671464). Estimand: maternal voluntary wheel running (EX) vs sedentary (SED), effect on the placental transcriptome, **separately for male and female placentas** (S2.3.p1, FIG3A).
- Data: GPL1261 (Mouse 230 2.0), 12 arrays = sex-stratified RNA pools, 3 per sex × arm (S4.3.p1: "six microarrays per group"). Sex/arm parsed from `title`; they agree with the GEO characteristics. Sex labels checked by hand: Ddx3y is about 7.7 in all male arrays and about 2.6 in all female arrays, so the labels are consistent (`gene_check.txt`).
- Matrix: RMA log2 values taken from the GSM `VALUE` tables in `GSE243228_family.soft.gz` (`prep_soft_matrix.py` → `GSE243228_soft_values.csv`, 45,101 probes). I could not re-run RMA from the CEL files because affy/oligo are not installed in R. I could not read the deposited `GSE243228_processed.xls.gz` either, because xlrd is missing.
- Method: limma two-group `~ trt`, fitted separately for each sex (`strata: sex`, `subset` per execution). The spec is `case_spec.json`; outputs are under `GSE243228/results/{male,female}_EX_vs_SED/`.
- Enrichment: not run. The matrix uses probe IDs. The paper's GSEA/GoRilla/IPA work is out of scope for this DE reproduction.

## Threshold
The paper's rule (S4.3.p1, FIG3) is raw Student's t-test p < 0.05 and a fold change of at least 1.4 in either direction, i.e. |log2FC| ≥ log2(1.4) = 0.4854268, with no FDR. I applied the same rule to the limma p-values (`paper_on_deviation_route`). Audit rule: BH padj < 0.05.

## DEG counts vs paper (probes, paper rule)
| Contrast | Ours (up/down) | Paper | Audit padj<0.05 |
|---|---|---|---|
| Male EX vs SED | 294 (29/265) | 283 (Table S6) | 0 |
| Female EX vs SED | 665 (561/104) | 661 (Table S2) | 55 |

The direction pattern also matches the paper: males are mostly down (lipid metabolism), and females are mostly up.

Named genes (probe → symbol via GPL1261 annotation, `check_genes.py`):
- **Male:** Apoc1 (−0.76), Apoc2 (−0.71), Lpl (−0.49), Cyp24a1 (−1.24), Apoe (−0.51), Hsd3b1 (−1.51) and Scd2 (−0.50) are all down and are DEGs. Apoc3, Apoc4 and Cyp11a1 (1448804_at, −0.42, p=0.002) are down but fall short of 1.4-fold. Acox1 is unchanged on the array; the paper's Acox decrease comes from qPCR.
- **Female:** Lrp1 is up (+1.29, DEG). Notch1 is up but below the cutoff (+0.32, p=0.006). Hdac4 and Hdac9 are unchanged. The paper names these from GSEA leading edges, not from the DEG list, so this is not a contradiction. No named gene goes against the paper's direction.

## Deviations
1. I used limma's moderated t instead of the paper's per-probe Student's t-test, because the runner has no t-test executor. The counts are within 1–4% of the paper's.
2. The matrix comes from the submitter's GSM VALUE tables, not from a fresh RMA run of the CEL files.
3. With n=3 pools per arm per sex and a raw-p rule, the DEG lists are not FDR-controlled: no male probe passes BH 0.05. I recorded this as a caveat.
4. Minor paper inconsistency: dam N is SED=8/EX=7 in Figure 1, but S4.2.p1 says 7/8. Neither figure affects the arrays.

## Tool problems
- `tools/case_runner.py:54`: `.xls.gz` is assumed to be a gzipped TSV. GSE243228's file is a real OLE2 Excel file, so `inspect` fails with a UnicodeDecodeError. xlrd is also not in `.venv-pdf`.
- `tools/suitability.py:458` / `tools/stats_tools.py:347`: the sex check returns `no_markers` on Affymetrix probe IDs because it never maps probes to symbols through the platform annotation. I had to check sex by hand.
- `tools/case_runner.py:1009-1012`: `paper_gene_check` returns null for every gene on probe-ID tables, again because there is no probe-to-symbol mapping. I checked the named genes with `check_genes.py`.
- There is no case-spec route that builds an array matrix from the SOFT/GSM tables or from CEL files (affy is not installed). I needed a prep script for that.
