"""Print the subagent prompt (PROMPT.md) for rows of queue.csv.

    python test/experiments/next_batch_run_20261201/prompt_for.py <n> [<n> ...]
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
doc = open(os.path.join(HERE, "PROMPT.md"), encoding="utf-8").read()
template = doc.split("\n---\n")[1].strip()
full = re.search(r"Full text available: `(.+?)`", doc).group(1)
none = re.search(r"No full text: `(.+?)`", doc).group(1)
# Rows moved to the second driver (run_order_b.txt, 2026-12-01 "加快一点速度"): the first driver,
# already running, gets an empty prompt for them, so it skips them without a session.
moved = set(open(os.path.join(HERE, "run_order_b.txt")).read().strip().split(","))     if os.path.exists(os.path.join(HERE, "run_order_b.txt")) else set()
rows = {r["n"]: r for r in csv.DictReader(open(os.path.join(HERE, "queue.csv"), encoding="utf-8"))}
# A STOP file pauses the run: running drivers get empty prompts and start no new session.
if os.path.exists(os.path.join(HERE, "STOP")):
    sys.exit(0)
for n in sys.argv[1:]:
    if n in moved and not os.environ.get("DRIVER_B"):
        continue
    r = rows[n]
    gses = r["gse"].split(";")
    pid = r["paper_id"]
    print(f"### n={n} paper_id={pid} gse={r['gse']}")
    print(template.format(
        paper_files=full.format(paper_md=r["paper_md"].replace("/", "\\")) if r["paper_md"] else none,
        gse_list=gses[0] if len(gses) == 1 else ", ".join(gses[:-1]) + " and " + gses[-1],
        paper_ref=f"PMID {pid[4:]}" if pid.startswith("PMID") else "the paper",
        title=r["title"], paper_id=pid,
        data_note=f"{r['data_type']}, screen route {r['route']}"))
    print()
