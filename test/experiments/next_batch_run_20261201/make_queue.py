"""Write queue.csv and run_order.txt for the next-batch run from the screen's reviewed list(s).

    python test/experiments/next_batch_run_20261201/make_queue.py <reviewed.csv> [<reviewed.csv> ...]

Only rows with decision == keep are queued. paper_md is the absolute path of the paper's
.paper.md in the screen folders, or empty (the session then reads the abstract and GEO record).
Rows already in queue.csv keep their number; new rows are appended.
"""
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCREEN = r"E:\agent\mwangLab\test\experiments\paper_screen_20261124"
md = {os.path.basename(p)[:-len(".paper.md")]: p for p in glob.glob(os.path.join(SCREEN, "**", "*.paper.md"), recursive=True)}
qpath = os.path.join(HERE, "queue.csv")
old = list(csv.DictReader(open(qpath, encoding="utf-8"))) if os.path.exists(qpath) else []
have = {r["paper_id"] for r in old}
rows = list(old)
MAX = int(os.environ.get("QUEUE_MAX", "0"))  # stop at this many queued rows (0 = no cap)
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f, encoding="utf-8-sig")):
        if r["decision"] != "keep" or r["paper_id"] in have or (MAX and len(rows) >= MAX):
            continue
        have.add(r["paper_id"])
        rows.append({"n": str(len(rows) + 1), "paper_id": r["paper_id"], "gse": r["gse"], "route": r["route"],
                     "data_type": r.get("data_type") or ("bulk RNA-seq" if r["route"] in ("counts", "limma") else r["route"]),
                     "taxon": r["taxon"], "title": r["title"],
                     "paper_md": md.get(r["pmcid"], "") if r.get("pmcid") else ""})
with open(qpath, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["n", "paper_id", "gse", "route", "data_type", "taxon", "title", "paper_md"])
    w.writeheader()
    w.writerows(rows)
# Papers with full text first, then those without (as in the 211 run).
order = [r["n"] for r in rows if r["paper_md"]] + [r["n"] for r in rows if not r["paper_md"]]
open(os.path.join(HERE, "run_order.txt"), "w").write(",".join(order))
print(len(rows), "queued;", sum(bool(r["paper_md"]) for r in rows), "with full text")
