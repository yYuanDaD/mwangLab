"""Group-label review of new_batch_multi.csv (read by hand, 2026-12-01): keep / doubtful / drop
per GSE, so re-running make_list_multi.py after more shards finish keeps these decisions.
Writes new_batch_multi_reviewed.csv; rows not yet reviewed get decision "unreviewed".
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = """GSE334708 GSE315652 GSE243228 GSE199465 GSE175410 GSE162392 GSE24215 GSE74469 GSE68161 GSE34788
GSE32391 GSE28498 GSE13623 GSE18801 GSE10533 GSE739 GSE335793 GSE168711;GSE168712 GSE175390 GSE57999
GSE21496;GSE21497 GSE17620 GSE12155 GSE10527 GSE8668 GSE5297 GSE175622 GSE179199;GSE179201 GSE68585
GSE220928;GSE220899 GSE110298 GSE234278 GSE74194 GSE161750;GSE244359 GSE109657 GSE193730 GSE20319;GSE20536
GSE267903 GSE45426 GSE43471 GSE19420 GSE43219;GSE66334 GSE289853 GSE208205 GSE212740 GSE214544 GSE89885
GSE268211 GSE121972 GSE148152 GSE117070 GSE19062 GSE47881 GSE171140 GSE232700 GSE28422 GSE209885
GSE109474;GSE109475 GSE184226 GSE201202 GSE199700 GSE144627 GSE58248;GSE58249 GSE125830 GSE117654
GSE126296 GSE250122
GSE155271 GSE51216 GSE65978 GSE56348 GSE75629 GSE48405 GSE147494 GSE162288 GSE24235 GSE156249 GSE117525
GSE295877 GSE208032 GSE41769 GSE226973 GSE18608 GSE261688 GSE226072 GSE62628 GSE64607 GSE74898 GSE68072 GSE29075
GSE54276 GSE244547 GSE250067 GSE289211 GSE167046 GSE59088 GSE45462 GSE75781 GSE267959 GSE51380 GSE279803 GSE36330
GSE79907 GSE45041 GSE129376 GSE46075 GSE40578 GSE82323""".split()
DOUBT = {"GSE288760": "group labels are subject IDs; exercise-test design to confirm",
         "GSE153681": "simulated microgravity serum (unloading-like)",
         "GSE63423": "electrically induced muscle activity in paralysed muscle (exercise mimetic)",
         "GSE12385": "exercise time course, group labels numeric",
         "GSE328395": "intrinsic aerobic capacity lines, no intervention",
         "GSE333506": "altitude exposure, exercise role unclear",
         "GSE290283": "satellite-cell depletion; exercise arm not in labels",
         "GSE203157": "chronic low-frequency stimulation (exercise mimetic, maybe cultured)",
         "GSE80223": "spaceflight (unloading)",
         "GSE74782": "responders vs non-responders, all trained",
         "GSE43437": "goserelin vs placebo, both strength-trained",
         "GSE50800": "groups picked on sex; exercise design to confirm",
         "GSE73539": "genetically selected running line, no intervention",
         "GSE70362": "group labels are donors",
         "GSE115645": "active breaks vs sitting, group labels numeric",
         "GSE111552": "group labels numeric",
         "GSE114763": "group labels are body weights; resistance-exercise methylome",
         "GSE133910": "E/A groups, exercise role to confirm",
         "GSE83578": "time points 0-3, exercise role to confirm",
         "GSE62980": "TFEB overexpression; exercise arm not in labels",
         "GSE56374": "inherently high/low-active lines, no intervention",
         "GSE139258": "short-term aerobic training, group labels LOS/LA/OBS unclear",
         "GSE40469": "exercise ancestry (F0-F2), no direct intervention",
         "GSE142426": "electrically induced muscle exercise (exercise mimetic)",
         "GSE45006": "treadmill training after SCI; groups picked on time",
         "GSE15679": "time-restricted feeding + resistance exercise; groups picked on diet",
         "GSE95735": "myositis endurance RCT; labels disease duration",
         "GSE28745": "before/after unclear, exercise role to confirm"}
here = list(csv.DictReader(open(os.path.join(HERE, "new_batch_multi.csv"), encoding="utf-8-sig")))
keep = set(KEEP)
seen = set(open(os.path.join(HERE, "review_multi_seen.txt")).read().split())
for r in here:
    g = r["gse"]
    first = g.split(";")[0]
    if g in keep or any(k.split(";")[0] == first for k in keep):
        r["decision"], r["why"] = "keep", "exercise, training or disuse arm in the deposited design"
    elif first in DOUBT and DOUBT[first]:
        r["decision"], r["why"] = "doubtful", DOUBT[first]
    elif g not in seen:
        r["decision"], r["why"] = "unreviewed", ""
    else:
        r["decision"], r["why"] = "drop", "no exercise arm in the deposited series (screen false positive)"
fields = ["decision", "why"] + [k for k in here[0] if k not in ("decision", "why")]
with open(os.path.join(HERE, "new_batch_multi_reviewed.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(here)
from collections import Counter
print(Counter(r["decision"] for r in here))
print(Counter(r["data_type"].split(";")[0] for r in here if r["decision"] == "keep"))
