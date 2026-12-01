"""limma-voom executor: TMM normalisation before voom (and the opt-out for paper reproduction).

Run:  PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe test/unit/test_limma_voom_tmm.py

Synthetic raw counts, 3 control vs 3 treatment, with treatment libraries ~4x deeper and a
strong composition shift: 10% of genes go up 8x in treatment, so without normalisation
factors every unchanged gene looks down-regulated (log-CPM is diluted by the DE genes).
TMM should centre the unchanged genes on log2FC ~ 0; normalization="none" should not.
Needs Rscript with limma + edgeR; skips otherwise.
"""

import json
import os
import sys
import tempfile

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
os.chdir(_ROOT)
sys.path.insert(0, _ROOT)

import numpy as np
import pandas as pd

from tools.limma_voom_tools import _find_rscript, _normalize_method_name, run_limma_voom_analysis

_COLUMNS = ["baseMean", "log2FoldChange", "stat", "pvalue", "padj", "B"]
N_GENES, N_DE = 2000, 200


def _synthetic(tmpdir):
    rng = np.random.default_rng(7)
    base = rng.gamma(shape=2.0, scale=150.0, size=N_GENES) + 5
    fold = np.ones(N_GENES)
    fold[:N_DE] = 8.0
    ctrl_depth = [1.0, 1.2, 0.8]
    trt_depth = [4.0, 4.5, 3.5]
    cols, data = [], []
    for i, d in enumerate(ctrl_depth):
        cols.append(f"C{i + 1}")
        data.append(rng.negative_binomial(10, 10 / (10 + base * d)))
    for i, d in enumerate(trt_depth):
        cols.append(f"T{i + 1}")
        mu = base * fold * d
        data.append(rng.negative_binomial(10, 10 / (10 + mu)))
    genes = [f"G{i:04d}" for i in range(N_GENES)]
    counts = pd.DataFrame(np.array(data).T, index=genes, columns=cols)
    meta = pd.DataFrame({"group": ["ctrl"] * 3 + ["trt"] * 3}, index=cols)
    cpath, mpath = os.path.join(tmpdir, "counts.csv"), os.path.join(tmpdir, "meta.csv")
    counts.to_csv(cpath)
    meta.to_csv(mpath)
    return cpath, mpath


def _run(cpath, mpath, out, **kw):
    msg = run_limma_voom_analysis.invoke({
        "counts_csv": cpath, "metadata_csv": mpath, "design_column": "group",
        "control_group": "ctrl", "treatment_group": "trt", "output_dir": out, **kw})
    deg = os.path.join(out, "DEG_results_trt_vs_ctrl.csv")
    assert os.path.isfile(deg), msg
    res = pd.read_csv(deg, index_col=0)
    with open(os.path.splitext(deg)[0] + ".voom.json", encoding="utf-8") as fh:
        report = json.load(fh)
    return msg, res, report


def test_method_name_validation():
    assert _normalize_method_name("tmm") == "TMM"
    assert _normalize_method_name("NONE") == "none"
    assert _normalize_method_name("") == "TMM"
    try:
        _normalize_method_name("quantile")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown normalization accepted")
    msg = run_limma_voom_analysis.invoke({
        "counts_csv": "x.csv", "metadata_csv": "y.csv", "design_column": "group",
        "control_group": "a", "treatment_group": "b", "normalization": "quantile",
        "output_dir": tempfile.mkdtemp(prefix="voom_bad_")})
    assert "unknown normalization" in msg, msg
    print("[validation] normalization names checked")


def test_tmm_vs_none():
    if not _find_rscript():
        print("SKIP: Rscript not found.")
        return
    tmpdir = tempfile.mkdtemp(prefix="voom_tmm_test_")
    cpath, mpath = _synthetic(tmpdir)

    msg_tmm, res_tmm, rep_tmm = _run(cpath, mpath, os.path.join(tmpdir, "tmm"))
    if "edgeR is required" in msg_tmm:
        print("SKIP: edgeR not installed in R.")
        return
    msg_none, res_none, rep_none = _run(cpath, mpath, os.path.join(tmpdir, "none"),
                                        normalization="none", padj_cutoff=0.1, lfc_cutoff=0)

    # Output CSV columns unchanged.
    assert list(res_tmm.columns) == _COLUMNS, list(res_tmm.columns)
    assert list(res_none.columns) == _COLUMNS, list(res_none.columns)

    # Normalisation recorded in the report and the summary.
    assert rep_tmm["normalization"] == "TMM" and rep_none["normalization"] == "none"
    nf_tmm = [s["norm.factors"] for s in rep_tmm["samples"]]
    nf_none = [s["norm.factors"] for s in rep_none["samples"]]
    assert all(f == 1 for f in nf_none), nf_none
    assert max(nf_tmm) / min(nf_tmm) > 1.5, nf_tmm   # composition shift picked up
    assert "Normalization: TMM" in msg_tmm and "Normalization: none" in msg_none

    # Summary states the thresholds actually used (no hard-coded rule).
    assert "padj < 0.05, |log2FC| > 1" in msg_tmm, msg_tmm
    assert "padj < 0.1):" in msg_none and "|log2FC| >" not in msg_none, msg_none
    assert rep_none["padj_cutoff"] == 0.1 and rep_none["lfc_cutoff"] == 0

    null = [f"G{i:04d}" for i in range(N_DE, N_GENES)]
    de = [f"G{i:04d}" for i in range(N_DE)]
    med_tmm = float(res_tmm.loc[null, "log2FoldChange"].median())
    med_none = float(res_none.loc[null, "log2FoldChange"].median())
    de_tmm = float(res_tmm.loc[de, "log2FoldChange"].median())
    print(f"[tmm] null median log2FC TMM={med_tmm:+.3f} none={med_none:+.3f}; "
          f"DE median TMM={de_tmm:+.3f} (true +3); norm factors {np.round(nf_tmm, 3).tolist()}")
    assert abs(med_tmm) < 0.2, med_tmm           # TMM centres unchanged genes
    assert med_none < -0.5, med_none             # no TMM: unchanged genes look down
    assert abs(de_tmm - 3.0) < 0.5, de_tmm       # TMM recovers the true fold change

    # Without TMM many unchanged genes are called significant; with TMM few are.
    fp_tmm = int((res_tmm.loc[null, "padj"] < 0.05).sum())
    fp_none = int((res_none.loc[null, "padj"] < 0.05).sum())
    print(f"[tmm] unchanged genes at padj<0.05: TMM={fp_tmm} none={fp_none} (of {len(null)})")
    assert fp_tmm < fp_none, (fp_tmm, fp_none)
    assert fp_tmm < 0.05 * len(null), fp_tmm


if __name__ == "__main__":
    test_method_name_validation()
    test_tmm_vs_none()
    print("\nAll limma-voom TMM tests passed.")
