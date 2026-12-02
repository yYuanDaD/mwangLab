import sys, pathlib, json
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))
from tools import native
import pandas as pd
RUN = pathlib.Path(__file__).resolve().parents[1]
native.enable_native_mode()
run = native.RunRecorder.open(RUN)
case = run.case("PMID36273106")
man = json.loads((RUN / "pseudobulk_manifest.json").read_text())["manifest"]
paper = case.evidence_item("paper:PMC9588010.paper.md")
meta = case.evidence_item("metadata:GSE214544_metadata.csv")

cell_meta = RUN / "cell_metadata_assigned.csv"
ann_ev = case.add_output(RUN / "annotation_summary.csv", "cell_annotation_summary")
cm_ev = case.add_output(cell_meta, "cell_metadata")
man_ev = case.add_output(RUN / "pseudobulk_manifest.json", "pseudobulk_manifest")

frames, aligned = [], {}
for ct, v in man.items():
    a = native.align_to_metadata(v["counts_csv"], v["metadata_csv"], case.dir / "aligned" / ct)
    d = native.derive_columns(a["outputs"]["aligned_metadata"]["path"], case.dir / "aligned" / ct / "design_metadata.csv",
                              aliases={"subject": "sample", "cond": "condition"})
    aligned[ct] = {"counts": a["outputs"]["aligned_matrix"]["path"], "meta": str(case.dir / "aligned" / ct / "design_metadata.csv"), "n_aligned": a["n_aligned"], "n_metadata": a["n_metadata"], "derived": d}
    dm = pd.read_csv(aligned[ct]["meta"], index_col=0); dm.index = [f"{ct}|{i}" for i in dm.index]; frames.append(dm)
design_all = pd.concat(frames); design_all.to_csv(case.dir / "design_metadata_all_celltypes.csv")
(case.dir / "aligned" / "aligned_index.json").write_text(json.dumps(aligned, indent=1, default=str))
print({ct: (v["n_aligned"], v["n_metadata"]) for ct, v in aligned.items()})
print(design_all.head(8).to_string())

from tools import suitability as su
su.report(case_id="all_celltypes_strata", matrix_type="raw counts", metadata=design_all, factors=["cond"], references={"cond": "pre"}, subject="subject",
          planned=[f"cond_post_vs_pre_celltype-{c}" for c in man], strata=["celltype"], organism="Human", out_dir=case.dir / "suitability_strata_extra")
# recorded report: one cell type's own pseudobulk table (all six share the same 3-subject pre/post structure)
one = pd.read_csv(aligned["myogenic"]["meta"], index_col=0)
rep, sev, ssum = case.suitability(matrix_type="raw counts", metadata=one, factors=["cond"], references={"cond": "pre"}, subject="subject",
                                  planned=["cond_post_vs_pre"], organism="Human", matrix_csv=aligned["myogenic"]["counts"])
print(json.dumps(ssum, indent=1)); print(json.dumps(rep["comparisons"], indent=1, default=str)[:3000])
