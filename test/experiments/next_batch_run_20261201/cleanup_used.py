"""Free disk by deleting inputs and intermediates of papers that are finished (owner 2026-12-01:
"你去把一些用好的数据和论文都删掉"). Everything deleted can be downloaded or recomputed again.

Deleted:
  - GEO downloads data/<GSE>/ of series whose papers are recorded as done (211 run, the earlier
    pilot, this run), unless the series is still queued here or its paper is in flight;
  - in finished run folders: _previous/ (older attempts), aligned/, transformed/, input/, prep/
    (input matrices and intermediates); results/, decisions, HANDBACK.md and reviews stay;
  - the HTTP caches and full-text folders of the finished screens (2026-10-17 .. 2026-10-28) and
    the full texts of this screen's papers that are done here.

    python test/experiments/next_batch_run_20261201/cleanup_used.py           # dry run: sizes only
    python test/experiments/next_batch_run_20261201/cleanup_used.py --delete  # delete, log to cleanup_log.csv
"""
import csv
import glob
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
EXP = os.path.join(REPO, "test", "experiments")
SCREEN_NEW = r"E:\agent\mwangLab\test\experiments\paper_screen_20261124"
DELETE = "--delete" in sys.argv
INTERMEDIATE = {"_previous", "aligned", "transformed", "input", "prep"}
GSE = re.compile(r"GSE\d+")


def size(p):
    if os.path.isfile(p):
        return os.path.getsize(p)
    return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(p) for f in fs
               if os.path.exists(os.path.join(r, f)))


def rows(path):
    return list(csv.DictReader(open(path, encoding="utf-8", errors="replace"))) if os.path.exists(path) else []


runs = {"211": os.path.join(EXP, "large_run_pilot_20261019", "runs_claude"),
        "next": os.path.join(HERE, "runs_claude")}
done = {k: {r["paper_id"]: r for r in rows(os.path.join(v, "progress.csv"))} for k, v in runs.items()}
queue = rows(os.path.join(HERE, "queue.csv"))
keep_gse = set()
for q in queue:  # still queued or in flight here
    if q["paper_id"] not in done["next"]:
        keep_gse |= set(GSE.findall(q["gse"]))
done_gse = set()
for k in done:
    for r in done[k].values():
        done_gse |= set(GSE.findall(r.get("gse", "")))

targets = []
for g in sorted(done_gse - keep_gse):
    p = os.path.join(REPO, "data", g)
    if os.path.isdir(p):
        targets.append(("geo_data", p))
for k, base in runs.items():
    for pid in done[k]:
        run = os.path.join(base, pid)
        for root, dirs, _ in os.walk(run):
            for d in list(dirs):
                if d in INTERMEDIATE:
                    targets.append((f"run_{k}_{d}", os.path.join(root, d)))
                    dirs.remove(d)
for batch in ("paper_screen_20261017", "paper_screen_20261018", "paper_screen_20261019",
              "paper_screen_20261027", "paper_screen_20261028"):
    for sub in ("_http_cache", "papers"):
        p = os.path.join(EXP, batch, sub)
        if os.path.isdir(p):
            targets.append((f"screen_{sub}", p))
pending_md = {os.path.normcase(q["paper_md"]) for q in queue if q["paper_id"] not in done["next"] and q["paper_md"]}
for q in queue:
    if q["paper_id"] in done["next"] and q["paper_md"] and os.path.normcase(q["paper_md"]) not in pending_md:
        stem = q["paper_md"][:-len(".paper.md")]
        for ext in (".paper.md", ".paper.json", ".jats.xml"):
            if os.path.exists(stem + ext):
                targets.append(("fulltext_done", stem + ext))

total, by = 0, {}
log = []
for kind, p in targets:
    s = size(p)
    total += s
    by[kind] = by.get(kind, 0) + s
    log.append({"kind": kind, "path": p, "bytes": s})
    if DELETE:
        if os.path.isdir(p):
            shutil.rmtree(p, ignore_errors=True)
        else:
            os.remove(p)
for k, v in sorted(by.items(), key=lambda x: -x[1]):
    print(f"{v / 1e9:7.2f} GB  {k}")
print(f"{total / 1e9:7.2f} GB  total in {len(targets)} paths ({'deleted' if DELETE else 'dry run'})")
print("kept GEO series still queued/in flight:", len(keep_gse))
if DELETE:
    path = os.path.join(HERE, "cleanup_log.csv")
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kind", "path", "bytes"])
        if new:
            w.writeheader()
        w.writerows(log)
