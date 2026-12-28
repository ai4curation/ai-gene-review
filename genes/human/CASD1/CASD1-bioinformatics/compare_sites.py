"""Rebuild RESULTS.md with the repository's retained PANTHER 19.0 release."""

from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR13533"
    release = PantherRelease()
    tree = release.tree(family)
    sequences = release.sequences(family)
    reference_leaf = tree.find_leaf("UniProtKB:Q96PB1")
    reference = sequences[tree.nodes[reference_leaf].long_id]
    positions = (94, 270, 273, 446)
    reference_sites = "".join(reference[position - 1] for position in positions)
    assert reference_sites == "SDHH"

    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    rows = [
        "# CASD1 deuterostome residue comparison",
        "",
        "Run `uv run python genes/human/CASD1/CASD1-bioinformatics/compare_sites.py` "
        "from the repository root with PANTHER 19.0 available to PantherRelease.",
        "",
        "The first optimal global alignment to human Q96PB1 uses BLOSUM62 with gap "
        "scores of −10 (open) and −0.5 (extend). A dash denotes a gap opposite the human residue.",
        "",
        "| Leaf | S94 | D270 | H273 | H446 |",
        "|---|---|---|---|---|",
    ]
    leaves = tree.leaves_below(tree.an_of["PTN000338697"])
    conserved = 0
    for leaf in leaves:
        identifier = tree.nodes[leaf].long_id
        alignment = aligner.align(reference, sequences[identifier])[0]
        columns = alignment.inverse_indices[0]
        residues = [alignment[1, columns[position - 1]] for position in positions]
        accession = identifier.split("UniProtKB=")[-1]
        rows.append("| " + " | ".join([accession, *residues]) + " |")
        conserved += "".join(residues) == reference_sites
    rows.extend([
        "",
        f"Across the {len(leaves)} descendants of PTN000338697, the human S94/D270/H273/H446 "
        f"pattern is retained in {conserved} full-length pairwise alignments.",
        "",
    ])
    Path(__file__).with_name("RESULTS.md").write_text("\n".join(rows))


if __name__ == "__main__":
    main()
