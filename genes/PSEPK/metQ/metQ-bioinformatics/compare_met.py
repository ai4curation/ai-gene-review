"""Compare KT2440 paralogs with E. coli K-12, and map the 4YAH ligand contacts."""
import argparse
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

HERE = Path(__file__).resolve().parent
PSEPK = HERE.parents[1]


def contacts(path):
    chain = PDBParser(QUIET=True).get_structure("4YAH", path)[0]["X"]
    ligand = chain[("H_MET", 301, " ")]
    for r in chain:
        if r.id[0] == " " and any(a - b <= 4.0 for a in r for b in ligand
                                    if a.element != "H" and b.element != "H"):
            yield r.id[1], seq1(r.resname)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract-contacts", type=Path, metavar="4YAH.pdb")
    args = parser.parse_args()
    if args.extract_contacts:
        for position, aa in contacts(args.extract_contacts):
            print(position, aa, sep="\t")
        return

    donors = SeqIO.to_dict(SeqIO.parse(HERE / "ecoli.fasta", "fasta"))
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    for gene in ("metQ", "PP_0221", "metI", "metP"):
        record = SeqIO.read(PSEPK / gene / f"{gene}-uniprot.txt", "swiss")
        receptor = gene in ("metQ", "PP_0221")
        for acc in (("P28635", "P04846") if receptor else ("P31547",)):
            template = donors[acc]
            alignment = aligner.align(template.seq, record.seq)[0]
            counts = alignment.counts()
            pairs = counts.identities + counts.mismatches
            print(f"{gene} ({record.id}) vs {acc}: {counts.identities}/{pairs} identical aligned pairs "
                  f"({counts.identities / pairs:.1%}).")
            if acc == "P28635":
                mapping = {i+1: j+1 for i, j in zip(*alignment.indices) if i >= 0 and j >= 0}
                residues = []
                for line in (HERE / "4YAH-contacts.tsv").read_text().splitlines():
                    pos, aa = line.split()
                    pos = int(pos)
                    assert template.seq[pos - 1] == aa
                    j = mapping.get(pos)
                    hit = f"{record.seq[j-1]}{j}" if j else "gap"
                    residues.append(f"{aa}{pos}/{hit}")
                print(f"4YAH/{gene} contact pairs: {', '.join(residues)}.")
        if receptor:
            signal = next(f for f in record.features if f.type == "SIGNAL")
            cut = int(signal.location.end)
            cysteines = [str(i) for i, aa in enumerate(record.seq, 1) if aa == "C"]
            print(f"{gene} predicted mature N-terminus: {record.seq[cut]}{cut+1}. "
                  f"Precursor cysteines: {', '.join(cysteines) or 'none'}.")
        else:
            spans = sum(f.type == "TRANSMEM" for f in record.features)
            print(f"{gene} has {spans} annotated transmembrane helices.")


if __name__ == "__main__":
    main()
