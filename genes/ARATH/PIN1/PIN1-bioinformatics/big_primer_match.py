"""Which BIG gene were the mScarlet-i fusion fragments of Modrego et al. 2023 cloned from?

Question
--------
The paper "Mapping of the Classical Mutation rosette Highlights a Role for Calcium in
Wound-Induced Rooting" (cached as
publications/url_https___oup.silverchair-cdn.com_article-minimal_6833154.md) studies the
tomato rosette mutant, which maps to the tomato BIG gene (Solyc02g089260), and reports
that a fusion of the C-terminal region of "the BIG protein" to mScarlet-i localises to
the endoplasmic reticulum and to ER bodies in Arabidopsis cotyledons. The text read here
does not say whether the fragments come from the tomato or the Arabidopsis gene. The
Materials and Methods print three cloning primers, for fragments III and VI. This script
searches both coding sequences for them.

Inputs
------
- The two coding sequences, as FASTA from the Ensembl REST service (`--download` fetches
  them again): AT3G02260.1 (Arabidopsis BIG) and mRNA-Solyc02g089260.4.1 (tomato BIG).
- The primers, which are checked to occur verbatim in the cached text of the paper.

Nothing is hardcoded but the primer sequences and the two sequence identifiers. For each
primer the script reports the longest exact match on either strand of each coding
sequence.

Run (standard library only; from any directory):
  python big_primer_match.py > output.txt
"""

from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
PAPER = REPO / "publications" / "url_https___oup.silverchair-cdn.com_article-minimal_6833154.md"
ENSEMBL = "https://rest.ensembl.org/sequence/id/{identifier}?type=cds"

SEQUENCES: dict[str, tuple[str, Path]] = {
    "Arabidopsis BIG, AT3G02260.1": ("AT3G02260.1", HERE / "AT3G02260.1-cds.fa"),
    "tomato BIG, Solyc02g089260.4.1": (
        "mRNA-Solyc02g089260.4.1",
        HERE / "Solyc02g089260.4.1-cds.fa",
    ),
}

# As printed in the Materials and Methods of the paper ("primer for III: ... and ...
# and Primer for VI: ...").
PRIMERS: dict[str, str] = {
    "fragment III, first primer": "GTCAATCTCGGGAAAGACAAAG",
    "fragment III, second primer": "CCCAGGCTTATTTCTTCGGGCTTTG",
    "fragment VI primer": "CGAGGTGGAGGAAGAGATAGC",
}

COMPLEMENT = str.maketrans("ACGT", "TGCA")


class Match(NamedTuple):
    """Longest exact match of a primer in a sequence."""

    length: int
    strand: str
    primer_offset: int
    position: int


def reverse_complement(sequence: str) -> str:
    """Return the reverse complement of an upper-case DNA sequence.

    >>> reverse_complement("AACG")
    'CGTT'
    """
    return sequence.translate(COMPLEMENT)[::-1]


def longest_match(sequence: str, primer: str, minimum: int = 8) -> Match:
    """Find the longest exact substring of ``primer`` in ``sequence`` on either strand.

    ``position`` is the 0-based start of the match in ``sequence``; ``primer_offset`` is
    the 0-based start of the matching part within the primer as it lies on that strand.
    A match shorter than ``minimum`` is reported with length 0.

    >>> longest_match("TTTACGTACGTTT", "ACGTACG", minimum=4)
    Match(length=7, strand='+', primer_offset=0, position=3)
    >>> longest_match("GGGACGTAAGGGG", "CTTACGT", minimum=4)
    Match(length=7, strand='-', primer_offset=0, position=3)
    >>> longest_match("TTTTTTTT", "ACGTACGT").length
    0
    """
    best = Match(0, "+", 0, -1)
    for strand, query in (("+", primer), ("-", reverse_complement(primer))):
        for length in range(len(query), max(minimum, best.length + 1) - 1, -1):
            hits = [
                (start, sequence.find(query[start : start + length]))
                for start in range(len(query) - length + 1)
            ]
            found = [(start, position) for start, position in hits if position >= 0]
            if found:
                start, position = found[0]
                best = Match(length, strand, start, position)
                break
    return best


def read_fasta(path: Path) -> str:
    """Read a single-record FASTA file and return the sequence in upper case."""
    lines = path.read_text().splitlines()
    return "".join(line.strip() for line in lines if not line.startswith(">")).upper()


def download(identifier: str, path: Path) -> None:
    """Fetch the coding sequence of an Ensembl transcript as FASTA."""
    request = urllib.request.Request(
        ENSEMBL.format(identifier=identifier), headers={"Content-Type": "text/x-fasta"}
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        path.write_bytes(response.read())


def main() -> None:
    """Report where each primer of the paper lies in the two BIG coding sequences."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--download",
        action="store_true",
        help="fetch the two coding sequences again from the Ensembl REST service",
    )
    args = parser.parse_args()
    if args.download:
        for identifier, path in SEQUENCES.values():
            download(identifier, path)

    paper = PAPER.read_text()
    for name, primer in PRIMERS.items():
        assert primer in paper, f"{name} ({primer}) is not in the cached text of the paper"
    print(f"primers found verbatim in the cached paper text: {len(PRIMERS)} of {len(PRIMERS)}")
    print()
    header = (
        "sequence",
        "cds_length_nt",
        "primer",
        "primer_length",
        "longest_exact_match",
        "strand",
        "unmatched_5prime_nt",
        "unmatched_3prime_nt",
        "cds_start_1based",
        "cds_end_1based",
        "codon_of_start",
        "in_frame",
        "nt_from_match_start_to_cds_end",
    )
    print("\t".join(header))
    for label, (_, path) in SEQUENCES.items():
        cds = read_fasta(path)
        for name, primer in PRIMERS.items():
            match = longest_match(cds, primer)
            if match.length == 0:
                row = (label, len(cds), name, len(primer), "none of 8 nt or more") + ("-",) * 8
            else:
                # Unmatched ends of the primer. On the minus strand the match is found with
                # the reverse complement, so the offsets swap ends.
                before = match.primer_offset
                after = len(primer) - match.primer_offset - match.length
                five, three = (before, after) if match.strand == "+" else (after, before)
                row = (
                    label,
                    len(cds),
                    name,
                    len(primer),
                    match.length,
                    match.strand,
                    five,
                    three,
                    match.position + 1,
                    match.position + match.length,
                    match.position // 3 + 1,
                    "yes" if match.position % 3 == 0 else "no",
                    len(cds) - match.position,
                )
            print("\t".join(str(value) for value in row))


if __name__ == "__main__":
    main()
