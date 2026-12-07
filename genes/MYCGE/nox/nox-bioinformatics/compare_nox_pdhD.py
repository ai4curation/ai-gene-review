"""Compare M. genitalium Nox (MG275, Q49408) with PdhD/LpdA (MG271, P47513).

Reads the committed UniProt flat files, performs a global and a local
pairwise alignment (BLOSUM62, gap open -10, extend -0.5), reports identity
and coverage, and checks the catalytic features that distinguish a class-I
dihydrolipoyl dehydrogenase (CXXXXC redox-active disulfide near the FAD
motif; C-terminal His proton acceptor) from a class-III NADH oxidase
(single redox-active Cys). Nothing is hard-coded: all values are computed.

Usage: python compare_nox_pdhD.py <nox-uniprot.txt> <pdhD-uniprot.txt>
"""
import re
import sys

from Bio import Align
from Bio.Align import substitution_matrices


def read_seq(path):
    text = open(path).read()
    block = text.split("\nSQ ")[1].split("\n", 1)[1].split("//")[0]
    return "".join(c for c in block if c.isalpha())


def aligned_stats(aln, a, b):
    ident = 0
    cols = 0
    a_cov = set()
    b_cov = set()
    for (as_, ae), (bs, be) in zip(*aln.aligned):
        for i, j in zip(range(as_, ae), range(bs, be)):
            cols += 1
            a_cov.add(i)
            b_cov.add(j)
            if a[i] == b[j]:
                ident += 1
    return ident, cols, len(a_cov) / len(a), len(b_cov) / len(b)


def map_pos(aln, pos0):
    for (as_, ae), (bs, be) in zip(*aln.aligned):
        if as_ <= pos0 < ae:
            return bs + (pos0 - as_)
    return None


def main(nox_path, pdh_path):
    nox = read_seq(nox_path)
    pdh = read_seq(pdh_path)
    print(f"Nox length {len(nox)}; PdhD length {len(pdh)}")
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    galn = None
    for mode in ("global", "local"):
        aligner.mode = mode
        aln = aligner.align(pdh, nox)[0]
        ident, cols, cov_pdh, cov_nox = aligned_stats(aln, pdh, nox)
        print(
            f"{mode}: score {aln.score:.1f}; identical {ident}/{cols} aligned "
            f"columns ({100 * ident / cols:.1f}%); covers {100 * cov_pdh:.0f}% of "
            f"PdhD and {100 * cov_nox:.0f}% of Nox"
        )
        if mode == "global":
            galn = aln
    print(f"PdhD Cys positions: {[m.start() + 1 for m in re.finditer('C', pdh)]}")
    print(f"Nox Cys positions: {[m.start() + 1 for m in re.finditer('C', nox)]}")
    for name, s in (("PdhD", pdh), ("Nox", nox)):
        hits = [m.start() + 1 for m in re.finditer(r"(?=C....C)", s)]
        hits = [(p, s[p - 1 : p + 5]) for p in hits]
        print(f"{name} CXXXXC motifs: {hits if hits else 'none'}")
    # Annotated catalytic features from each UniProt record (by-similarity
    # annotations), printed with the residue found at that position.
    for name, path, s in (("PdhD", pdh_path, pdh), ("Nox", nox_path, nox)):
        text = open(path).read()
        for kind, pos, note in re.findall(
            r"FT   (ACT_SITE|DISULFID)\s+(\d+(?:\.\.\d+)?)\n(?:FT\s+/note=\"([^\"]*)\")?",
            text,
        ):
            residues = [s[int(x) - 1] + x for x in pos.split("..")]
            print(f"{name} {kind} {pos} ({', '.join(residues)}): {note}")
    # Pairwise residue mapping is NOT reported: inspection of the global
    # alignment shows the N-terminal FAD/redox-centre region is gapped and
    # misaligned at this identity, so position-to-position transfer would be
    # unreliable. The argument therefore rests on motif presence/absence.


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
