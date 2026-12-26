"""Compare the three KT2440 Ehu-like proteins to the characterized S. meliloti system."""
from hashlib import sha256
from urllib.request import urlopen
from io import StringIO
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

from Bio import Align
from Bio.Align import substitution_matrices


def sequence(accession):
    with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", timeout=40) as src:
        lines = src.read().decode().splitlines()
    if not lines[0].startswith(">"):
        raise ValueError(accession)
    return "".join(lines[1:])


def compare_pocket(structure_id, ligand_id, alignment, native, donor):
    with urlopen(f"https://files.rcsb.org/download/{structure_id}.pdb", timeout=40) as src:
        raw = src.read().decode()
    # DBREF maps chain A residues 1..256 to Q92WC8 residues 28..283.
    dbref = next(line.split() for line in raw.splitlines() if line.startswith("DBREF"))
    assert dbref[2:8] == ["A", "1", "256", "UNP", "Q92WC8", "Q92WC8_RHIME"]
    offset = int(dbref[8]) - int(dbref[3])
    chain = PDBParser(QUIET=True).get_structure(structure_id, StringIO(raw))[0]["A"]
    ligand = next(res for res in chain if res.resname == ligand_id)
    native_by_donor = {j: i for i, j in alignment.indices.T if i >= 0 and j >= 0}
    mapped = []
    for res in chain:
        if res.id[0] != " " or res.id[1] <= 0:
            continue
        if not any(a - b <= 4.0 for a in res for b in ligand if a.element != "H" and b.element != "H"):
            continue
        j = res.id[1] + offset - 1
        assert seq1(res.resname) == donor[j]
        i = native_by_donor.get(j)
        mapped.append((donor[j], native[i] if i is not None else "-", j + 1))
    same = sum(a == b for a, b, _ in mapped)
    print(f"{structure_id} {ligand_id}: {same} of {len(mapped)} donor contact residues identical in PP_4428.")
    print("  " + ", ".join(f"{a}{pos}/{b}" for a, b, pos in mapped))


def main():
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    native = {"PP_4426": "Q88EM8", "PP_4427": "Q88EM7", "PP_4428": "Q88EM6"}
    donors = {"EhuD": "Q92WC6", "EhuC": "Q92WC7", "EhuB": "Q92WC8"}
    proteins = {acc: sequence(acc) for acc in [*native.values(), *donors.values()]}
    for acc, seq in proteins.items():
        print(acc, len(seq), sha256(seq.encode()).hexdigest())
    for gene, target in native.items():
        for name, donor in donors.items():
            if (name == "EhuB") != (gene == "PP_4428"):
                continue
            aln = aligner.align(proteins[target], proteins[donor])[0]
            counts = aln.counts()
            print(f"{gene} ({target}) vs {name} ({donor}): {counts.identities} identical "
                  f"of {counts.identities + counts.mismatches} aligned residue pairs, score {aln.score:.1f}.")

            if gene == "PP_4426" and name == "EhuD":
                # The EhuD sequence contains one EAA motif in the type-1 permease domain.
                donor_seq = proteins[donor]
                assert donor_seq.count("EAA") == 1
                start = donor_seq.index("EAA")
                target_indices = [i for i, j in aln.indices.T if start <= j < start + 3]
                assert len(target_indices) == 3 and min(target_indices) >= 0
                assert target_indices == list(range(target_indices[0], target_indices[0] + 3))
                first = target_indices[0]
                print(f"EhuD {start + 1}–{start + 3} {donor_seq[start:start + 3]} aligns to "
                      f"PP_4426 {first + 1}–{first + 3} {proteins[target][first:first + 3]}.")

    receptor = aligner.align(proteins["Q88EM6"], proteins["Q92WC8"])[0]
    for pdb, ligand in [("2Q88", "4CS"), ("2Q89", "6CS")]:
        compare_pocket(pdb, ligand, receptor, proteins["Q88EM6"], proteins["Q92WC8"])


if __name__ == "__main__":
    main()
