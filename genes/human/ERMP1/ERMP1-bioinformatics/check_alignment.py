"""Regenerate the canonical human/rat ERMP1 alignment and check the recorded results."""

from pathlib import Path

import yaml
from Bio import SeqIO, SwissProt
from Bio.Align import PairwiseAligner


DIRECTORY = Path(__file__).resolve().parent
HUMAN_SITES = (205, 207, 217, 251, 252, 278, 354)


def main():
    source_records = yaml.safe_load((DIRECTORY.parent / "ERMP1-source-records.yaml").read_text())
    record, = (source for source in source_records["sources"] if "alignment_file" in source)
    fasta = DIRECTORY / Path(record["alignment_file"]).name
    human_row, rat_row = SeqIO.parse(fasta, "fasta")
    if (human_row.id, rat_row.id) != ("Q7Z2K6", "Q6UPR8"):
        raise ValueError("Expected canonical human Q7Z2K6 followed by rat Q6UPR8")

    with (DIRECTORY.parent / "ERMP1-uniprot.txt").open() as source:
        human = SwissProt.read(source).sequence
    rat = str(rat_row.seq).replace("-", "")
    aligner = PairwiseAligner(
        mode="global", match_score=2, mismatch_score=-1, open_gap_score=-8, extend_gap_score=-1
    )
    alignment = aligner.align(human, rat)[0]
    if (alignment[0], alignment[1]) != (str(human_row.seq), str(rat_row.seq)):
        raise ValueError("Regenerated rows differ from the committed alignment")

    identities = sum(a == b for a, b in zip(alignment[0], alignment[1]))
    columns = alignment.shape[1]
    pairs = []
    for site in HUMAN_SITES:
        column = alignment.inverse_indices[0][site - 1]
        rat_index = alignment.indices[1, column]
        if rat_index < 0:
            raise ValueError(f"Human site {site} aligns to a gap")
        pairs.append(f"{human[site - 1]}{site}/{rat[rat_index]}{rat_index + 1}")

    mapping = f"{human_row.id} / {rat_row.id} | " + ", ".join(pairs)
    if (identities, columns) != (record["identical_residues"], record["alignment_columns"]):
        raise ValueError(f"Alignment counts differ from the source record: {identities}/{columns}")
    if mapping not in record["records"]:
        raise ValueError(f"Residue mapping differs from the source record: {mapping}")
    print(f"{identities} identical residues over {columns} alignment columns")
    print(mapping)


if __name__ == "__main__":
    main()
