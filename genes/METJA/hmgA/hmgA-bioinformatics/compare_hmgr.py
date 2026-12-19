"""Compare M. jannaschii HMG-CoA reductase (MJ0705, Q58116) with characterised class I
and class II HMG-CoA reductases.

Fetches sequences from UniProt REST, makes global pairwise alignments (Biopython
PairwiseAligner, BLOSUM62, gap open -10, extend -0.5) and reports:
  * percent identity over aligned (non-gap) columns and coverage of the query;
  * the MJ0705 residue aligned to each human HMGCR (P04035) active-site residue and
    NADP(+)-binding residue annotated in UniProt.

Run:  python compare_hmgr.py
Results depend on the live UniProt sequences; nothing is hardcoded.
"""

from __future__ import annotations

import sys
import urllib.request

from Bio import Align
from Bio.Align import substitution_matrices

QUERY = ("Q58116", "M. jannaschii MJ0705 (target)")
COMPARATORS = [
    ("A0A4V8GZY0", "M. thermolithotrophicus HMGR (crystal structure with NADPH, PMID:30702149)", "I"),
    ("Q59468", "H. volcanii HmgA (NADPH, PMID:8550415)", "I"),
    ("O08424", "S. solfataricus HmgA (NADPH not NADH, PMID:9171410)", "I"),
    ("P04035", "Human HMGCR (class I canonical)", "I"),
    ("P13702", "P. mevalonii MvaA (class II, NAD-dependent, EC 1.1.1.88)", "II"),
    ("O28538", "A. fulgidus HmgA (class II, dual NAD(H)/NADP(H), PMID:10892815)", "II"),
]
# Human HMGCR (P04035) positions from the UniProt feature table.
HUMAN_SITES = {
    559: "ACT_SITE charge relay (Glu)",
    691: "ACT_SITE charge relay (Lys)",
    767: "ACT_SITE charge relay (Asp)",
    866: "ACT_SITE proton donor (His)",
    626: "BINDING NADP(+) 626..628",
    627: "BINDING NADP(+) 626..628",
    628: "BINDING NADP(+) 626..628",
    653: "BINDING NADP(+) 653..661",
    654: "BINDING NADP(+) 653..661",
    655: "BINDING NADP(+) 653..661",
    656: "BINDING NADP(+) 653..661",
    657: "BINDING NADP(+) 653..661",
    658: "BINDING NADP(+) 653..661",
    659: "BINDING NADP(+) 653..661",
    660: "BINDING NADP(+) 653..661",
    661: "BINDING NADP(+) 653..661",
    870: "BINDING NADP(+) 870..871",
    871: "BINDING NADP(+) 870..871",
}


def fetch(acc: str) -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url, timeout=60) as fh:
        lines = fh.read().decode().splitlines()
    return "".join(line.strip() for line in lines if not line.startswith(">"))


def aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.mode = "global"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10
    al.extend_gap_score = -0.5
    al.end_gap_score = 0
    return al


def pair_map(aln) -> dict[int, int]:
    """Map 1-based positions of sequence B (second) to 1-based positions of A."""
    out: dict[int, int] = {}
    for (a0, a1), (b0, b1) in zip(*aln.aligned):
        for i in range(a1 - a0):
            out[b0 + i + 1] = a0 + i + 1
    return out


def stats(aln, qlen: int) -> tuple[float, float, int]:
    ident = 0
    cols = 0
    q, s = aln[0], aln[1]
    for x, y in zip(q, s):
        if x != "-" and y != "-":
            cols += 1
            ident += x == y
    return 100.0 * ident / cols, 100.0 * cols / qlen, cols


def main() -> int:
    al = aligner()
    qseq = fetch(QUERY[0])
    print(f"# Query {QUERY[0]} {QUERY[1]}: {len(qseq)} aa\n")
    print("| Comparator | Class | Length | Identity (aligned cols) | Query coverage |")
    print("|---|---|---|---|---|")
    seqs = {}
    for acc, label, cls in COMPARATORS:
        s = fetch(acc)
        seqs[acc] = s
        aln = al.align(qseq, s)[0]
        pid, cov, cols = stats(aln, len(qseq))
        print(f"| {acc} {label} | {cls} | {len(s)} | {pid:.1f}% ({cols}) | {cov:.1f}% |")
    print()
    human = seqs["P04035"]
    aln = al.align(qseq, human)[0]
    hmap = pair_map(aln)
    print("## Human HMGCR (P04035) annotated sites and the aligned MJ0705 residue\n")
    print("| Human position | Human residue | Feature | MJ0705 position | MJ0705 residue |")
    print("|---|---|---|---|---|")
    for pos, feat in HUMAN_SITES.items():
        qpos = hmap.get(pos)
        qres = qseq[qpos - 1] if qpos else "-"
        print(f"| {pos} | {human[pos - 1]} | {feat} | {qpos or '-'} | {qres} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
