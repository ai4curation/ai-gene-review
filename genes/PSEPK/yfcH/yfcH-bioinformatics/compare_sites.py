"""Compare 4B4O phosphate contacts with KT2440 YfcH and NAD-bound E. coli GalE."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB import MMCIFParser
from Bio.PDB.Polypeptide import protein_letters_3to1


def phosphate_contacts(chain):
    ligand, = [res for res in chain if res.resname == "NDP"]
    oxygens = [ligand[name] for name in ("O1X", "O2X", "O3X")]
    contacts = {}
    for res in chain:
        if res.id[0] != " ":
            continue
        pairs = [(float(atom - oxygen), atom.name, oxygen.name) for atom in res
                 if atom.element in {"N", "O"} and atom.name not in {"N", "O", "OXT"}
                 for oxygen in oxygens]
        if pairs and min(pairs)[0] <= 3.5:
            contacts[res.id[1]] = min(pairs)
    return contacts


def compare(donor, query, sites):
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    aln = aligner.align(donor.seq, query.seq)[0]
    mapped = {i + 1: j + 1 for i, j in aln.indices.T if i >= 0 and j >= 0}
    print(f"{query.id}: {aln.counts().identities} identical / {aln.length} columns")
    for pos in sites:
        j = mapped.get(pos)
        target = f"{query.seq[j - 1]}{j}" if j else "gap"
        print(f"  {donor.seq[pos - 1]}{pos} -> {target}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("crystal", help="4B4O mmCIF")
    parser.add_argument("donor", help="Q9NRG7 UniProt flat file (displayed sequence)")
    parser.add_argument("control", help="P09147 UniProt flat file")
    args = parser.parse_args()
    model = MMCIFParser(QUIET=True).get_structure("4B4O", args.crystal)[0]
    donor = SeqIO.read(args.donor, "swiss")
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "yfcH-uniprot.txt", "swiss")
    control = SeqIO.read(args.control, "swiss")
    for record, accession, version in [(donor, "Q9NRG7", 3), (target, "Q88PV5", 1), (control, "P09147", 1)]:
        assert (record.id, record.annotations["sequence_version"]) == (accession, version)
    sites = phosphate_contacts(model["A"])
    assert len(model) == 8
    for chain in model:
        assert phosphate_contacts(chain).keys() == sites.keys()
        for pos in sites:
            assert protein_letters_3to1[chain[pos].resname] == donor.seq[pos - 1]
    for pos, (distance, atom, oxygen) in sites.items():
        print(f"Chain A {donor.seq[pos - 1]}{pos} {atom} to {oxygen}: {distance:.2f} Å")
    for query in (target, control):
        compare(donor, query, sites)


if __name__ == "__main__":
    main()
