"""Identity between M. genitalium Nox (MG275, Q49408) and M. bovis NOX.

The M. bovis NOX characterised biochemically in PMID:28246386 is RefSeq
WP_013954704 (MBOV_RS01500, as named in that paper). This script fetches
that sequence from NCBI E-utilities, aligns it locally to Nox (BLOSUM62,
gap open -10, extend -0.5) and reports identity and coverage, and the
residue at the M. bovis catalytic Cys and at Nox Cys43. Values are computed.

Usage: python compare_nox_mbovis.py <nox-uniprot.txt>
"""
import sys
import urllib.request

from Bio import Align
from Bio.Align import substitution_matrices

from compare_nox_pdhD import read_seq

URL = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    "?db=protein&id=WP_013954704&rettype=fasta"
)


def main(nox_path):
    nox = read_seq(nox_path)
    with urllib.request.urlopen(URL, timeout=60) as resp:
        lines = resp.read().decode().strip().split("\n")
    header, mbov = lines[0], "".join(lines[1:])
    print(f"M. bovis sequence: {header} ({len(mbov)} aa)")
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    aligner.mode = "local"
    aln = aligner.align(nox, mbov)[0]
    ident = cols = 0
    mapping = {}
    for (s, e), (t, u) in zip(*aln.aligned):
        for i, j in zip(range(s, e), range(t, u)):
            cols += 1
            mapping[i] = j
            ident += nox[i] == mbov[j]
    cov_nox = len(mapping) / len(nox)
    cov_mbov = len(set(mapping.values())) / len(mbov)
    print(
        f"local: identical {ident}/{cols} aligned columns ({100 * ident / cols:.1f}%); "
        f"covers {100 * cov_nox:.0f}% of Nox and {100 * cov_mbov:.0f}% of M. bovis NOX"
    )
    j = mapping.get(42)
    print(f"Nox C43 aligns to M. bovis {mbov[j] + str(j + 1) if j is not None else 'gap'}")


if __name__ == "__main__":
    main(sys.argv[1])
