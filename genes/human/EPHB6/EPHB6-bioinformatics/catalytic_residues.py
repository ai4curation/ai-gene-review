"""Map Eph-receptor catalytic residues onto EPHB6 and EPHA10.

Anchors are kinase-active paralogs whose catalytic residues UniProt annotates:
EPHB2 (P29323) and EPHA3 (P29320): the beta3 ATP-binding Lys (K653), the HRD
catalytic-loop Asp / proton acceptor (D746) and the DFG Asp (D764, motif context
only). Anchor records are downloaded from the UniProt REST API; target records
are the committed GENE-uniprot.txt files. Each anchor/target pair is aligned
globally (Biopython PairwiseAligner, BLOSUM62, gap open -10, extend -0.5) and
the aligned target residue is printed with +/-3 residues of context.

Usage (from the repository root):
    python genes/human/EPHB6/EPHB6-bioinformatics/catalytic_residues.py
"""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

PAIRS = [
    ("P29323", "EPHB2", Path("genes/human/EPHB6/EPHB6-uniprot.txt"), "EPHB6"),
    ("P29320", "EPHA3", Path("genes/human/EPHA10/EPHA10-uniprot.txt"), "EPHA10"),
]
ANCHOR_SITES = {653: "beta3 Lys (ATP)", 746: "HRD Asp (proton acceptor)", 764: "DFG Asp (Mg2+)"}


def parse(text: str) -> tuple[str, str]:
    """Return (sequence, sequence_version) from a UniProt flat file."""
    version = re.search(r"^DT   .*sequence version (\d+)", text, re.M).group(1)
    body = text.split("\nSQ ")[1].split("\n", 1)[1].split("//")[0]
    return re.sub(r"[^A-Z]", "", body), version


def position_map(anchor: str, target: str) -> dict[int, int]:
    """1-based anchor position -> aligned 1-based target position."""
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    aligner.mode = "global"
    aln = aligner.align(anchor, target)[0]
    mapping: dict[int, int] = {}
    for (s1, e1), (s2, _e2) in zip(*aln.aligned):
        for i in range(e1 - s1):
            mapping[s1 + i + 1] = s2 + i + 1
    return mapping


def main() -> int:
    """Print the anchor-to-target residue table."""
    for acc, aname, tpath, tname in PAIRS:
        url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
        anchor, asv = parse(urllib.request.urlopen(url).read().decode())
        target, tsv = parse(tpath.read_text())
        mapping = position_map(anchor, target)
        print(f"## {aname} ({acc}.{asv}) -> {tname} ({tpath.name}, SV {tsv})")
        for pos, role in ANCHOR_SITES.items():
            tpos = mapping.get(pos)
            tres = target[tpos - 1] if tpos else "-"
            actx = anchor[pos - 4 : pos + 3]
            tctx = target[tpos - 4 : tpos + 3] if tpos else "unaligned"
            print(f"{aname} {anchor[pos-1]}{pos} [{role}] context {actx} -> {tname} {tres}{tpos} context {tctx}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
