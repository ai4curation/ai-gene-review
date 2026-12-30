#!/usr/bin/env python3
"""Read the selectivity-filter position of cnidarian PTHR18966 members.

Question
--------
Ionotropic glutamate receptors (iGluRs) and potassium channels share a pore-loop
fold. In K+ channels the loop carries the T-x-G-Y-G signature that excludes Na+;
in eukaryotic iGluRs the structurally equivalent position is the Q/R/N site, which
sits in a non-selective cation pore. The claim under test is that most cnidarian
iGluR-like genes carry a complete K+-channel selectivity filter at that position.

Method
------
Rather than counting residues along a sequence or an alignment row, every sequence
is aligned to the Pfam Lig_chan HMM (PF00060), which spans the iGluR M1-M2-M3 pore
region and also matches the prokaryotic glutamate-gated K+ channel GluR0 and the
K+ channel KcsA. The four reference anchors -- the GluA2 Q/R site, the GluN1 N
site, and the first threonine of TVGYG in GluR0 and KcsA -- all land on the same
HMM match state, so the filter position is read from HMM coordinates and not from
any per-sequence offset. Insert states between the flanking match states are kept,
because the K+ filter is one residue longer there than the iGluR consensus.

Nothing is hardcoded: the anchor column is discovered from the reference sequences
at run time and the script fails if the four anchors disagree.

Usage
-----
    ./fetch_inputs.sh work
    hmmalign --trim --amino -o work/all.sto work/PF00060.hmm work/all.fasta
    python3 filter_scan.py work        # does the concatenation and hmmalign itself
"""

from __future__ import annotations

import argparse
import collections
import pathlib
import re
import subprocess
import sys

import yaml

# Motif each reference carries at the filter position, used only to locate the
# anchor column. The residue immediately at the anchor is the first character.
ANCHORS = {
    "P19491": ("GluA2 Q/R site", "QQGCDISPRS"),
    "P35439": ("GluN1 N site", "NSGIGEGAPRS"),
    "P73797": ("GluR0 TVGYG", "TVGYGDRSPRT"),
    "P0A334": ("KcsA TVGYG", "TVGYGDLYP"),
}
# A complete K+ channel selectivity filter: T/S, any residue, G, an aromatic, G.
K_FILTER = re.compile(r"^[ST].G[YF]G$")
GYG = re.compile(r"G[YF]G")


def read_fasta(path: pathlib.Path) -> dict[str, str]:
    seqs: dict[str, str] = {}
    name = None
    for line in path.read_text().splitlines():
        if line.startswith(">"):
            name = line[1:].split()[0]
            seqs[name] = ""
        elif name is not None:
            seqs[name] += line.strip()
    return seqs


def read_stockholm(path: pathlib.Path) -> tuple[dict[str, str], str]:
    """Return (aligned sequences, the #=GC RF reference-annotation line)."""
    aln: dict[str, str] = collections.OrderedDict()
    rf = ""
    for line in path.read_text().splitlines():
        if line.startswith("#=GC RF"):
            rf += line.split()[-1]
            continue
        if line.startswith("#") or line.startswith("//") or not line.strip():
            continue
        parts = line.split()
        if len(parts) == 2:
            aln[parts[0]] = aln.get(parts[0], "") + parts[1]
    return aln, rf


def accession(name: str) -> str:
    return name.split("|")[1] if "|" in name else name


def column_of(aligned: str, motif: str) -> int | None:
    """Alignment column holding the first residue of `motif` in `aligned`."""
    ungapped = "".join(c for c in aligned if c not in "-.").upper()
    idx = ungapped.find(motif.upper())
    if idx < 0:
        return None
    seen = -1
    for col, ch in enumerate(aligned):
        if ch not in "-.":
            seen += 1
            if seen == idx:
                return col
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("work", nargs="?", default="work", help="work directory from fetch_inputs.sh")
    ap.add_argument("--out", default="selectivity_filter_scan.yaml")
    args = ap.parse_args()
    work = pathlib.Path(args.work)

    combined = work / "all.fasta"
    combined.write_bytes(
        (work / "references.fasta").read_bytes() + (work / "cnidarian.fasta").read_bytes()
    )
    sto = work / "all.sto"
    subprocess.run(
        ["hmmalign", "--trim", "--amino", "-o", str(sto), str(work / "PF00060.hmm"), str(combined)],
        check=True,
    )

    aln, rf = read_stockholm(sto)
    by_acc = {accession(n): n for n in aln}

    # Discover the filter anchor column from the references; they must agree.
    found: dict[str, int] = {}
    for acc, (label, motif) in ANCHORS.items():
        name = by_acc.get(acc)
        if name is None:
            print(f"ERROR: reference {acc} ({label}) missing from the alignment", file=sys.stderr)
            return 1
        col = column_of(aln[name], motif)
        if col is None:
            print(f"ERROR: motif {motif} not found in {acc} ({label})", file=sys.stderr)
            return 1
        found[f"{acc} {label}"] = col
    if len(set(found.values())) != 1:
        print(f"ERROR: reference anchors disagree: {found}", file=sys.stderr)
        return 1
    anchor = next(iter(found.values()))

    # The filter spans the anchor match state through the third match state after
    # it (GluA2 Q-Q-G-C / KcsA T-V-G-y-G), inserts included.
    match_cols = [i for i, c in enumerate(rf) if c != "."]
    a_idx = match_cols.index(anchor)
    last = match_cols[a_idx + 3]
    hmm_positions = [a_idx + 1, a_idx + 2, a_idx + 3, a_idx + 4]

    cnidarian_accs = {
        line.split("\t")[0]
        for line in (work / "cnidarian.tsv").read_text().splitlines()[1:]
        if line.strip()
    }
    meta = {}
    for line in (work / "cnidarian.tsv").read_text().splitlines()[1:]:
        if not line.strip():
            continue
        f = line.split("\t")
        meta[f[0]] = {"organism": f[3], "length": int(f[5])}

    # The FASTA and the TSV are separate downloads; if one were truncated the
    # scan would either crash on a missing key or, worse, silently report a
    # short set as the whole family.
    fasta_accs = {accession(n) for n in read_fasta(work / "cnidarian.fasta")}
    if fasta_accs != cnidarian_accs or fasta_accs != set(meta):
        print(
            f"ERROR: input sets disagree -- {len(fasta_accs)} in the FASTA, "
            f"{len(cnidarian_accs)} in the TSV; re-run ./fetch_inputs.sh",
            file=sys.stderr,
        )
        return 1

    records, counts = [], collections.Counter()
    for name, aligned in aln.items():
        acc = accession(name)
        if acc not in cnidarian_accs:
            continue
        segment = aligned[anchor : last + 1]
        motif = segment.replace("-", "").replace(".", "")
        records.append(
            {
                "accession": acc,
                "organism": meta[acc]["organism"],
                "length": meta[acc]["length"],
                "filter_motif": motif.upper(),
                "aligned_segment": segment,
            }
        )
        counts[motif.upper()] += 1

    ref_motifs = {}
    for acc in ("P19491", "P42262", "P23818", "P35439", "Q05586", "P73797", "P0A334"):
        seg = aln[by_acc[acc]][anchor : last + 1]
        ref_motifs[acc] = {
            "aligned_segment": seg,
            "filter_motif": seg.replace("-", "").replace(".", "").upper(),
        }

    covered = [r for r in records if r["filter_motif"]]
    k_filter = [r for r in covered if K_FILTER.match(r["filter_motif"])]
    gyg_any = [r for r in covered if GYG.search(r["filter_motif"])]

    # Control for the naive approach: scanning a whole protein for a K+-filter-like
    # motif, instead of the aligned pore position, is unreliable. Report how many
    # cnidarian entries such a scan would call positive, and show on the references
    # that it miscalls proteins whose pore is known not to be a K+ filter.
    patterns = {
        "GYG": re.compile(r"GYG"),
        "G[YF]G": GYG,
        "T.G[YF]G": re.compile(r"T.G[YF]G"),
        "[ST].G[YF]G": re.compile(r"[ST].G[YF]G"),
        "TVGYG": re.compile(r"TVGYG"),
    }
    cn_seqs = read_fasta(work / "cnidarian.fasta")
    whole_protein = {
        label: sum(1 for s in cn_seqs.values() if pat.search(s))
        for label, pat in patterns.items()
    }
    ref_seqs = read_fasta(work / "references.fasta")
    whole_protein_controls = {}
    for name, seq in ref_seqs.items():
        acc = accession(name)
        hits = [
            {"motif": m.group(), "position": m.start() + 1}
            for m in patterns["[ST].G[YF]G"].finditer(seq)
        ]
        pore = ref_motifs[acc]["filter_motif"] if acc in ref_motifs else None
        whole_protein_controls[acc] = {
            "pore_position_motif": pore,
            "whole_protein_ST_x_G_YF_G_hits": hits,
        }

    out = {
        "pfam_model": "PF00060 (Lig_chan)",
        "anchor": {
            "alignment_column": anchor,
            "hmm_match_positions": hmm_positions,
            "references_agreeing": found,
        },
        "reference_filter_motifs": ref_motifs,
        "counts": {
            "cnidarian_entries": len(records),
            "pore_region_covered": len(covered),
            "no_pore_coverage": len(records) - len(covered),
            "complete_k_filter_ST_x_G_YF_G": len(k_filter),
            "contains_GYG_or_GFG": len(gyg_any),
        },
        "whole_protein_motif_scan": whole_protein,
        "whole_protein_scan_controls": whole_protein_controls,
        "motif_frequency": dict(counts.most_common()),
        "k_filter_members": k_filter,
        "records": sorted(records, key=lambda r: (r["organism"], r["accession"])),
    }
    pathlib.Path(args.out).write_text(
        yaml.safe_dump(out, sort_keys=False, default_flow_style=False, width=100)
    )
    print(yaml.safe_dump(out["counts"], sort_keys=False))
    print("k_filter members:", [r["accession"] for r in k_filter])
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
