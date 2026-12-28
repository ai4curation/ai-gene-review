#!/usr/bin/env python3
"""Pairwise conservation of annotated positions between a reference protein and orthologs.

The reference sequence and the positions of interest are read from the feature-map YAML
(and, optionally, the interfaces YAML). Ortholog sequences are fetched from UniProt REST by
accession. Each ortholog is aligned to the reference with a global pairwise alignment
(Biopython PairwiseAligner, BLOSUM62, gap open -10, gap extend -0.5).

Outputs
  ortholog_conservation.tsv  one row per reference position of interest
  ortholog_identity.tsv      one row per ortholog (identity, lengths, FASTA header)

The script reports data only; interpretation belongs in RESULTS.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

import Bio
import requests
import yaml
from Bio.Align import PairwiseAligner, substitution_matrices

from feature_map import parse_flatfile


def fetch_fasta(acc: str):
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    try:
        r = requests.get(url, timeout=60)
    except requests.RequestException as exc:
        return url, f"request failed: {type(exc).__name__}", None, None
    if r.status_code != 200 or not r.text.startswith(">"):
        return url, r.status_code, None, None
    lines = r.text.strip().splitlines()
    return url, 200, lines[0][1:], "".join(lines[1:])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("flatfile")
    ap.add_argument("feature_map_yaml")
    ap.add_argument("outdir")
    ap.add_argument("--ortholog", action="append", required=True, metavar="ACCESSION")
    ap.add_argument("--interfaces", help="YAML from interfaces.py")
    ap.add_argument("--position", action="append", type=int, default=[], help="extra reference position")
    args = ap.parse_args()

    entry = parse_flatfile(Path(args.flatfile))
    seq = entry["sequence"]
    fm = yaml.safe_load(Path(args.feature_map_yaml).read_text())
    cats = defaultdict(list)
    for f in fm["uniprot_features"]:
        if f["type"] in ("MOTIF", "ACT_SITE", "BINDING", "SITE", "MOD_RES", "CARBOHYD", "VARIANT", "MUTAGEN") \
                and f.get("start") and f.get("end") and "location_raw" not in f:
            for i in range(f["start"], f["end"] + 1):
                cats[i].append(f["type"])
    for c in fm["computed_motifs"]:
        for i in range(c["start"], c["end"] + 1):
            cats[i].append(f"computed:{c['name']}")
    if args.interfaces and Path(args.interfaces).exists():
        iface = yaml.safe_load(Path(args.interfaces).read_text())
        for key, d in iface["per_residue_summary"].items():
            if key.startswith(("homo_interface", "hetero_interface")):
                for i in d:
                    cats[int(i)].append(key.split("_n_entries")[0] + key.split("_n_entries")[1])
    for i in args.position:
        cats[i].append("requested")

    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score, aligner.extend_gap_score = -10, -0.5

    orths, ident_rows = [], []
    for acc in args.ortholog:
        url, status, header, oseq = fetch_fasta(acc)
        if oseq is None:
            ident_rows.append([acc, "", "", "", "", "", "", f"not fetched: {status}", url])
            print(f"{acc}: not fetched ({status})", file=sys.stderr)
            continue
        aln = aligner.align(seq, oseq)[0]
        mapping = {}
        for (a0, a1), (b0, b1) in zip(*aln.aligned):
            for k in range(a1 - a0):
                mapping[a0 + k + 1] = b0 + k + 1
        ident = sum(1 for i, j in mapping.items() if seq[i - 1] == oseq[j - 1])
        orths.append((acc, oseq, mapping))
        ident_rows.append([acc, header, str(len(oseq)), str(len(mapping)), str(ident),
                           f"{100 * ident / len(mapping):.1f}", f"{100 * ident / len(seq):.1f}", "200", url])

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    head = ["accession", "fasta_header", "length", "aligned_columns", "identical",
            "pct_identity_aligned_columns", "pct_identity_of_reference_length", "http_status", "url"]
    meta = (f"# reference {entry['accessions'][0]} ({len(seq)} aa); Biopython {Bio.__version__} PairwiseAligner global, "
            f"BLOSUM62, open -10, extend -0.5; generated {dt.datetime.now(dt.timezone.utc):%Y-%m-%d} UTC\n")
    (outdir / "ortholog_identity.tsv").write_text(
        meta + "\t".join(head) + "\n" + "".join("\t".join(r) + "\n" for r in ident_rows))

    cols = ["position", "reference_aa", "categories"] + [f"{a}" for a, _, _ in orths] + \
           ["n_orthologs_identical", "identical_in_all"]
    lines = [meta.rstrip("\n"), "# ortholog cells: residue+ortholog position; '-' = reference position aligned to a gap",
             "\t".join(cols)]
    for i in sorted(cats):
        if not 1 <= i <= len(seq):
            continue
        cells, n = [], 0
        for acc, oseq, mapping in orths:
            j = mapping.get(i)
            if j is None:
                cells.append("-")
            else:
                cells.append(f"{oseq[j - 1]}{j}")
                n += oseq[j - 1] == seq[i - 1]
        lines.append("\t".join([str(i), seq[i - 1], ";".join(sorted(set(cats[i])))] + cells +
                               [str(n), "yes" if orths and n == len(orths) else "no"]))
    (outdir / "ortholog_conservation.tsv").write_text("\n".join(lines) + "\n")
    print(f"wrote {len(lines) - 3} positions x {len(orths)} orthologs", file=sys.stderr)


if __name__ == "__main__":
    main()
