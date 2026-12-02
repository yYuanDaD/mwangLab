"""Approved screener (94d6028) with routes for more data types (owner 2026-12-01: "加入芯片",
"我们可以支持多种数据类型"). The screening layers are unchanged; only the data-type gate and the
route are widened:

  microarray, ncrna_array   the GEO series matrix holds the normalised values -> limma (array)
  methylation               series-matrix beta values -> limma on M-values
  scrnaseq                  per-sample count files -> pseudobulk, then the counts route
  ncrna_seq                 same file checks as bulk RNA-seq

Run from a folder holding tools/ of 94d6028, like the screener itself:

    python E:/agent/mwangLab/test/experiments/paper_screen_20261124/screen_multi.py <papers.csv> --out <dir>
"""
import os
import sys

sys.path.insert(0, os.getcwd())
from tools import paper_screen as sc  # noqa: E402

ARRAY = {"microarray", "ncrna_array"}
ROUTES = "rnaseq,microarray,ncrna_array,methylation,scrnaseq,ncrna_seq"
sc.ROUTE.update({"series_matrix": "limma_array", "series_matrix_methylation": "limma_methylation",
                 "single_cell_pseudobulk": "pseudobulk"})
_orig = sc.judge_series


def judge_series(info, files, design, routes=sc.SUPPORTED_ROUTES, organisms=None, counts_only=False):
    if info and files is not None:
        types = set(info["data_type"].split("+"))
        if not types & {"rnaseq", "ncrna_seq", "scrnaseq"} and types & (ARRAY | {"methylation"}):
            files["status"] = "series_matrix_methylation" if "methylation" in types else "series_matrix"
        elif "scrnaseq" in types or files["status"] == "single_cell":
            files["status"] = "single_cell_pseudobulk"
    return _orig(info, files, design, routes, organisms, counts_only)


sc.judge_series = judge_series

if __name__ == "__main__":
    argv = sys.argv[1:]
    sys.exit(sc._main(["screen"] + argv + ["--routes", ROUTES]))
