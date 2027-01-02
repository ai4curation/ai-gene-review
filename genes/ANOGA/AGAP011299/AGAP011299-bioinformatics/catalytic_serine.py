"""Map rat PGAP1 Ser174 onto the other sequences in the PANTHER 19.0 alignment."""

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR15495"
RAT = "RAT|RGD=1303213|UniProtKB=Q765A7"


def main() -> None:
    release = PantherRelease()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"Missing tree for {FAMILY}")
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    ordered_ids = [RAT, "HUMAN|HGNC=25712|UniProtKB=Q75T13",
                   "ANOGA|EnsemblGenome=AGAP011299|UniProtKB=A0A1S4H698"]
    column = None
    print("accession\tleaf\talignment_column\tposition\tresidue\tlocal_sequence_plus_minus_4")
    for identifier in ordered_ids:
        accession = identifier.rsplit("=", 1)[1]
        leaf = tree.find_leaf(f"UniProtKB:{accession}")
        if leaf is None or identifier not in sequences:
            raise SystemExit(f"Missing {accession} in {FAMILY}")
        sequence = sequences[identifier]
        row = alignment[leaf]
        mapping = embed_row(row, sequence)
        if mapping is None:
            raise SystemExit(f"Cannot map {accession} to its complete sequence")
        if identifier == RAT:
            column = column_of_position(mapping, 174)
        if column is None:
            raise SystemExit("Rat position 174 is absent from the alignment")
        position, certain = mapping[column]
        if not position or not certain:
            raise SystemExit(f"Unresolved position in {accession} at column {column + 1}")
        window = sequence[position - 5:position + 4]
        print(accession, tree.ptn_of[leaf], column + 1, position, row[column], window, sep="\t")


if __name__ == "__main__":
    main()
