"""Compare the KT2440 protein with the assayed YeiR. Optionally supply the pinned donor file."""
from argparse import ArgumentParser
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--donor", type=Path, help="UniSave P33030 version 169 flat file")
    args = parser.parse_args()
    if args.donor:
        donor_record = args.donor.read_text()
    else:
        with urlopen("https://rest.uniprot.org/unisave/P33030?versions=169&format=txt", timeout=30) as response:
            donor_record = response.read().decode()
    donor = SwissProt.read(StringIO(donor_record))
    with (Path(__file__).resolve().parents[1] / "PP_5359-uniprot.txt").open() as f:
        target = SwissProt.read(f)
    assert donor.accessions[0] == "P33030" and donor.annotation_update[1] == 169
    assert target.accessions[0] == "Q88C24" and target.annotation_update[1] == 92
    for record in (donor, target):
        signatures = {(xref[0], xref[1]) for xref in record.cross_references}
        assert {("PANTHER", "PTHR13748:SF46"), ("InterPro", "IPR051316")} <= signatures
    print("Both UniProt records carry PTHR13748:SF46 and IPR051316.")
    feature_types = {feature.type for feature in target.features}
    assert feature_types.isdisjoint({"SIGNAL", "TRANSMEM"})
    print("Q88C24 has no annotated SIGNAL or TRANSMEM feature in entry version 92.")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(donor.sequence, target.sequence)[0]
    pairs = {int(i): int(j) for i, j in alignment.indices.T if i >= 0 and j >= 0}
    identities = sum(donor.sequence[i] == target.sequence[j] for i, j in pairs.items())
    print(f"P33030 and Q88C24 share {identities} identities in {len(pairs)} aligned residue pairs "
          f"({len(donor.sequence)} and {len(target.sequence)} residues, respectively).")
    for start, end in [(9, 17), (63, 66)]:
        positions = [pairs[i] for i in range(start - 1, end)]
        assert positions == list(range(positions[0], positions[-1] + 1))
        print(f"P33030 {start}–{end} ({donor.sequence[start-1:end]}) aligns to Q88C24 "
              f"{positions[0]+1}–{positions[-1]+1} ({target.sequence[positions[0]:positions[-1]+1]}).")


if __name__ == "__main__":
    main()
