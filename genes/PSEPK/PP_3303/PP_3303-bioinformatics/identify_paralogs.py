# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython>=1.83"]
# ///
"""Identify PP_3303 among the KAS enzymes of P. putida and E. coli.

Recomputes every identity percentage quoted in the PP_3303 and fabF reviews, and
the catalytic-residue correspondences quoted in the actI-ORF2 review.

Run:  uv run genes/PSEPK/PP_3303/PP_3303-bioinformatics/identify_paralogs.py

Local UniProt flat files in the repo are the source for the reviewed proteins.
P. putida F1 and E. coli sequences are fetched once and cached in sequences/.
The F1 proteins have no live UniProtKB entry (A5W712, A5W350 and A5W139 are all
deleted as "Not part of a reference proteome"), so they come from KEGG, which
serves them under their locus tags; their stable identifiers are GenBank protein
ids, recorded below.
"""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
CACHE = HERE / "sequences"

# Reviewed proteins: read from the repo's own UniProt flat files, never the network.
LOCAL = {
    "PP_3303 (Q88HQ0, KT2440)": "genes/PSEPK/PP_3303/PP_3303-uniprot.txt",
    "fabF (Q88LL4, KT2440 PP_1916)": "genes/PSEPK/fabF/fabF-uniprot.txt",
    "fabB (Q88FC3, KT2440 PP_4175)": "genes/PSEPK/fabB/fabB-uniprot.txt",
    "actI-ORF1 (Q02059, S. coelicolor)": "genes/STRCO/actI-ORF1/actI-ORF1-uniprot.txt",
    "actI-ORF2 (Q02062, S. coelicolor)": "genes/STRCO/actI-ORF2/actI-ORF2-uniprot.txt",
}
# Comparators. KEGG locus -> label (GenBank protein id for citation).
KEGG = {
    "ppf:Pput_2422": "F1 FabF2 (Pput_2422, GenBank ABQ78560)",
    "ppf:Pput_3798": "F1 FabF1 (Pput_3798, GenBank ABQ79922)",
    "ppf:Pput_1693": "F1 FabB (Pput_1693, GenBank ABQ77849)",
    "ppf:Pput_2425": "F1 TetR regulator (Pput_2425)",
    "ppf:Pput_2424": "F1 efflux MFP subunit (Pput_2424)",
    "ppf:Pput_2423": "F1 acriflavin resistance protein (Pput_2423)",
}
UNIPROT = {
    "P0AAI5": "E. coli FabF (P0AAI5)",
    "P0A953": "E. coli FabB (P0A953)",
    "Q88HQ3": "KT2440 PP_3300 (TetR regulator)",
    "Q88HQ2": "KT2440 PP_3301 (efflux MFP subunit)",
    "Q88HQ1": "KT2440 PP_3302 (RND efflux transporter)",
}


def flatfile_sequence(path: Path) -> str:
    body = path.read_text().split("SQ   ")[1].split("\n", 1)[1].split("//")[0]
    return re.sub(r"\s", "", body)


def fetch(url: str, dest: Path) -> str:
    if not dest.exists():
        CACHE.mkdir(exist_ok=True)
        with urllib.request.urlopen(url, timeout=60) as fh:  # noqa: S310
            dest.write_bytes(fh.read())
    return dest.read_text()


def kegg_sequence(locus: str) -> str:
    text = fetch(
        f"https://rest.kegg.jp/get/{locus}/aaseq",
        CACHE / f"{locus.replace(':', '_')}.fasta",
    )
    return "".join(line.strip() for line in text.splitlines() if not line.startswith(">"))


def uniprot_sequence(acc: str) -> str:
    text = fetch(
        f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", CACHE / f"{acc}.fasta"
    )
    return "".join(line.strip() for line in text.splitlines() if not line.startswith(">"))


def aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    al.end_gap_score = 0
    return al


def compare(al, a_seq: str, b_seq: str, positions: tuple[int, ...] = ()):
    """Return (identities, aligned_columns, {a_position: (b_position, b_residue)})."""
    alignment = al.align(a_seq, b_seq)[0]
    mapping: dict[int, int] = {}
    for (a_start, a_end), (b_start, b_end) in zip(*alignment.aligned):
        for offset in range(a_end - a_start):
            mapping[a_start + offset] = b_start + offset
    identities = sum(a_seq[i] == b_seq[j] for i, j in mapping.items())
    picked = {}
    for pos in positions:
        j = mapping.get(pos - 1)
        picked[pos] = (j + 1, b_seq[j]) if j is not None else (None, "-")
    return identities, len(mapping), picked


def main() -> int:
    seqs = {label: flatfile_sequence(REPO / rel) for label, rel in LOCAL.items()}
    try:
        for locus, label in KEGG.items():
            seqs[label] = kegg_sequence(locus)
        for acc, label in UNIPROT.items():
            seqs[label] = uniprot_sequence(acc)
    except Exception as exc:  # network unavailable: report, do not fabricate
        print(f"Could not fetch comparator sequences: {exc}", file=sys.stderr)
        print("Re-run with network access; nothing is computed from missing data.",
              file=sys.stderr)
        return 1

    al = aligner()
    pp, fabf = "PP_3303 (Q88HQ0, KT2440)", "fabF (Q88LL4, KT2440 PP_1916)"
    fabb = "fabB (Q88FC3, KT2440 PP_4175)"
    orf1, orf2 = "actI-ORF1 (Q02059, S. coelicolor)", "actI-ORF2 (Q02062, S. coelicolor)"

    print("## Identity of the reviewed proteins against their comparators\n")
    print("| query | subject | identities / aligned | identity |")
    print("|---|---|---|---|")
    pairs = [
        (pp, "F1 FabF2 (Pput_2422, GenBank ABQ78560)"),
        (pp, fabf),
        (pp, "E. coli FabF (P0AAI5)"),
        (pp, fabb),
        (pp, "F1 FabB (Pput_1693, GenBank ABQ77849)"),
        (fabf, "F1 FabF1 (Pput_3798, GenBank ABQ79922)"),
        (fabf, "E. coli FabF (P0AAI5)"),
        (fabb, "F1 FabB (Pput_1693, GenBank ABQ77849)"),
        ("KT2440 PP_3300 (TetR regulator)", "F1 TetR regulator (Pput_2425)"),
        ("KT2440 PP_3301 (efflux MFP subunit)", "F1 efflux MFP subunit (Pput_2424)"),
        ("KT2440 PP_3302 (RND efflux transporter)",
         "F1 acriflavin resistance protein (Pput_2423)"),
    ]
    for a, b in pairs:
        ident, cols, _ = compare(al, seqs[a], seqs[b])
        print(f"| {a} | {b} | {ident}/{cols} | {100 * ident / cols:.1f}% |")

    print("\n## Catalytic triad correspondences\n")
    print("| anchor | position | actI-ORF2 | E. coli FabF |")
    print("|---|---|---|---|")
    _, _, to_orf2 = compare(al, seqs[orf1], seqs[orf2], (212, 352, 389))
    _, _, to_ec = compare(al, seqs[orf1], seqs["E. coli FabF (P0AAI5)"], (212, 352, 389))
    for pos in (212, 352, 389):
        res = seqs[orf1][pos - 1]
        o2_pos, o2_res = to_orf2[pos]
        ec_pos, ec_res = to_ec[pos]
        print(f"| actI-ORF1 {res}{pos} | {pos} | {o2_res}{o2_pos} | {ec_res}{ec_pos} |")

    print("\n## Catalytic triad of the Pseudomonas proteins, anchored on E. coli FabF\n")
    print("| protein | C164 | H304 | H341 |")
    print("|---|---|---|---|")
    for label in (pp, fabf, orf1, orf2):
        _, _, picked = compare(al, seqs["E. coli FabF (P0AAI5)"], seqs[label],
                               (164, 304, 341))
        cells = " | ".join(f"{r}{p}" for p, r in picked.values())
        print(f"| {label} | {cells} |")

    print("\n## Context motifs read directly off the sequences\n")
    for label, pos in ((orf2, 161), (orf2, 297), (orf2, 332), (orf2, 145)):
        s = seqs[label]
        print(f"- {label} {s[pos - 1]}{pos}: `{s[max(0, pos - 6):pos + 5]}`")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
