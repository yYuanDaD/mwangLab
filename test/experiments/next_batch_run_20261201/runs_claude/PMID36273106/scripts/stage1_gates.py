import sys, pathlib, json
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))
from tools import native
import pandas as pd
RUN = pathlib.Path(__file__).resolve().parents[1]
PAPER = pathlib.Path(r"E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC9588010.paper.md")
GEO = pathlib.Path(r"E:/agent/mwangLab_pdf/data/GSE214544")
native.enable_native_mode()
run = native.RunRecorder(RUN, request="PMID 36273106 / GSE214544: effect of a single sprint-exercise bout on gene expression per cell type (scRNA-seq pseudobulk)",
                         platform_name="claude-code", decision_maker="claude-sonnet-5-5 agent session", case_ids=["PMID36273106"])
case = run.case("PMID36273106", "GSE214544")
paper = case.add_input(PAPER, "paper")
meta = case.add_input(GEO / "GSE214544_metadata.csv", "metadata")
tar = case.add_input(GEO / "GSE214544_RAW.tar", "matrix", label="GSE214544_RAW.tar (per-library 10x MEX)")

PT = {"metric": "FDR", "adjustment": "BH-type FDR (Wilcoxon, cells as replicates)", "cutoff": 0.05, "effect_metric": None,
      "effect_cutoff": None, "inclusive": False, "source_locator": "S4.6.p1",
      "additional_rule": "gene expressed in >50% of cells of the cluster both pre and post"}
case.decide("paper_reconstruction", final={
    "accessions": ["GSE214544"], "assay": "10x 3' scRNA-seq, human vastus lateralis mononuclear cells",
    "primary_estimand": "within-person pre (0 h) vs 3 h post single bout (3x30 s all-out sprints) transcriptional response, separately per annotated cell type",
    "planned_contrasts": ["post_vs_pre within each of 6 cell types (endothelial, mesenchymal, myogenic, pericyte, lymphoid, myeloid/monocyte); also within 3 myogenic subclusters (PAX7+, TNNI1+, TNNI2+)"],
    "sample_inclusion": "3 subjects (F 26, M 50, M 26) x pre/post = 6 biopsies; subject 3 libraries sequenced twice (8 GSM total)",
    "paper_method": "Wilcoxon signed-rank test per cluster, cells as replicates; Seurat/Scanpy, BBKNN, Leiden, DoubletFinder, scCATCH annotation",
    "paper_threshold": PT,
    "paper_counts": {"all_cell_types_total": 874, "unique": 535, "mesenchymal": 304, "endothelial": 281, "monocyte": 120, "myogenic": 111, "pericyte": 49, "lymphocyte": 9,
                     "myogenic_subclusters": {"PAX7": 255, "TNNI1": 138, "TNNI2": 51}},
    "repeated_measure_unit": "subject (same person pre and post)",
    "normalization": "scale 1e4 + log1p; cell-level",
    "cell_type_labels_deposited": False,
}, evidence=[paper, meta], paper={"locator": "S2.7.p1"}, confidence="high",
   reasoning="Paper defines a per-cell-type paired pre/post exercise effect; DE rule FDR<0.05 with >50% expression filter (S4.6.p1); counts from S2.7 and Fig 3b.")

case.decide("ownership", final={"accession": "GSE214544", "matrix_file": "GSE214544_RAW.tar (8 libraries, MEX)", "metadata_file": "GSE214544_metadata.csv", "owned": True,
    "checks": ["paper Data availability DA.p1 names GSE214544", "metadata: vastus lateralis, mononuclear cells, 3x30-s sprint, pre/post, Sex F/M/M and age 26/50/26 match Table 1", "8 GSM = 6 biopsies + 2 deep-seq re-runs of subject 3 (paper S2.2.p1)"]},
    evidence=[paper, meta, tar], paper={"locator": "DA.p1"}, confidence="high",
    reasoning="Accession, tissue, protocol, subject age/sex and the re-sequenced subject 3 all match the paper.")

# alignment: library -> GSM -> subject/condition (exact via the GSM id embedded in the file name, titles give subject number)
libs = {
    "GSM6611295": ("S1", "pre", "Sample 1 pre exercise"), "GSM6611296": ("S1", "post", "Sample 1 post exercise"),
    "GSM6611297": ("S2", "pre", "Sample 2 pre exercise"), "GSM6611298": ("S2", "post", "Sample 2 post exercise"),
    "GSM6611299": ("S3", "pre", "Sample 3 pre exercise"), "GSM6611300": ("S3", "post", "Sample 3 post exercise"),
    "GSM6611301": ("S3", "pre", "Sample 3 pre exercise (deep-seq)"), "GSM6611302": ("S3", "post", "Sample 3 post exercise (deep-seq)")}
m = pd.read_csv(GEO / "GSE214544_metadata.csv").set_index("geo_accession")
for g, (s, c, t) in libs.items():
    assert m.loc[g, "title"].replace("Skeletal muscle ", "") == t and m.loc[g, "characteristics_ch1.3.condition"].lower().startswith(c)
amap = pd.DataFrame([{"gsm": g, "title": t, "subject": s, "condition": c,
                      "used": g not in ("GSM6611299", "GSM6611300")} for g, (s, c, t) in libs.items()])
amap.to_csv(case.dir / "library_map.csv", index=False)
amap_ev = case.add_output(case.dir / "library_map.csv", "alignment_map")
bc = case.write_json("barcode_overlap.json", {"GSM6611299_in_GSM6611301": "15668/15668 barcodes", "GSM6611300_in_GSM6611302": "9588/9588 barcodes"}, "evidence")
case.decide("alignment", final={"method": "exact: GSM id in library file names == metadata geo_accession; subject from title ('Sample N') verified against sex/age", "key_column": "geo_accession",
    "n_aligned": 8, "n_metadata": 8, "coverage": 1.0,
    "cell_to_sample": "cell barcode -> library (files are per library), so every cell has sample, condition and subject",
    "technical_replicates": "subject 3 pre/post sequenced twice: the first-run libraries (GSM6611299/300) have every barcode contained in the deep-seq libraries (GSM6611301/302), i.e. the same cells; the deep-seq libraries are used and the first runs dropped to avoid counting cells twice (paper integrated them as separate samples)",
    "cell_type_source": "NOT deposited (no cell annotation file in GEO). Cells annotated by this session with marker-score lineages (declared deviation); see matrix/design gates",
    "cell_qc": "paper rules: 200<=genes<=3000, mito<15%, genes in >=20 cells; DoubletFinder NOT run (deviation)"},
    evidence=[meta, tar, amap_ev, bc], paper={"locator": "S2.2.p1"}, confidence="high",
    reasoning="Library to GSM to subject/condition is exact and consistent with Table 1; subject-3 deep-seq libraries are supersets of the first runs.")

# matrix: confirm raw UMI counts
import gzip, scipy.io as sio, numpy as np
X = sio.mmread(gzip.open(GEO / "_unpacked/GSM6611295_P15306_5001_matrix.mtx.gz")).tocsc()
vals = X.data
prof = {"library": "GSM6611295", "shape_genes_x_cells": list(X.shape), "all_integer": bool(np.all(vals == np.round(vals))), "min": float(vals.min()), "max": float(vals.max()),
        "median_umi_per_cell": float(np.median(np.asarray(X.sum(0)).ravel()))}
pe = case.write_json("matrix_profile.json", prof, "matrix_profile")
case.decide("matrix", final={"matrix_type": "raw counts", "unit": "10x UMI counts per cell (filtered matrix.mtx, Cell Ranger 3.1.0, GRCh38)", "recommended_method": "pseudobulk sum then DESeq2",
    "profile": prof, "feature_ids": "gene symbols (features.tsv col 2)"},
    evidence=[meta, tar, pe], paper={"locator": "S4.5.p1"}, confidence="high",
    reasoning="Integer UMI counts, GEO data_processing says MEX element = number of UMIs; summable to pseudobulk.")
print("stage1 ok")
