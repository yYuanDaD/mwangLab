"""Build GSE12155 probe x sample matrix from the GEO family SOFT sample tables (VALUE = S10 VST-transformed MAS5 signal).
GEO provides no series matrix and the _RAW.tar holds CEL files only."""
import gzip, sys
import pandas as pd

soft, out = sys.argv[1], sys.argv[2]
cols, cur, rows, inside = {}, None, [], False
with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        if line.startswith("^SAMPLE"):
            cur = line.split("=", 1)[1].strip()
        elif line.startswith("!sample_table_begin"):
            inside, rows = True, []
            next(f)  # header ID_REF VALUE
        elif line.startswith("!sample_table_end"):
            inside = False
            s = pd.Series({r[0]: float(r[1]) if r[1] not in ("", "null") else float("nan") for r in rows})
            cols[cur] = s
        elif inside:
            rows.append(line.rstrip("\n").split("\t"))
m = pd.DataFrame(cols)
m.index.name = "ID_REF"
m.to_csv(out)
print(m.shape, float(m.min().min()), float(m.max().max()), int(m.isna().sum().sum()))
