"""case_runner keys paired_change tables per follow-up (211-paper run: h3 overwritten by h24).

Runs tools.multigroup_tools paired_change on a synthetic two-follow-up design, then checks
that tools.case_runner.result_table_keys gives each follow-up its own key and file, that a
single follow-up keeps the old ``execution/contrast`` key, that collisions raise, and that
the headline (_finish) and study comparison name the table they read.

Run: PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe test/unit/test_case_runner_followups.py
"""
import os
import shutil
import sys
from types import SimpleNamespace

_HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(os.path.dirname(_HERE)))
sys.path.insert(0, os.path.dirname(os.path.dirname(_HERE)))

import numpy as np
import pandas as pd

from tools import case_runner, native
from tools.multigroup_tools import run_multigroup_analysis

ROOT = os.path.join("test", "output", "test_case_runner_followups")
shutil.rmtree(ROOT, ignore_errors=True)
os.makedirs(ROOT)
failures = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


def raises(fn):
    try:
        fn()
    except native.NativeToolError as exc:
        return str(exc)
    return None


# synthetic log-scale matrix: 8 subjects (4 SED, 4 EX) x pre/h3/h24
rng = np.random.default_rng(11)
genes = [f"G{i}" for i in range(200)]
rows, cols = [], {}
for s in range(8):
    arm = "SED" if s < 4 else "EX"
    base = rng.normal(8, 1, len(genes))
    for t in ("pre", "h3", "h24"):
        sid = f"S{s}_{t}"
        shift = np.zeros(len(genes))
        if arm == "EX" and t != "pre":
            shift[:20] = 2.0 if t == "h3" else 0.5
        cols[sid] = base + shift + rng.normal(0, 0.2, len(genes))
        rows.append({"sample": sid, "subject": f"S{s}", "time": t, "arm": arm})
pd.DataFrame(cols, index=genes).to_csv(os.path.join(ROOT, "matrix.csv"))
pd.DataFrame(rows).set_index("sample").to_csv(os.path.join(ROOT, "metadata.csv"))
contrast = [{"name": "change_EX_vs_SED", "coefficients": {"C(arm)[T.SED]": -1.0}}]


def paired(followups, out):
    plan = {"analysis_type": "paired_change", "subject_column": "subject", "time_column": "time",
            "baseline_level": "pre", "followup_levels": followups, "group_column": "arm",
            "formula": "~ C(arm)", "contrasts": contrast}
    return run_multigroup_analysis(os.path.join(ROOT, "matrix.csv"), os.path.join(ROOT, "metadata.csv"),
                                   plan, os.path.join(ROOT, out))


two = paired(["h3", "h24"], "two")["results"]
keys = case_runner.result_table_keys("pc", two)
check(keys == ["pc/change_EX_vs_SED@h3", "pc/change_EX_vs_SED@h24"], f"two follow-ups get own keys: {keys}")
check(len({r["path"] for r in two}) == 2, "two follow-ups write two files")
n = {k: int((pd.read_csv(r["path"], index_col=0)["padj"] < 0.05).sum()) for k, r in zip(keys, two)}
check(n[keys[0]] != n[keys[1]], f"the two follow-up tables differ (h3 not overwritten): {n}")

one = paired(["h3"], "one")["results"]
check(case_runner.result_table_keys("pc", one) == ["pc/change_EX_vs_SED"],
      "single follow-up keeps the old execution/contrast key")

err = raises(lambda: case_runner.result_table_keys("pc", [{**r, "followup_level": None} for r in two]))
check(err and "followup_level" in err, f"repeated contrast without follow-up level raises: {err}")
err = raises(lambda: case_runner.result_table_keys("pc", [two[0], {**two[1], "path": two[0]["path"]}]))
check(err and "same file" in err, f"two tables in one file raise: {err}")
err = raises(lambda: case_runner.result_table_keys("pc", [two[0], {**two[0]}]))
check(err and "same key" in err, f"same contrast and follow-up twice raises: {err}")

# headline and study comparison name the per-follow-up tables they read
cr = object.__new__(case_runner.CaseRun)
finish_args = {}
cr.case = SimpleNamespace(finish=lambda **kw: finish_args.update(kw) or kw, records=[])
cr.spec = SimpleNamespace(executions=[SimpleNamespace(name="pc", role="primary")],
                          gates=SimpleNamespace(design=SimpleNamespace(planned=["change_EX_vs_SED"])))
cr.result = {}
cr.outputs = {k: {"deg_csv": r["path"],
                  "applied": {**native.apply_threshold(r["path"], metric="padj", cutoff=0.05)}}
              for k, r in zip(keys, two)}
cr._finish()
check(cr.result.get("headline_table") == keys[0] and finish_args["n_deg"] == n[keys[0]],
      f"headline reads the first planned follow-up and names it: {cr.result.get('headline_table')} "
      f"n_deg={finish_args.get('n_deg')} expected {n[keys[0]]}")

recorded = {}
cr.decide = lambda stage, gate, final, ev, **kw: recorded.update(final) or True
cr.case.write_json = lambda *a, **k: None
cr.spec.gates.design.organism = "Mouse"
st = SimpleNamespace(paper_genes={}, paper_counts={"pc/change_EX_vs_SED": 20}, final={})
cr._study(st, [], {})
row = recorded["comparison"]["pc/change_EX_vs_SED"]
check(row["ours"] is None and row.get("per_followup") == n,
      f"study comparison lists every follow-up instead of one: {row}")

print("\nRESULT:", "FAIL" if failures else "PASS", f"({len(failures)} failed)")
sys.exit(1 if failures else 0)
