"""Compare 4B4O phosphate contacts with KT2440 YfcH and NAD-bound E. coli GalE."""
from argparse import ArgumentParser
from pathlib import Path
import re

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB import MMCIFParser, Superimposer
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



def compare_control(human, gale, control, sites):
    # Exclude all test positions from the fit. The two flanking blocks share
    # the glycine-rich cofactor loop and Gly24-His25 in both chain A sequences.
    anchors = [6, 7, 8, 11, 12, 13, *range(23, 31)]
    fit = Superimposer()
    fit.set_atoms([human[i]["CA"] for i in anchors], [gale[i]["CA"] for i in anchors])
    fit.apply(gale.get_atoms())
    print(f"Rossmann anchor RMSD: {fit.rms:.2f} Å over {len(anchors)} Cα atoms")
    residues = [r for r in gale if r.id[0] == " " and "CA" in r]
    for i in sites:
        nearest = min(residues, key=lambda r: r["CA"] - human[i]["CA"])
        j = nearest.id[1]
        assert protein_letters_3to1[nearest.resname] == control.seq[j - 1]
        dist = nearest["CA"] - human[i]["CA"]
        print(f"  {human[i].resname}{i} -> {nearest.resname}{j}, Cα distance {dist:.2f} Å")
    nad, = [r for r in gale if r.resname == "NAD"]
    for oxygen in ("O2B", "O3B"):
        distances = [gale[31][a] - nad[oxygen] for a in ("OD1", "OD2")]
        print(f"GalE Asp31 carboxylate to NAD {oxygen}: {min(distances):.2f} Å")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("crystal", help="4B4O mmCIF")
    parser.add_argument("donor", help="Q9NRG7 UniProt flat file (displayed sequence)")
    parser.add_argument("control", help="P09147 UniProt flat file")
    parser.add_argument("control_crystal", help="1A9Y mmCIF (GalE S124A/Y149F)")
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
    compare(donor, target, sites)
    gale = MMCIFParser(QUIET=True).get_structure("1A9Y", args.control_crystal)[0]["A"]
    compare_control(model["A"], gale, control, sites)
    for record in (control, donor, target):
        positions = [m.start() + 1 for m in re.finditer(r"(?=Y...K)", str(record.seq))]
        print(f"{record.id} YxxxK motif starts: {positions}")


if __name__ == "__main__":
    main()
