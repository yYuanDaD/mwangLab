
## PMID36830344 (GSE220191)

- minor: inspect calls the mixed FPKM+count file one ambiguous matrix; uncaptured pydeseq2 overflow warning (pydeseq2/utils.py:1088) Details: `PMID36830344/HANDBACK.md`.

## PMID42623301 (GSE344191)

- case-spec.md:63 lists alpha for limma but limma_tools.py:17 rejects it (TypeError); runner's summary n_deg shows only the first (Tac) table Details: `PMID42623301/HANDBACK.md`.

## PMID34333829 (GSE164873)

- suitability.py:410 wrongly says sex/phv covariates rank-deficient (phv read as categorical); case_runner.py:474 gene lookup misses STRT _N suffix IDs; voom tool lacks covariates Details: `PMID34333829/HANDBACK.md`.

## PMID40122927 (GSE309457)

- finish record n_contrasts=2 omits joint V_vs_P table (case_runner); DEG tables lack gene symbols; 2/3 DEGs are unfiltered near-zero FPKM; GEO mislabels FPKM as counts Details: `PMID40122927/HANDBACK.md`.

## PMID42450348 (GSE299436)

- none blocking; suitability report doesn't flag the treatment-aligned PC1 (possible batch); symbol mapping not shown in summary Details: `PMID42450348/HANDBACK.md`.

## PMID39935788 (GSE270280)

- case_runner.py:1024 paper-gene lookup has no symbol aliases (Atp5mg/Atp5po=Atp5l/Atp5o missed); inspect doesn't flag read_count cols in mixed fpkm file Details: `PMID39935788/HANDBACK.md`.

## PMID43060636 (GSE287100)

- pydeseq2 dispersion trend fell back to mean-based silently (dds.py:822); runner takes one matrix file only (per-sex files needed prep script); per-sex output filenames identical Details: `PMID43060636/HANDBACK.md`.

## PMID37922340 (GSE220181)

- case_runner n_aligned ignores exclude_samples; formula recorded ~time but joint ran ~cell (decisions.json:767 vs :857); finish n_deg shows exploratory headline table Details: `PMID37922340/HANDBACK.md`.

## PMID39081972 (GSE203554)

- native.py:1205 fails the whole run at finish unless SVA covariates are named SV1..SV5 (the R executor's internal names); not in case-spec doc Details: `PMID39081972/HANDBACK.md`.

## PMID40267910 (GSE186251)

- deseq2_tools.py:192 unnamed gene column in DEG CSV; case_runner labels intentional exclusions "not_aligned"; undocumented balanced sample set (PC1 40%) Details: `PMID40267910/HANDBACK.md`.

## PMID42982205 (GSE343656)

- geo_tools.py:30/36 GBK mojibake in metadata text; case_runner summary headline_table/n_deg reflect only first table, control blank in multi-contrast cases Details: `PMID42982205/HANDBACK.md`.

## PMID30782076 (GSE115156)

- none blocking; only harmless pydeseq2 overflow warnings (pydeseq2/utils.py:1088) Details: `PMID30782076/HANDBACK.md`.

## PMID42722330 (GSE319401)

- r_de.R:360 sets ±Inf log2FC to NA so those genes drop out; case_runner.py:1017 silently gives ours=null for an unknown paper_counts key; joint pydeseq2 slow Details: `PMID42722330/HANDBACK.md`.
