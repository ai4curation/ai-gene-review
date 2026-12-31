"""Scan PTHR24070 for C-terminal prenylation signals, by branch below the family root.

Ras-superfamily GTPases reach a membrane through a C-terminal lipid anchor: a CaaX box
that is farnesylated or geranylgeranylated, or a CC/CXC pair that is doubly
geranylgeranylated. The family review uses the prevalence of that signal to test whether
the root's `GO:0005886` plasma-membrane assertion has a structural basis across the whole
family, and in particular whether the two branches that carry no PAINT seed differ from
the three that do.

Everything is read from the local PANTHER 19.0 release database
(`uv run python -m ai_gene_review.etl.panther_release fetch`): the family's tree, its
node table and its member sequences. Nothing is fetched over the network and no result is
hardcoded -- the counts below are whatever the scan finds.

The motif test is deliberately coarse. It asks only whether a lipid anchor is plausible,
not which enzyme would attach it, because the CaaX X residue that distinguishes
farnesylation from geranylgeranylation is not what the review's argument turns on. Four
well-characterised members are printed first as a positive control: if the test cannot
find the anchors of HRAS, KRAS, NRAS and RHEB, its negatives mean nothing.

Usage:
    python prenylation_scan.py [--db PATH]
"""

from __future__ import annotations

import argparse
import collections
import re
import sqlite3
import sys
import zlib
from pathlib import Path

FAMILY = "PTHR24070"

# Residues accepted at the two aliphatic positions of a CaaX box. PANTHER's members
# include fragments and predictions, so this is kept permissive on purpose.
ALIPHATIC = set("AVLIMFCSTGPQ")

# (accession, name, the C-terminal tetrapeptide each is expected to end with).
# KRAS is listed with both isoform tails: 4A ends CIIM and 4B ends CVIM, and which one
# the release carries is not something to assume.
CONTROLS = [
    ("P01112", "HRAS", ("CVLS",)),
    ("P01116", "KRAS", ("CVIM", "CIIM")),
    ("P01111", "NRAS", ("CVVM",)),
    ("Q15382", "RHEB", ("CSVM",)),
]


def unpack(blob: bytes | str) -> str:
    """Release blobs are zlib-compressed; fall back to plain text."""
    if isinstance(blob, str):
        return blob
    try:
        return zlib.decompress(blob).decode()
    except zlib.error:
        return blob.decode()


def read_sequences(con: sqlite3.Connection) -> dict[str, str]:
    """accession -> sequence, from the family's FASTA blob."""
    row = con.execute("SELECT sequences FROM family WHERE family = ?", (FAMILY,)).fetchone()
    if row is None or row[0] is None:
        sys.exit(f"{FAMILY}: the release database holds no sequences for this family")
    seqs: dict[str, str] = {}
    acc: str | None = None
    buf: list[str] = []
    for line in unpack(row[0]).splitlines():
        if line.startswith(">"):
            if acc:
                seqs[acc] = "".join(buf)
            match = re.search(r"UniProtKB=([A-Z0-9]+)", line)
            acc = match.group(1) if match else None
            buf = []
        else:
            buf.append(line.strip())
    if acc:
        seqs[acc] = "".join(buf)
    return seqs


def motif(seq: str) -> str | None:
    """The C-terminal prenylation signal, or None.

    Returns the class and the residues it was read from, so every call can be checked
    against the sequence by eye in the raw output.
    """
    if len(seq) < 5:
        return None
    tail = seq[-4:]
    if tail[0] == "C" and tail[1] in ALIPHATIC and tail[2] in ALIPHATIC:
        return f"CaaX:{tail}"
    last5 = seq[-5:]
    if "CC" in last5[-3:]:
        return f"CC:{last5}"
    if last5[-3] == "C" and last5[-1] == "C":
        return f"CXC:{last5}"
    if "C" in last5:
        return f"C-near-terminus:{seq[-6:]}"
    return None


MOTIF_KINDS = ("CaaX", "CC", "CXC")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--db", type=Path, default=None,
        help="PANTHER release database; by default the one PantherRelease resolves.",
    )
    args = parser.parse_args()

    sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))
    from ai_gene_review.etl.panther_release import PantherRelease  # noqa: E402

    release = PantherRelease(args.db) if args.db else PantherRelease()
    tree = release.tree(FAMILY)
    if tree is None:
        sys.exit(f"{FAMILY}: the release database holds no tree for this family")
    con = sqlite3.connect(f"file:{release.db_path}?mode=ro", uri=True)
    seqs = read_sequences(con)

    print(f"PANTHER release database: {release.db_path}")
    print(f"{FAMILY}: {len(seqs)} sequences, tree root {tree.root}")
    print()

    print("Positive control -- the test must find these four anchors:")
    controls_ok = True
    for accession, name, expected in CONTROLS:
        seq = seqs.get(accession)
        if seq is None:
            print(f"  {name} ({accession}): ABSENT from the release sequences")
            controls_ok = False
            continue
        found = motif(seq)
        ok = bool(found and found.startswith("CaaX") and seq[-4:] in expected)
        controls_ok &= ok
        print(
            f"  {name} ({accession}): ends {seq[-8:]}  motif={found}  "
            f"expected one of {'/'.join(expected)}  {'OK' if ok else 'MISMATCH'}"
        )
    print()
    if not controls_ok:
        print("CONTROL FAILED -- the counts below are not trustworthy.")
        return 1
    print("Control passed.")
    print()

    def accession_of(leaf: str) -> str | None:
        long_id = tree.nodes[leaf].long_id or ""
        match = re.search(r"UniProtKB=([A-Z0-9]+)", long_id)
        return match.group(1) if match else None

    root_children = tree.nodes[tree.root].children
    print(f"Branches below the family root {tree.ptn_of.get(tree.root)}:")
    print()
    overall = collections.Counter()
    for child in root_children:
        ptn = tree.ptn_of.get(child)
        leaves = tree.leaves_below(child)
        kinds = collections.Counter()
        missing = 0
        for leaf in leaves:
            accession = accession_of(leaf)
            seq = seqs.get(accession) if accession else None
            if seq is None:
                missing += 1
                continue
            found = motif(seq)
            kinds[found.split(":")[0] if found else "none"] += 1
            overall[found.split(":")[0] if found else "none"] += 1
        scored = sum(kinds.values())
        anchored = scored - kinds["none"]
        pct = f"{100 * anchored / scored:.0f}%" if scored else "n/a"
        motifs = sum(v for k, v in kinds.items() if k in MOTIF_KINDS)
        mpct = f"{100 * motifs / scored:.0f}%" if scored else "n/a"
        print(f"  {ptn}: {len(leaves)} leaves, {anchored}/{scored} with a signal ({pct}), "
              f"of which {motifs}/{scored} a motif ({mpct})")
        print(f"      {dict(sorted(kinds.items()))}" + (f"  [no sequence: {missing}]" if missing else ""))
    print()
    total = sum(overall.values())
    anchored = total - overall["none"]
    motifs = sum(v for k, v in overall.items() if k in MOTIF_KINDS)
    print(f"Family-wide: {anchored}/{total} leaves carry a C-terminal signal "
          f"({100 * anchored / total:.0f}%), of which {motifs}/{total} a motif "
          f"({100 * motifs / total:.0f}%)")
    print(f"  {dict(sorted(overall.items()))}")
    print()
    print("A signal is any cysteine in the last five residues; a motif is one that fits")
    print("CaaX, CC or CXC. The difference is the C-near-terminus count, which is")
    print("suggestive and not a prenylation motif, so the two figures are reported apart.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
