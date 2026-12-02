"""Build the GSE175390 expression matrix from the GEO SOFT sample tables.

The series has no supplementary matrix; each GSM table holds the
submitter's TAC 4.0 "rma-dabg chp Signal" (log2 RMA) for 1250 probe sets
(rat miRNA probe sets of GPL21572, miRNA 4.0). Probe set IDs are mapped
to the platform's Transcript ID (miRNA name, e.g. rno-miR-1-3p).

Usage: python -I prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd


def main(soft_path, out_path):
    samples, platform = {}, {}
    cur, in_tab, header, rows, mode = None, False, None, [], None
    with gzip.open(soft_path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                cur, mode = line.split("=", 1)[1].strip(), "sample"
            elif line.startswith("^PLATFORM"):
                mode = "platform"
            elif line.startswith("!sample_table_begin") or line.startswith("!platform_table_begin"):
                in_tab, header, rows = True, None, []
            elif line.startswith("!sample_table_end"):
                in_tab = False
                samples[cur] = dict((r[0], float(r[1])) for r in rows)
            elif line.startswith("!platform_table_end"):
                in_tab = False
                hi = header.index("Transcript ID(Array Design)")
                hn = header.index("Accession_ID")
                ht = header.index("Sequence Type")
                platform = {r[0]: (r[hi], r[hn], r[ht]) for r in rows}
            elif in_tab:
                parts = line.split("\t")
                if header is None:
                    header = parts
                else:
                    rows.append(parts)
    mat = pd.DataFrame(samples)
    if mat.isna().any().any():
        raise SystemExit("probe sets differ between samples")
    # Drop technical controls (spike-ins, 5.8S rRNA copies); keep rat
    # mature miRNAs and stem-loop (pre-miRNA) probe sets.
    keep = [p for p in mat.index if platform[p][2] in ("miRNA", "stem-loop")]
    mat = mat.loc[keep]
    tx = pd.Series({p: platform[p][0] for p in mat.index})
    dup = tx.duplicated(keep=False)
    # A few stem-loops have two probe sets (MIxxx_st and MIxxx_x_st);
    # name those by transcript + probe-set name so every row stays unique.
    names = [f"{tx[p]}|{platform[p][1]}" if dup[p] else tx[p] for p in mat.index]
    if pd.Index(names).duplicated().any():
        raise SystemExit("duplicated feature names")
    mat.index = names
    mat.index.name = "miRNA"
    mat = mat.sort_index()
    mat.to_csv(out_path)
    print(mat.shape, mat.min().min(), mat.max().max())
    print(pd.Series([n.split("-")[0] for n in mat.index]).value_counts().to_dict())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
