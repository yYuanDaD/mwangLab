# HANDBACK — PMID 34109424 (GSE168712 miRNA-seq, GSE168711 lncRNA-seq)

Paper: Next-generation sequencing of miRNAs and lncRNAs from rat femur and tibia under mechanical stress (PMC8201655). SuperSeries GSE168713 is cited in DA.p1.
Design: 8 weeks of treadmill exercise vs cage control in male SD rats (S2.1.1.p1). GEO holds 3 vs 3 libraries for each assay.

## What ran
- `case_spec.json` → `python -m tools.case_runner execute`. Status: completed. Validator: 20 records, 0 errors.
- **GSE168712 (miRNA)**
  - Matrix: the `(raw)` columns of `GSE168712_All_Expressed_miRNA.csv`, extracted by `prep_mirna.py`. The script skips about 50 legend rows above the real header. It also drops 122 duplicated `miR_name` rows: each was the same mature miRNA listed once per precursor, with identical counts (checked by assertion).
  - Vendor sample labels Trained/Control were renamed to the GEO titles treadmill/NC. The pairing is documented in GSE168711 (title ↔ description).
  - The matrix holds estimated counts (about 10% are half-integers), rounded for the count model. Method: edgeR (inmoose, TMM + QL F-test), `~ grp`, EX vs CON. Route: `paper_aligned`.
- **GSE168711 (lncRNA)**
  - Matrix: the integer `count.*` columns of `GSE168711_2_genes_fpkm_expression.csv`. The FPKM columns and the circRNA file were not used; the circRNA data are not in the paper.
  - Method: edgeR, as above. Route: `declared_deviation`, because the matrix holds every locus (6,266 Ensembl genes and 18,691 StringTie MSTRG loci). The paper's CPC/CNCI lncRNA classification was not deposited.
- No enrichment. The paper's enrichment was on predicted target genes of miRNAs and lncRNAs, which this route cannot reproduce, and MSTRG/miRNA IDs are not gene-set-ready.

## DEG counts vs paper
Paper threshold (S3.1.2.p1, S3.1.3.p1): |log2FC| > 1 and raw P < 0.05. The paper's methods (S2.1.7.p1) give ≥1 and ≤0.05; the FIG5 legend gives P < 0.01. The results-text rule was applied. Audit rule: BH FDR < 0.05.

| Contrast | Ours (paper rule) | Paper | Audit FDR<0.05 |
|---|---|---|---|
| miRNA EX vs CON | 62 (42 up / 20 down) | 18 (16 up / 2 down) | 14 |
| lncRNA EX vs CON, all loci | 411 (137 up / 274 down) | 83 (44 up / 39 down), lncRNAs only | 0 |
| lncRNA, MSTRG loci only (post hoc subset) | 303 (93 up / 210 down) | 83 | — |

Named features:
- **miRNAs.** All five qPCR-validated miRNAs are up in our data:
  - miR-9942-p3: log2FC 3.03, p = 0.28
  - miR-30d-3p: log2FC 2.61, p = 0.26
  - miR-7704 variant: log2FC 2.19, p = 0.078
  - miR-5100-p5 variant: log2FC 1.86, p = 0.0087
  - miR-1260: log2FC 1.74, p = 0.0052

  Only miR-5100 and miR-1260 pass the paper rule.
- **lncRNAs.** Four of the five "most downregulated" lncRNAs point down, and two of them pass the rule:
  - MSTRG.7497: −2.82, p = 0.011 (passes)
  - MSTRG.2625: −2.31, p = 0.024 (passes)
  - MSTRG.13994: −0.64
  - MSTRG.691: −0.36
  - MSTRG.1557: +0.06, null, against the paper's direction

Without multiple-testing control the counts are inflated and unstable at n=3. Under the audit rule (FDR), lncRNA has 0 DEGs and miRNA has 14.

## Deviations
1. miRNA estimated counts were rounded to integers.
2. lncRNA was tested on all loci, not only the paper's predicted lncRNAs, so its count is not directly comparable to the paper's.
3. The paper does not state which edgeR test it used (likely the vendor's exactTest); we ran the inmoose QL F-test. No low-count filter was applied, and the paper states none.
4. Data vs paper:
   - GEO labels the samples as BMSCs; the paper says RNA from femur and tibia.
   - GEO holds 3 libraries per arm; the paper randomized 6 rats per arm. Pooling is not stated.

   Both are recorded as discrepancies and caveats.

## Tool problems
- `tools/case_runner.py:397-413` (inspect): profiling `GSE168712_All_Expressed_miRNA.csv` failed with `TypeError: expected string or bytes-like object, got 'float'`. The file is an Excel export with legend text above the header row. The error is caught, but inspect cannot locate the embedded header, so a manual prep script was needed. It also reported 20 "sample columns" that were legend/annotation columns.
- `tools/native.py:688` (`feature_id_report`): StringTie `MSTRG.N` IDs and `ciRNA` IDs match the `gene_symbol` regex. Inspect therefore labelled GSE168711's matrices `feature_id_type: gene_symbol`, even though the gene file is 75% MSTRG and 25% Ensembl IDs. This could let enrichment treat novel loci as symbols.
- `tools/case_runner.py:316-325` (`_column_groups`): on prefix-style columns (`count.Control1`, `FPKM.Control1`) it reports the sample names (`control1`, `trained1`) as "suffixes". Its hint `'^(.+)_<suffix>$'` is wrong for this layout; the correct pattern is `'^count\.(.+)$'`. `alignment_keys` was empty, although stripping the prefix gives an exact match to `description`.
- `tools/edger_tools.py:106`: `counts_sub.astype(int)` truncates silently. The case-level `round` transform avoided this here, but an estimated-count matrix passed without `round` would be floored, not rounded (assuming `enforce_method_matrix_compatibility` at line 103 does not reject it first).
