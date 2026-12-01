"""Value-based matrix type evidence: native.profile_matrix["count_evidence"], CPM routes in
tools/suitability.py, and CPM in decision_contract.matrix_family. Synthetic data, NO LLM,
NO network.

Run:  python test/unit/test_count_evidence.py
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

from tools import native  # noqa: E402
from tools import suitability as su  # noqa: E402
from tools.decision_contract import matrix_family  # noqa: E402


def _raw_counts(n=6, genes=4000, depth=2e7, phi=0.1, seed=0):
    """Negative-binomial counts with unequal library sizes, as from featureCounts."""
    rng = np.random.default_rng(seed)
    p = rng.lognormal(0, 2.5, genes)
    p /= p.sum()
    libs = depth * rng.uniform(0.6, 1.4, n)
    mu = np.outer(p, libs)
    counts = rng.negative_binomial(1 / phi, (1 / phi) / (1 / phi + mu))
    return pd.DataFrame(counts, index=[f"G{i}" for i in range(genes)], columns=[f"S{j}" for j in range(n)])


def _cpm(counts):
    return counts / counts.sum(axis=0) * 1e6


def _tpm(counts, seed=1):
    lengths = np.random.default_rng(seed).uniform(500, 5000, counts.shape[0])
    rate = counts.div(lengths, axis=0)
    return rate / rate.sum(axis=0) * 1e6


def _evidence(frame):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "m.csv"
        frame.to_csv(path)
        return native.profile_matrix(path)["count_evidence"]


def _meta(n=6):
    return pd.DataFrame({"grp": ["sed"] * (n // 2) + ["ex"] * (n - n // 2)},
                        index=pd.Index([f"S{j}" for j in range(n)], name="sample"))


class CountEvidenceTests(unittest.TestCase):
    def test_raw_counts(self):
        ev = _evidence(_raw_counts())
        self.assertEqual(ev["verdict"], "raw_counts_likely", ev)
        self.assertEqual(ev["dispersion"]["pattern"], "poisson_or_wider", ev)
        self.assertFalse(ev["column_sums_equal"])

    def test_cpm(self):
        ev = _evidence(_cpm(_raw_counts()))
        self.assertEqual(ev["verdict"], "normalized_likely", ev)
        self.assertTrue(ev["column_sums_equal"] and ev["column_sums_near_1e6"], ev)

    def test_filtered_cpm_and_rounded_cpm(self):
        counts = _raw_counts()
        cpm = _cpm(counts)
        filtered = cpm[(cpm > 1).sum(axis=1) >= 3]          # edgeR-style filter after CPM: sums vary
        self.assertEqual(_evidence(filtered)["verdict"], "normalized_likely")
        rounded = np.rint(cpm).astype(int)                     # integers that are not counts
        ev = _evidence(rounded)
        self.assertEqual(ev["verdict"], "normalized_likely", ev)

    def test_log2_cpm(self):
        ev = _evidence(np.log2(_cpm(_raw_counts()) + 2))       # limma "prior count" log-CPM
        self.assertEqual(ev["verdict"], "normalized_likely", ev)

    def test_tpm(self):
        ev = _evidence(_tpm(_raw_counts()))
        self.assertEqual(ev["verdict"], "normalized_likely", ev)

    def test_existing_fields_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "m.csv"
            _raw_counts().to_csv(path)
            prof = native.profile_matrix(path)
        for key in ("n_features", "n_samples", "integer_fraction", "candidates", "min", "max", "median"):
            self.assertIn(key, prof)
        self.assertTrue(prof["candidates"][0].startswith("raw_counts"))


class CpmRouteTests(unittest.TestCase):
    def test_required_data_cpm(self):
        for label in ("CPM", "log2CPM (prior count 2)", "logCPM", "counts per million", "log2 CPM counts"):
            self.assertEqual(su.required_data(label)["key"], "bulk_rnaseq_cpm", label)
        self.assertEqual(su.required_data("raw counts")["key"], "bulk_rnaseq_counts")
        self.assertNotIn("DESeq2", su.required_data("log2CPM (prior count)")["route"])
        self.assertEqual(su.check_data_type("CPM")["status"], "pass")

    def test_count_method_on_cpm_label_warns(self):
        dt = su.check_data_type("log2CPM", method="DESeq2")
        self.assertEqual(dt["status"], "partial")
        self.assertTrue(dt["warnings"])
        self.assertEqual(su.check_data_type("log2CPM", method="limma")["status"], "pass")

    def test_count_route_on_normalized_values_warns(self):
        ev = _evidence(_cpm(_raw_counts()))
        dt = su.check_data_type("raw_counts", count_evidence=ev)
        self.assertEqual(dt["status"], "partial", dt)
        self.assertIn("look normalised", dt["warnings"][0])
        self.assertEqual(su.check_data_type("raw_counts", count_evidence=_evidence(_raw_counts()))["status"], "pass")

    def test_report_measures_matrix(self):
        meta = _meta()
        with tempfile.TemporaryDirectory() as tmp:
            norm = Path(tmp) / "cpm.csv"
            _cpm(_raw_counts()).to_csv(norm)
            r = su.report(case_id="toy", matrix_type="raw counts", metadata=meta, factors=["grp"],
                          matrix_csv=norm, out_dir=Path(tmp) / "a")
            self.assertEqual(r["verdict"], "partially_analyzable", (r["failed"], r["warnings"]))
            self.assertIn("data_type", r["warnings"])
            md = (Path(tmp) / "a" / "suitability.md").read_text(encoding="utf-8")
            self.assertIn("values: normalized_likely", md)
            raw = Path(tmp) / "raw.csv"
            _raw_counts().to_csv(raw)
            ok = su.report(case_id="toy", matrix_type="raw counts", metadata=meta, factors=["grp"],
                           matrix_csv=raw, out_dir=Path(tmp) / "b")
            self.assertNotIn("data_type", ok["warnings"])
            self.assertEqual(ok["checks"]["data_type"]["count_evidence"]["verdict"], "raw_counts_likely")


class MatrixFamilyTests(unittest.TestCase):
    def test_cpm_family(self):
        self.assertEqual(matrix_family("CPM"), "linear_normalized")
        self.assertEqual(matrix_family("counts per million (edgeR cpm)"), "linear_normalized")
        self.assertEqual(matrix_family("log2CPM (prior count 2)"), "log_scale")
        self.assertEqual(matrix_family("TMM-normalized CPM"), "linear_normalized")
        self.assertEqual(matrix_family("Raw integer counts (featureCounts)"), "raw_counts")
        self.assertEqual(matrix_family("RMA"), "log_scale")


if __name__ == "__main__":
    unittest.main()
