"""Extract the rDNA contig (U13369.1) CpG methylation % per sample from the Bismark .cov.gz files in GSE162392_RAW.tar.
Evidence matrix only (rows=CpG position, cols=GSM, value=methylation %, blank if not covered)."""
import tarfile, gzip, io, sys, csv
tar_path, out_csv = sys.argv[1], sys.argv[2]
CONTIG = "U13369.1"
cols = {}
t = tarfile.open(tar_path)
for m in t:
    if not m.name.endswith(".cov.gz"):
        continue
    gsm = m.name.split("_")[0]
    d = {}
    for line in io.TextIOWrapper(gzip.GzipFile(fileobj=t.extractfile(m)), encoding="ascii"):
        if line.startswith(CONTIG):
            p = line.rstrip("\n").split("\t")
            d[int(p[1])] = p[3]
    cols[gsm] = d
    print(gsm, len(d), flush=True)
pos = sorted({p for d in cols.values() for p in d})
with open(out_csv, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["cpg_pos"] + list(cols))
    for p in pos:
        w.writerow([f"{CONTIG}:{p}"] + [cols[g].get(p, "") for g in cols])
