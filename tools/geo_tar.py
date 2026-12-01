"""Merge a GEO ``_RAW.tar`` of per-sample count files into one counts matrix.

Kept free of statistics imports so native skill sessions (requirements-skill.txt) can use
it through ``tools.native.merge_raw_tar``; ``batch_tools`` uses it too.

Nothing is dropped, summed or zero-filled silently. ``merge_geo_tar`` returns a report next
to the merged path: skipped members (unsupported type or unparseable), duplicated feature IDs
and how they were kept, features missing from some members, whether the IDs are
transcript-level, and a refusal when members carry different feature sets (different assays).
"""
from __future__ import annotations

import os
import re
import tarfile

import pandas as pd

from tools.omics_semantics import choose_count_column, choose_star_strand, read_star_reads_per_gene

MEMBER_EXTENSIONS = (".txt", ".tsv", ".csv", ".tab",
                     ".txt.gz", ".tsv.gz", ".csv.gz", ".tab.gz",
                     # RSEM *.genes.results, Salmon quant(.genes).sf:
                     # choose_count_column picks expected_count / NumReads
                     ".results", ".results.gz", ".sf", ".sf.gz")
# Members sharing fewer feature IDs than this fraction of the union are not one assay
# (long + small RNA in one tar, GSE188236): merging them would zero-fill the gaps.
MIN_SHARED_FRACTION = 0.5
# A duplicated first column is re-keyed only on a unique column whose header names an ID.
_ID_HINTS = ("id", "transcript", "ensembl", "refseq", "accession", "tracking", "name", "feature", "probe")
# Ensembl transcript IDs (ENST, ENSMUST, ENSRNOT, ...) and RefSeq transcript accessions.
_TRANSCRIPT_ID = re.compile(r"^(ENS[A-Z]*T\d{6,}|[NX][MR]_\d+)")
DUP_SEP = "#"   # second and later copies of a duplicated ID are kept as ID#2, ID#3, ...


def _looks_numeric(value) -> bool:
    try:
        float(str(value))
        return True
    except ValueError:
        return False


def _tar_member_sample_name(name):
    """Sample id from a tar member name: the file name without its extensions."""
    base = os.path.basename(name)
    for suf in (".gz", ".txt", ".tsv", ".csv", ".tab"):
        if base.lower().endswith(suf):
            base = base[: -len(suf)]
    if base.endswith(".ReadsPerGene.out"):
        base = base[: -len(".ReadsPerGene.out")]
    return base


def _suffix_duplicates(index: pd.Index) -> pd.Index:
    """Keep every row of a duplicated ID: later copies become ID#2, ID#3, ... in file order."""
    ids = pd.Series(index.astype(str))
    n = ids.groupby(ids).cumcount() + 1
    return pd.Index([i if k == 1 else f"{i}{DUP_SEP}{k}" for i, k in zip(ids, n)], name=index.name)


def _keyed_series(df, id_col, value_col, member, dup_report):
    """``df[value_col]`` indexed by a unique feature ID.

    When ``id_col`` is duplicated (gene symbols, GSE283250), key on another unique ID-named
    column if the member has one (Transcript ID); otherwise keep every row with ``ID#n``
    suffixes. Either way the duplicate count goes into ``dup_report`` — never keep-first or sum."""
    ids = df[id_col].astype(str)
    n_dup = int(ids.duplicated().sum())
    if n_dup:
        alt = None
        for c in df.columns:
            if c in (id_col, value_col) or pd.api.types.is_numeric_dtype(df[c]):
                continue
            name = str(c).lower()
            if "locus" in name or not any(h in name for h in _ID_HINTS):
                continue
            if df[c].notna().all() and df[c].astype(str).is_unique:
                alt = c
                break
        if alt is not None:
            dup_report[member] = {"n_duplicated": n_dup, "column": str(id_col),
                                  "resolution": f"keyed_on:{alt}"}
            id_col = alt
        else:
            dup_report[member] = {"n_duplicated": n_dup, "column": str(id_col),
                                  "resolution": f"kept_with_suffix{DUP_SEP}n"}
    s = pd.Series(df[value_col].values, index=pd.Index(df[id_col].astype(str)))
    if n_dup and dup_report[member]["resolution"].startswith("kept"):
        s.index = _suffix_duplicates(s.index)
    s.name = _tar_member_sample_name(member)
    return s


def _feature_groups(series):
    """Members grouped by feature set (Jaccard >= MIN_SHARED_FRACTION with the group's first)."""
    groups = []
    for s in series:
        ids = set(s.index)
        for g in groups:
            if len(ids & g["ids"]) >= MIN_SHARED_FRACTION * len(ids | g["ids"]):
                g["members"].append(s.name)
                break
        else:
            groups.append({"ids": ids, "members": [s.name]})
    return [{"members": g["members"], "n_features": len(g["ids"])} for g in groups]


def _combine(series, report, kind):
    """Outer-join per-sample series after the overlap check; record any zero-filled gaps.

    Returns the merged frame, or None when the members are different assays (refused)."""
    union = set().union(*(set(s.index) for s in series))
    shared = set.intersection(*(set(s.index) for s in series))
    report["feature_overlap"] = {"n_union": len(union), "n_shared": len(shared),
                                 "shared_fraction": round(len(shared) / len(union), 4) if union else 0.0}
    if len(series) > 1 and len(shared) < MIN_SHARED_FRACTION * len(union):
        groups = _feature_groups(series)
        report["status"] = "refused_low_overlap"
        report["feature_groups"] = groups
        msg = (f"{kind} members share only {len(shared)}/{len(union)} feature IDs: they look like "
               f"different assays or annotations ({len(groups)} feature-set groups: "
               + "; ".join(f"{len(g['members'])} members x {g['n_features']} features" for g in groups)
               + "). Not merged; split them and merge each assay separately.")
        report["warnings"].append(msg)
        print(f"  REFUSED: {msg}")
        return None
    missing = {s.name: len(union) - len(set(s.index)) for s in series if len(s.index) < len(union)}
    merged = pd.concat(series, axis=1, join="outer")
    if missing:
        report["missing_features"] = missing
        report["n_zero_filled_cells"] = int(merged.isna().sum().sum())
        msg = (f"{len(missing)}/{len(series)} {kind} members lack some of the {len(union)} feature IDs; "
               f"{report['n_zero_filled_cells']} absent cells were filled with 0: "
               + ", ".join(f"{k} (-{v})" for k, v in list(missing.items())[:8])
               + (" ..." if len(missing) > 8 else ""))
        report["warnings"].append(msg)
        print(f"  WARNING: {msg}")
    return merged.fillna(0)


def _flag_feature_level(merged, report):
    ids = [str(i).split(DUP_SEP)[0] for i in merged.index]
    frac = sum(bool(_TRANSCRIPT_ID.match(i)) for i in ids) / len(ids) if ids else 0.0
    report["transcript_id_fraction"] = round(frac, 4)
    report["feature_level"] = "transcript" if frac >= 0.5 else "gene_or_unknown"
    if report["feature_level"] == "transcript":
        msg = (f"{frac:.0%} of feature IDs are transcript-level (ENS*T / RefSeq NM_/NR_/XM_/XR_); "
               "the matrix is NOT gene-level and no tx2gene summarisation was applied.")
        report["warnings"].append(msg)
        print(f"  WARNING: {msg}")


def merge_geo_tar(data_dir):
    """Extract a ``*_RAW.tar`` in ``data_dir`` and merge its per-sample count files.

    Returns ``(merged_csv_path_or_None, report)``. The matrix has feature IDs as index and
    sample file names as columns. Per-sample file convention: first column is the feature ID
    (or another unique ID-named column when the first is duplicated), with a uniquely
    identifiable count-like column. Works for plain `gene_id\\tcount` files, for featureCounts
    output (auto-skips `#`-prefixed metadata lines), and for STAR `ReadsPerGene.out.tab` (one
    strand column chosen from the totals of all samples). See the module docstring for what
    the report records; ``report["warnings"]`` lists everything a caller must look at."""
    report = {"status": None, "tar": None, "n_members": 0, "merged_members": [], "skipped": [],
              "duplicate_ids": {}, "warnings": []}
    tar_path = None
    for n in os.listdir(data_dir):
        if n.lower().endswith("_raw.tar") or n.lower().endswith(".tar"):
            tar_path = os.path.join(data_dir, n)
            break
    if tar_path is None:
        report["status"] = "no_tar"
        return None, report
    report["tar"] = os.path.basename(tar_path)

    acc = os.path.basename(data_dir.rstrip("/\\"))
    extract_dir = os.path.join(data_dir, "_unpacked")
    os.makedirs(extract_dir, exist_ok=True)

    skipped = report["skipped"]   # {member, reason} — a skipped SAMPLE file is a dropped sample
    try:
        with tarfile.open(tar_path) as t:
            files = [m for m in t.getmembers() if m.isfile()]
            members = [m for m in files if m.name.lower().endswith(MEMBER_EXTENSIONS)]
            skipped.extend({"member": m.name, "reason": "unsupported_member_type"}
                           for m in files if m not in members)
            report["n_members"] = len(files)
            if not members:
                report["status"] = "no_supported_members"
                if skipped:
                    print(f"  WARNING: no supported per-sample files in {report['tar']}; skipped "
                          + ", ".join(d["member"] for d in skipped[:8]) + (" ..." if len(skipped) > 8 else ""))
                return None, report
            try:   # members come from GEO uploads: refuse absolute paths and links
                t.extractall(extract_dir, members=members, filter="data")
            except TypeError:   # Python without extraction filters
                t.extractall(extract_dir, members=members)
    except Exception as e:
        print(f"  tar extract failed: {e}")
        report["status"] = f"extract_failed:{type(e).__name__}"
        return None, report

    print(f"  unpacked {len(members)} per-sample files from {os.path.basename(tar_path)}")
    series = []
    fpkm_series = []   # Cufflinks fpkm_tracking / StringTie gene_abundance: no count column, only FPKM
    fpkm_members = []
    dups = report["duplicate_ids"]

    # STAR ReadsPerGene.out.tab members: one strand column chosen for the whole set.
    star = {}
    for m in members:
        t = read_star_reads_per_gene(os.path.join(extract_dir, m.name))
        if t is not None:
            star[m.name] = t
    if star:
        strand = choose_star_strand(list(star.values()))
        print(f"  STAR ReadsPerGene tables: {len(star)}; column {strand.column or 'none'} ({strand.reason})")
        for name, t in star.items():
            if strand.column is None:
                skipped.append({"member": name, "reason": f"star_{strand.confidence}:{strand.reason}"})
                continue
            s = t[strand.column].copy()
            s.name = _tar_member_sample_name(name)
            n_dup = int(s.index.duplicated().sum())
            if n_dup:
                dups[name] = {"n_duplicated": n_dup, "column": "gene_id",
                              "resolution": f"kept_with_suffix{DUP_SEP}n"}
                s.index = _suffix_duplicates(s.index)
            series.append(s)
            report["merged_members"].append(name)

    for m in members:
        if m.name in star:
            continue
        p = os.path.join(extract_dir, m.name)
        try:
            df = pd.read_csv(p, sep=None, engine="python", comment="#")
        except Exception as e:
            skipped.append({"member": m.name, "reason": f"parse_error:{type(e).__name__}"})
            continue
        if df.shape[1] < 2:
            skipped.append({"member": m.name, "reason": f"too_few_cols({df.shape[1]})"})
            continue
        if _looks_numeric(df.columns[-1]):
            # Header-less HTSeq/featureCounts output: the first gene was read as the header.
            df = pd.read_csv(p, sep=None, engine="python", comment="#", header=None)
            df.columns = ["gene_id"] + [f"col{i}" for i in range(1, df.shape[1])]
        gene_col = df.columns[0]
        # HTSeq summary rows (__no_feature, __ambiguous, ...) are not genes.
        df = df[~df[gene_col].astype(str).str.startswith("__")]
        decision = choose_count_column(df)
        if not decision.column:
            fpkm_col = next((c for c in df.columns if str(c).strip().upper() == "FPKM"), None)
            if fpkm_col is not None:
                df = df.assign(__fpkm__=pd.to_numeric(df[fpkm_col], errors="coerce"))
                fpkm_series.append(_keyed_series(df, gene_col, "__fpkm__", m.name, dups))
                fpkm_members.append(m.name)
            skipped.append({"member": m.name, "reason": f"count_column_{decision.confidence}:{decision.reason}"})
            continue
        series.append(_keyed_series(df, gene_col, decision.column, m.name, dups))
        report["merged_members"].append(m.name)

    # Fail loud: an unparseable per-sample file is a DROPPED SAMPLE. GSE291636 silently lost
    # samples this way. Some tar members are legitimately non-sample (README/filelist), so we
    # REPORT rather than abort — a merged-sample-count mismatch is now visible, not silent.
    if skipped:
        shown = "; ".join(f"{d['member']} [{d['reason']}]" for d in skipped[:8])
        msg = (f"skipped {len(skipped)}/{report['n_members']} tar members (possible dropped samples): "
               f"{shown}" + (" ..." if len(skipped) > 8 else ""))
        report["warnings"].append(msg)
        print(f"  WARNING: {msg}")
    if dups:
        total = sum(d["n_duplicated"] for d in dups.values())
        resolutions = sorted({d["resolution"] for d in dups.values()})
        msg = (f"{len(dups)} members have duplicated feature IDs ({total} duplicate rows in all); "
               f"no row was dropped or summed ({', '.join(resolutions)})")
        report["warnings"].append(msg)
        print(f"  WARNING: {msg}")

    if not series and fpkm_series:
        # Every member is an FPKM table: merge FPKM into a separately named file so it can never
        # be mistaken for counts; the agent still decides the matrix type.
        merged = _combine(fpkm_series, report, "FPKM")
        if merged is None:
            return None, report
        merged.index.name = "gene_id"
        _flag_feature_level(merged, report)
        out_path = os.path.join(data_dir, f"{acc}_merged_from_tar_FPKM.csv")
        merged.to_csv(out_path)
        report.update(status="merged_fpkm", merged_members=fpkm_members)
        print(f"  merged FPKM matrix (no count column in any member): {merged.shape[0]} genes x "
              f"{merged.shape[1]} samples -> {out_path}")
        return out_path, report
    if not series:
        report["status"] = "no_count_members"
        return None, report

    merged = _combine(series, report, "count")
    if merged is None:
        return None, report
    merged.index.name = "gene_id"
    _flag_feature_level(merged, report)
    out_path = os.path.join(data_dir, f"{acc}_merged_from_tar.csv")
    merged.to_csv(out_path)
    report["status"] = "merged"
    print(f"  merged matrix: {merged.shape[0]} genes x {merged.shape[1]} samples "
          f"({len(series)}/{len(members)} members merged) -> {out_path}")
    return out_path, report


def unpack_and_merge_geo_tar(data_dir):
    """Merged CSV path from ``merge_geo_tar`` (warnings are printed), or None on failure or
    refusal. Use ``merge_geo_tar`` to get the report as data."""
    return merge_geo_tar(data_dir)[0]
