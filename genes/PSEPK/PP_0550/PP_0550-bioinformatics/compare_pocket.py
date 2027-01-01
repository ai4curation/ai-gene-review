"""Map the 2'-phosphate contacts of human HTATIP2 to the KT2440 sequence."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB import MMCIFParser
from Bio.PDB.Polypeptide import protein_letters_3to1


def compare(target, donor, structure):
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    alignment = aligner.align(target.seq, donor.seq)[0]
    correspondence = {j + 1: i + 1 for i, j in alignment.indices.T if i >= 0 and j >= 0}
    print(f"{target.id}: {alignment.counts().identities} identical / {alignment.length} alignment columns")
    features = [f for f in donor.features if f.type == "BINDING" and f.qualifiers.get("ligand") == "NADPH"]
    positions = {i for feature in features for i in feature.location}
    identical = sum(donor.seq[i] == target.seq[correspondence[i + 1] - 1]
                    for i in positions if i + 1 in correspondence)
    print(f"{identical} identical among {len(positions)} donor NADPH-binding positions")
    chain = structure[0]["A"]
    ligand, = [r for r in chain if r.resname == "NDP"]
    phosphate_oxygens = [ligand[key] for key in ("O1X", "O2X", "O3X")]
    for residue in chain:
        if residue.id[0] != " ":
            continue
        contacts = [(float(atom - oxygen), atom.name, oxygen.name)
                    for atom in residue if atom.element in ("N", "O") and atom.name not in ("N", "O", "OXT")
                    for oxygen in phosphate_oxygens]
        if not contacts:
            continue
        distance, atom, oxygen = min(contacts)
        if distance > 3.5:
            continue
        pos = residue.id[1]
        assert donor.seq[pos - 1] == protein_letters_3to1[residue.resname]
        mapped = correspondence.get(pos)
        target_site = f"{target.seq[mapped - 1]}{mapped}" if mapped else "gap"
        print(f"{donor.seq[pos - 1]}{pos} {atom} to {oxygen}: {distance:.2f} A -> {target_site}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="Q9BUP3 UniProt flat file, sequence version 2")
    parser.add_argument("crystal", type=Path, help="2BKA mmCIF from wwPDB")
    parser.add_argument("comparison", type=Path, help="KT2440 PP_0080 (Q88RP9) UniProt flat file")
    args = parser.parse_args()
    donor = SeqIO.read(args.donor, "swiss")
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_0550-uniprot.txt", "swiss")
    control = SeqIO.read(args.comparison, "swiss")
    assert (donor.id, donor.annotations["sequence_version"]) == ("Q9BUP3", 2)
    assert (target.id, target.annotations["sequence_version"]) == ("Q88QE4", 1)
    assert (control.id, control.annotations["sequence_version"]) == ("Q88RP9", 1)
    structure = MMCIFParser(QUIET=True).get_structure("2BKA", args.crystal)
    for query in (target, control):
        compare(query, donor, structure)
