"""Count PANTHER 19.0 residues aligned to the two assayed cysteines in human CUTC."""

from collections import Counter
from pathlib import Path
from io import StringIO

import requests

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR12598")
    alignment = release.alignment("PTHR12598")
    human = next(n for n in tree.leaves_below(tree.root) if "UniProtKB=Q9NTM9" in tree.nodes[n].long_id)
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "CUTC-uniprot.txt", "swiss")
    sequence = str(record.seq)
    reference = alignment[human].upper()
    columns = [i for i, residue in enumerate(reference) if residue != "-"]
    ungapped = reference.replace("-", "")
    sites = []
    for position in (31, 52):
        window = sequence[position - 5:position + 4]
        assert window[4] == "C" and ungapped.count(window) == 1
        sites.append(columns[ungapped.index(window) + 4])

    counts = Counter()
    exceptions = []
    for leaf in tree.leaves_below(tree.root):
        pair = "".join(alignment[leaf][i].upper() for i in sites)
        counts[pair] += 1
        if pair != "CC":
            exceptions.append((tree.nodes[leaf].long_id, pair))
    print("C31/C52 aligned pairs:", ", ".join(f"{pair} {count}" for pair, count in sorted(counts.items())))
    for name, pair in sorted(exceptions):
        print(name, pair)


    # The copper-binding bacterial protein was assayed outside the PANTHER leaf set.
    response = requests.get("https://rest.uniprot.org/uniprotkb/Q87DU4.fasta", timeout=30)
    response.raise_for_status()
    control = SeqIO.read(StringIO(response.text), "fasta")
    assert control.id.split("|")[1] == "Q87DU4" and "SV=1" in control.description
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    aligned = aligner.align(sequence, str(control.seq))[0].indices
    for position in (31, 52):
        column = list(aligned[0]).index(position - 1)
        control_index = int(aligned[1, column])
        assert control_index >= 0
        print(f"Human C{position} aligns to Q87DU4 {control.seq[control_index]}{control_index + 1}.")


if __name__ == "__main__":
    main()
