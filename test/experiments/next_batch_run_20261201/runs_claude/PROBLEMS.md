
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

## PMID36399890 (GSE175390)

- inspect finds no matrix when GEO has only CEL + GSM SOFT tables (tools/geo_tar.py:189); GPL21572 duplicate names; matrix built by prep script Details: `PMID36399890/HANDBACK.md`.

## PMID25605808 (GSE68161)

- no case_runner route from SOFT MAS5 tables for CEL-only series; no P-AND-Q threshold, so mismatch only raised after the run (tools/native.py:1205); SOFT read hits GBK decode error Details: `PMID25605808/HANDBACK.md`.

## PMID38217668 (GSE234278)

- scrna_tools.py:61 drops Ensembl IDs (duplicate symbols); scrna_tools.py:112 no per-sample MEX merge; geo_tar.py:189 can't unpack nested 10x tar Details: `PMID38217668/HANDBACK.md`.

## PMID34932867 (GSE175410)

- geo_tar.py:189 can't merge Bismark .cov (no RRBS merger); no CpG-to-gene annotation, so enrichment refused; methylation_tools.py:50 is two-arm only, beta input only Details: `PMID34932867/HANDBACK.md`.

## PMID43036167 (GSE334708)

- case_runner filter_low_counts has no mean-CPM rule (tools/case_runner.py:813); paper's filter applied by a prep script Details: `PMID43036167/HANDBACK.md`.

## PMID38003633 (GSE243228)

- .xls.gz read as TSV (case_runner.py:54, no xlrd); sex check & paper_gene_check fail on Affy probe IDs (suitability.py:458, case_runner.py:1009); no affy Details: `PMID38003633/HANDBACK.md`.

## PMID27117806 (GSE74469)

- case_runner.py:386-393 inspect ignores GSM VALUE tables in family SOFT (no matrix found); estimand_type placement undocumented in case-spec.md Details: `PMID27117806/HANDBACK.md`.

## PMID36499248 (GSE199465)

- inspect can't build matrix from SOFT GSM tables when RAW.tar is CEL-only (tools/geo_tar.py:189); no array probe→symbol mapping in case-spec route Details: `PMID36499248/HANDBACK.md`.

## PMID20003209 (GSE18801)

- case_runner.py:366 + geo_tar.py:189 have no CEL/SOFT/series-matrix route (needed prep script); grp only in design_metadata.csv; no probe→symbol collapse in case spec Details: `PMID20003209/HANDBACK.md`.

## PMID19092138 (GSE12155)

- limma_tools.py:115 list covariate_columns crashes (needs str); inspect gives no SOFT-table matrix route; paper-gene lookup needs probe-to-gene mapping Details: `PMID19092138/HANDBACK.md`.

## PMID19936205 (GSE17620)

- case_runner.py:1008 gene check null for probe IDs (no probe→symbol map); inspect skips SOFT GSM tables; geo_tar.py:189 CEL tar unsupported, no RMA executor Details: `PMID19936205/HANDBACK.md`.

## PMID34373721 (GSE179199;GSE179201)

- inspect gives no matrix for .gpr-only tars and ignores GEO SOFT sample tables (prep script needed); metadata CSV has mojibake (µε/°C) Details: `PMID34373721/HANDBACK.md`.

## PMID42989977 (GSE335793)

- suitability.py:411-419 two subject-level covariates wrongly flagged not_analyzable; inspect can't read SOFT-only values; multigroup AveExpr = logFC; sex check no_markers Details: `PMID42989977/HANDBACK.md`.

## 46971a8e490c352ba5566104f065a753b3534ee5 (GSE68585)

- limma_tools.py:115 crashes on list covariate_columns; case_runner.py:1024 gene check null for probe IDs; geo_tar.py:295 no SOFT fallback for Agilent RAW.tar Details: `46971a8e490c352ba5566104f065a753b3534ee5/HANDBACK.md`.

## PMID34109424 (GSE168711;GSE168712)

- inspect TypeError on legend-headed miRNA CSV (case_runner.py:397-413); MSTRG/ciRNA IDs typed gene_symbol (native.py:688); _column_groups wrong hint for prefixed cols (case_runner.py:316) Details: `PMID34109424/HANDBACK.md`.

## PMID35927269 (GSE175622)

- geo_tar.py:295 can't read Agilent FE files; suitability.py:377 fails whole case on nested slide (fixed via strata); suitability.py:49 says FPKM for array matrix Details: `PMID35927269/HANDBACK.md`.

## 0a760fcd9c203cf73b1e44ed6a9941dd4549b51e (GSE110298)

- limma_tools.py:88 no continuous route (needs 2-group selector); de_common.py:45 names slope male_vs_female; inspect skips SOFT tables when tar is CEL; paper_genes can't map probes Details: `0a760fcd9c203cf73b1e44ed6a9941dd4549b51e/HANDBACK.md`.

## db39ca83cf47a94eb02bce6b39d4fdd9e9155255 (GSE109657)

- case-spec.md:63 says limma takes alpha but limma_tools.py:17 rejects it; inspect can't use SOFT-only array values; GPL16686 has no symbols (RefSeq covers ~32% of probes) Details: `db39ca83cf47a94eb02bce6b39d4fdd9e9155255/HANDBACK.md`.

## 37434ca82c9311e744cd3cc86ed14eae4a85c194 (GSE20319;GSE20536)

- inspect parse error on GSE20319 non-normalized.txt.gz (comment lines, "Sample N" header); spec schema rejects the `execution` gate that the skill lists; inspect has no route to normalized SOFT values. Details: `37434ca82c9311e744cd3cc86ed14eae4a85c194/HANDBACK.md`.

## 30607d3a2f9a742ac49fa7c32d9e7acea863897d (GSE267903)

- case_runner.py:739 merges the RAW.tar before any gate, so an IDAT-only series cannot record a refusal (worked around); no SeSAMe/IDAT executor; inspect gives no hint Details: `30607d3a2f9a742ac49fa7c32d9e7acea863897d/HANDBACK.md`.

## PMID23341572 (GSE43471)

- No quantile-normalization transform in case_runner (needed a prep script, tools/case_runner.py:52); paper gene lookup can't map ILMN probes; inspect misparses the GEO '#' header line Details: `PMID23341572/HANDBACK.md`.

## df31c629e51fd5c19fc2bb2ca4b30c47e234ec19 (GSE43219;GSE66334)

- case_runner.py:674-683 swallows a KeyError and native.py:1205 then gives a misleading error; Agilent FE tar not mergeable; normalize_keys error unclear; probe-level paper_genes lookup fails. Details: `df31c629e51fd5c19fc2bb2ca4b30c47e234ec19/HANDBACK.md`.

## PMID40395774 (GSE289853)

- scrna_tools._load_scrna (L84-92) can't take per-library MTX without cell labels; inspect merges nested MTX tar.gz as no_supported_members; recode on undefined column error is cryptic (native.py:471) Details: `PMID40395774/HANDBACK.md`.

## PMID37307577 (GSE208205)

- pydeseq2 overflow warnings (utils.py:1088); inspect cannot merge 10x-MTX RAW.tar (needs prep script); suitability levels pool strata (9/9); no paper_threshold form for unstated cutoff Details: `PMID37307577/HANDBACK.md`.

## PMID37077913 (GSE212740)

- case_runner cannot record a no-matrix refusal (spec needs matrix or raw_tar). raw_tar fails at native.py:626 on the nested 10x .tar.gz, so 0 contract records. Details: `PMID37077913/HANDBACK.md`.

## PMID36273106 (GSE214544)

- none observed; usage limit reached after inspect only, so no case spec was written. HANDBACK.md has the resume notes. Details: `PMID36273106/HANDBACK.md`.

## 9065daee0a30db469d33f661de1fda2c4760fafe (GSE220928;GSE220899)

- disk E: full, crashed at native.py:1106; no CEL/RMA executor; case spec cannot express a no-matrix series; HANDBACK.md not written Details: `9065daee0a30db469d33f661de1fda2c4760fafe/HANDBACK.md`.

## PMID37988600 (GSE161750;GSE244359)

- Usage limit reached and the disk filled (ENOSPC), so HANDBACK.md was not written. `subset` goes on the execution, not in `args`; `covariate_columns` must be a string, not a list. Details: `PMID37988600/HANDBACK.md`.

## PMID39751206 (GSE193730)

- Rerun died on a 0-byte decisions.json (decision_contract.py:403); boys' DEG CSV also 0 bytes. The first run hit the 10-min cap on the 808k-probe matrix. inspect can't read the decimal-comma beta CSV. Details: `PMID39751206/HANDBACK.md`.

## PMID36273106 (GSE214544)

- suitability.py:361 calls subject a non-block under strata; geo_tar.py:185 skips 10x MEX tars; no cell labels deposited, so cell types self-annotated Details: `PMID36273106/HANDBACK.md`.

## 9065daee0a30db469d33f661de1fda2c4760fafe (GSE220928;GSE220899)

- case_runner cannot record a stop for a series with no matrix (native.py:626 raises on a CEL-only RAW.tar). The repo has no CEL/RMA executor. Details: `9065daee0a30db469d33f661de1fda2c4760fafe/HANDBACK.md`.

## PMID34732809 (GSE121972)

- case_runner inspect hung on a RAW.tar-only series (no SOFT fallback; I built the matrix from SOFT myself). Unmatched `planned` names raised no error; the alias/subset error doesn't list columns. Details: `PMID34732809/HANDBACK.md`.

## PMID34857871 (GSE117070)

- case_runner can't record a no-matrix stop (needs matrix or raw_tar; native.py:626 raises on CEL tar, 0 records); no RMA/affy executor; inspect gives no hint. Details: `PMID34857871/HANDBACK.md`.

## PMID37988600 (GSE161750;GSE244359)

- limma_tools.py:115 covariate_columns needs a comma string, a list crashes; inspect finds no matrix when values sit only in SOFT tables; GEO says biopsies were post-acute-bout, the paper says resting Details: `PMID37988600/HANDBACK.md`.

## PMID23555298 (GSE47881)

- case_runner inspect finds no matrix for CEL-only GSE47881 (no SOFT VALUE-table fallback), so a prep script rebuilt MAS5 values; none else Details: `PMID23555298/HANDBACK.md`.

## PMID20502695 (GSE19062)

- case_runner.py:1018 paper_counts key needs "joint/<name>" or comparison silently null; no spec option to drop matrix columns or map probes to genes, so a prep script was needed. Details: `PMID20502695/HANDBACK.md`.

## PMID38697940 (GSE232700)

- `subset` in args fails (must sit on the execution); inspect lists a DE result table as a matrix; edgeR has no blocking term (tools/edger_tools.py:38) Details: `PMID38697940/HANDBACK.md`.

## PMID37937369 (GSE209885)

- run_limma_analysis (limma_tools.py:17) rejects `alpha` though case-spec.md and case_runner.py:1120 imply it; the RAW.tar merge can't parse Agilent files, so a prep script was needed Details: `PMID37937369/HANDBACK.md`.

## PMID40399268 (GSE28422)

- inspect finds no matrix (only SOFT tables and CEL tar), so I built one with a prep script; paper_genes lookups gave an empty comparison block Details: `PMID40399268/HANDBACK.md`.

## PMID34934441 (GSE184226)

- case_runner inspect found no matrix (RAW.tar holds Agilent FE files, ParserError), so the matrix was built from SOFT sample tables; platform has no gene symbols, so enrichment not run. Details: `PMID34934441/HANDBACK.md`.

## PMID36915683 (GSE201202)

- limma_tools.py:17 has no alpha arg though case-spec.md lists it; runner can't apply a joint p and FDR rule; inspect found no matrix in CEL-only GSE (built one from SOFT tables). Details: `PMID36915683/HANDBACK.md`.

## PMID29416570 (GSE109474;GSE109475)

- run_joint_deseq2 rejects filter_low_counts inside args (works as sibling of args); matrix.final=null rejected by spec validator; edgeR with blocking unavailable, so DESeq2 was used. Details: `PMID29416570/HANDBACK.md`.

## PMID32587527 (GSE144627)

- none blocking; pydeseq2 overflow warnings in pydeseq2/utils.py:1088; the paper's filtering and pairing aren't stated, so counts differ Details: `PMID32587527/HANDBACK.md`.

## PMID42759499 (GSE315652)

- case_runner can't record a stopped case with no matrix; raw_tar:true fails at native.py:626 (no CEL/CHP support), so 0 records were written. Details: `PMID42759499/HANDBACK.md`.

## PMID30837897 (GSE125830)

- case_runner needs a matrix or raw_tar, so a stop for missing matrix can't be recorded (raw_tar raises at native.py:626); the repo has no CEL/RMA executor. Details: `PMID30837897/HANDBACK.md`.

## PMID22378772 (GSE32391)

- limma_tools.py:17 run_limma_analysis rejects `alpha` though case-spec.md says args are "as DESeq2"; inspect can't parse Illumina non-normalized files (needed a prep script). Details: `PMID22378772/HANDBACK.md`.

## PMID23289938 (GSE34788)

- inspect finds no matrix for CEL-only series (series matrix fetched by hand); case_runner "ours" count shows null for doubled table name; GBK decode error on series matrix Details: `PMID23289938/HANDBACK.md`.

## PMID30246800 (GSE117654)

- Runner comparison shows ours=null for all 3 tables (joint/<name> vs plain paper_counts keys); not traced to file:line Details: `PMID30246800/HANDBACK.md`.

## PMID20176680 (GSE13623)

- inspect finds no matrix because the series has none; it doesn't read SOFT sample tables, so I used a prep script. Summary n_deg=0 and headline table cover only the first contrast. No file:line looked up. Details: `PMID20176680/HANDBACK.md`.

## PMID21717121 (GSE28498)

- No matrix file on GEO, so I rebuilt one from the SOFT sample tables. limma `covariate_columns` takes a string, and a list raises an error (limma_tools.py:115). Details: `PMID21717121/HANDBACK.md`.

## PMID33913170 (GSE162392)

- case_runner can't record any gate for a series with no matrix (native.py:626 merge_raw_tar, no_supported_members); I used a hand-made rDNA evidence matrix as a workaround. Details: `PMID33913170/HANDBACK.md`.

## 9d23cf12717746885674495e76920abcd07b322a (GSE126296)

- run_limma_analysis (limma_tools.py:17-28) lacks the documented `alpha` argument; suitability sex check falsely flags GSM3595769 (Y genes confirm metadata); proteomics text in array "Required data" row Details: `9d23cf12717746885674495e76920abcd07b322a/HANDBACK.md`.

## PMID20739510 (GSE24215)

- none blocking; inspect found no matrix (Agilent raw files in the tar), so I built one from SOFT tables with a hand-written prep script Details: `PMID20739510/HANDBACK.md`.
