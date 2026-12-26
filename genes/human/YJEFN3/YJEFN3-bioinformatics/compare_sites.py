"""Map five NAXE sites to their native positions in aligned PTHR13232 proteins."""
import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().db)
    family = "PTHR13232"
    assert release.manifest()["release"] == "19.0"
    msa = release.alignment(family)
    sequences = release.sequences(family)
    embeddings = {}
    for accession in ("Q8NCW5", "A6XGL0", "Q8K4Z3", "Q1LVI2"):
        leaf, = [node for tree, node in release.locate_accession(accession) if tree == family]
        sequence, = [seq for label, seq in sequences.items() if label.endswith("=" + accession)]
        embedding = embed_row(msa[leaf], sequence)
        if embedding is None:
            raise ValueError(f"Alignment does not match the full sequence of {accession}")
        embeddings[accession] = (sequence, embedding)

    print("\t".join(embeddings))
    for position in (120, 123, 185, 193, 221):
        column = column_of_position(embeddings["Q8NCW5"][1], position)
        if column is None:
            raise ValueError(f"NAXE position {position} is outside the alignment")
        residues = []
        for sequence, embedding in embeddings.values():
            native, certain = embedding[column]
            if not (native and certain):
                raise ValueError(f"Unmapped or ambiguous position aligned to NAXE {position}")
            residues.append(f"{sequence[native - 1]}{native}")
        print("\t".join(residues))


if __name__ == "__main__":
    main()
