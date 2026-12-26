#!/usr/bin/env python3
"""Does C. elegans HMGR-1 have the N-terminal membrane anchor of a class I HMG-CoA reductase?

Canonical eukaryotic HMG-CoA reductases are polytopic ER membrane proteins: an
N-terminal membrane region carrying a sterol-sensing domain, a linker, and a
C-terminal cytosolic catalytic domain. C. elegans HMGR-1 (Q19207) is only 550 aa,
which is too short for that architecture if the catalytic domain is intact.

This script measures three independent things from files already in this
repository (no network access, no third-party dependencies):

1. Protein length.
2. Kyte-Doolittle mean hydropathy in a sliding window, and the maximal-scoring
   segments, which is the classic first-pass signal for transmembrane helices.
3. Which InterPro, Pfam and PROSITE signatures the UniProt record matches, split
   into membrane-region signatures and catalytic-domain signatures.

Kyte-Doolittle is a crude transmembrane predictor: it is used here only to ask
whether the hydrophobic segments that the membrane region of the comparators
produces are present or absent, not to assign helix boundaries.

Usage:  python3 analyze_membrane_domain.py [repo_root]
Default repo_root is three levels above this file (the ai-gene-review checkout).
"""

from __future__ import annotations

import pathlib
import re
import sys

# Kyte & Doolittle (1982) J Mol Biol 157:105-132, hydropathy index.
KD = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5, "Q": -3.5, "E": -3.5,
    "G": -0.4, "H": -3.2, "I": 4.5, "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8,
    "P": -1.6, "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

WINDOW = 19          # ~ the length of a membrane-spanning helix
THRESHOLD = 1.6      # mean KD score at or above which a window is called hydrophobic

# Signatures that lie in the N-terminal membrane region of class I HMG-CoA
# reductases, versus signatures of the soluble catalytic part. Names are read
# from the records themselves, so a changed name does not silently alter the call.
MEMBRANE_SIGNATURES = {
    "IPR004816",   # Hydroxymethylglutaryl-CoA reductase, metazoan
    "IPR053958",   # HMGCR/SNAP/NPC1-like, sterol-sensing domain
    "IPR000731",   # Sterol-sensing-like domain
    "PF12349",     # Sterol-sensing (Pfam)
    "PS50156",     # SSD (PROSITE profile)
}
CATALYTIC_SIGNATURES = {
    "IPR002202",   # Hydroxymethylglutaryl-CoA reductase, class I/II
    "IPR004554",   # Hydroxymethylglutaryl-CoA reductase, eukaryotic/archaeal type
    "IPR023074",   # catalytic superfamily
    "IPR023076",   # conserved site
    "IPR009023",   # NAD(P)-binding superfamily
    "IPR009029",   # substrate-binding domain superfamily
    "PF00368",     # HMG-CoA_red (Pfam)
    "PS50065",     # HMG_COA_REDUCTASE_4 (PROSITE profile)
}

# Subjects: label -> UniProt flat file, relative to the repository root.
SUBJECTS = [
    ("C. elegans HMGR-1", "genes/worm/hmgr-1/hmgr-1-uniprot.txt"),
    ("D. melanogaster Hmgcr", "genes/DROME/Hmgcr/Hmgcr-uniprot.txt"),
    ("H. sapiens HMGCR", "genes/human/HMGCR/HMGCR-uniprot.txt"),
    ("S. cerevisiae Hmg1", "genes/yeast/HMG1/HMG1-uniprot.txt"),
]


def read_uniprot(path: pathlib.Path) -> dict:
    """Return accession, sequence, declared TRANSMEM features and signature ids."""
    text = path.read_text()
    accession = ""
    m = re.search(r"^AC   ([A-Z0-9]+);", text, re.M)
    if m:
        accession = m.group(1)

    seq_lines = []
    in_seq = False
    for line in text.splitlines():
        if line.startswith("SQ   "):
            in_seq = True
            continue
        if line.startswith("//"):
            in_seq = False
            continue
        if in_seq:
            seq_lines.append(line.replace(" ", ""))
    sequence = "".join(seq_lines)

    transmem = re.findall(r"^FT   TRANSMEM\s+(\S+)", text, re.M)

    signatures = set()
    for line in text.splitlines():
        if line.startswith("DR   "):
            parts = [p.strip() for p in line[5:].split(";")]
            if len(parts) >= 2:
                signatures.add(parts[1].split(":")[0])
    return {
        "accession": accession,
        "sequence": sequence,
        "transmem": transmem,
        "signatures": signatures,
    }


def hydropathy_profile(sequence: str, window: int = WINDOW) -> list[float]:
    """Mean Kyte-Doolittle score per window, indexed by window start (0-based)."""
    scores = []
    for i in range(len(sequence) - window + 1):
        chunk = sequence[i : i + window]
        values = [KD.get(aa) for aa in chunk]
        if any(v is None for v in values):
            scores.append(float("nan"))
        else:
            scores.append(sum(values) / window)  # type: ignore[arg-type]
    return scores


def hydrophobic_segments(sequence: str, threshold: float = THRESHOLD) -> list[tuple[int, int, float]]:
    """Maximal runs of windows at or above threshold, as 1-based residue spans."""
    profile = hydropathy_profile(sequence)
    segments: list[tuple[int, int, float]] = []
    start = None
    peak = float("-inf")
    for i, score in enumerate(profile):
        above = score == score and score >= threshold  # NaN-safe
        if above:
            if start is None:
                start = i
                peak = score
            else:
                peak = max(peak, score)
        elif start is not None:
            segments.append((start + 1, i - 1 + WINDOW, peak))
            start = None
            peak = float("-inf")
    if start is not None:
        segments.append((start + 1, len(profile) - 1 + WINDOW, peak))
    return segments


def main(argv: list[str]) -> int:
    root = pathlib.Path(argv[1]) if len(argv) > 1 else pathlib.Path(__file__).resolve().parents[3]
    print(f"repository root: {root}")
    print(f"window {WINDOW} aa, hydrophobic threshold mean Kyte-Doolittle >= {THRESHOLD}")
    print()

    missing = []
    rows = []
    for label, rel in SUBJECTS:
        path = root / rel
        if not path.exists():
            missing.append(rel)
            continue
        rec = read_uniprot(path)
        if not rec["sequence"]:
            missing.append(rel + " (no sequence block)")
            continue
        segs = hydrophobic_segments(rec["sequence"])
        n_term_segs = [s for s in segs if s[1] <= 400]
        rows.append((label, rec, segs, n_term_segs))

    print(f"{'protein':<24}{'acc':<9}{'len':>5}{'FT TRANSMEM':>13}"
          f"{'hydrophobic segs':>18}{'of those in 1-400':>19}")
    for label, rec, segs, n_term_segs in rows:
        print(f"{label:<24}{rec['accession']:<9}{len(rec['sequence']):>5}"
              f"{len(rec['transmem']):>13}{len(segs):>18}{len(n_term_segs):>19}")
    print()

    for label, rec, segs, _ in rows:
        spans = ", ".join(f"{a}-{b} (peak {p:.2f})" for a, b, p in segs) or "none"
        print(f"{label}: {spans}")
    print()

    print("signature matches")
    for label, rec, _, _ in rows:
        mem = sorted(rec["signatures"] & MEMBRANE_SIGNATURES)
        cat = sorted(rec["signatures"] & CATALYTIC_SIGNATURES)
        print(f"  {label}")
        print(f"    membrane-region signatures : {', '.join(mem) if mem else 'NONE'}")
        print(f"    catalytic-domain signatures: {', '.join(cat) if cat else 'NONE'}")

    if missing:
        print()
        print("not analysed (file absent from this checkout):")
        for rel in missing:
            print(f"  {rel}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
