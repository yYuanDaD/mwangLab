"""Papers an earlier screen excluded only because of the data type (microarray, single-cell,
methylation, non-coding RNA): with the routes of screen_multi.py they may now pass.
Writes rescreen_datatype.csv in the papers.csv format.

    python test/experiments/paper_screen_20261124/build_rescreen.py <experiments_dir>
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
csv.field_size_limit(1 << 30)
SCREENS = ["paper_screen_20261019/screen_fixed.csv", "paper_screen_20261027/screen.csv",
           "paper_screen_20261028/screen.csv"]
papers = {}
for f in ["paper_screen_20261019/papers.csv", "paper_screen_20261027/papers.csv", "paper_screen_20261028/papers.csv"]:
    for r in csv.DictReader(open(os.path.join(EXP, f), encoding="utf-8")):
        papers.setdefault(r["paper_id"], r)
local = [os.path.join(HERE, p) for p in ("screen.csv", "shard_b/screen.csv", "shard_c/screen.csv")]
for r in csv.DictReader(open(os.path.join(HERE, "papers.csv"), encoding="utf-8")):
    papers.setdefault(r["paper_id"], r)
out, seen = [], set()
for f in [os.path.join(EXP, s) for s in SCREENS] + local:
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["verdict"] != "excluded" or not r["reason"].startswith("unsupported_data_type"):
            continue
        if r["reason"].split(":", 1)[-1] in ("genome_variation", "chromatin", "other", "rnaseq"):
            continue
        if r["paper_id"] in seen:
            continue
        seen.add(r["paper_id"])
        p = papers.get(r["paper_id"], {})
        out.append({"paper_id": r["paper_id"], "source": (p.get("source") or r.get("source", "")) + "+rescreen",
                    "title": r["title"], "year": p.get("year", ""), "doi": r.get("doi", ""),
                    "pmid": p.get("pmid") or (r["paper_id"][4:] if r["paper_id"].startswith("PMID") else ""),
                    "pmcid": r.get("pmcid", ""), "pdf_url": p.get("pdf_url", ""),
                    "linked_gse": r.get("linked_gse", ""), "query": "rescreen:" + r["reason"]})
with open(os.path.join(HERE, "rescreen_datatype.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
from collections import Counter
print(len(out), Counter(o["query"].split(":", 2)[-1] for o in out).most_common())
