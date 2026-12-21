"""Compare the KT2440 transporter with E. coli GlnHP and the native fitness screen."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1


def read_input(url, filename, cache):
    if cache and (cache / filename).is_file():
        return (cache / filename).read_text()
    with urlopen(url, timeout=40) as response:
        return response.read().decode()


def sequence(accession, cache):
    fasta = read_input(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", f"{accession}.fa", cache)
    header, *lines = fasta.splitlines()
    if header.split("|")[1] != accession:
        raise ValueError(f"Unexpected FASTA record for {accession}")
    return "".join(lines)


def binding_contacts(pdb, alignment, target, reference):
    record = next(line.split() for line in pdb.splitlines() if line.startswith("DBREF"))
    assert record[1:8] == ["1WDN", "A", "1", "226", "UNP", "P10344", "GLNH_ECOLI"]
    offset = int(record[8]) - int(record[3])
    chain = PDBParser(QUIET=True).get_structure("1WDN", StringIO(pdb))[0]["A"]
    ligand = next(r for r in chain if r.id[0] != " " and r.resname == "GLN")
    mapping = {j: i for i, j in alignment.indices.T if i >= 0 and j >= 0}
    for residue in chain:
        if residue.id[0] != " ":
            continue
        near = any(a - b <= 4.0 for a in residue for b in ligand if a.element != "H" and b.element != "H")
        if near:
            pos = residue.id[1] + offset - 1
            assert seq1(residue.resname) == reference[pos]
            hit = mapping.get(pos)
            native = "-" if hit is None else f"{target[hit]}{hit + 1}"
            print(f"| {reference[pos]}{residue.id[1]} | {native} |")


def main(raw_data, cache):
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for native, donor in [("Q88D06", "P0AEQ6"), ("Q88D05", "P0AEQ3")]:
        target, reference = sequence(native, cache), sequence(donor, cache)
        for accession, seq in [(native, target), (donor, reference)]:
            print(accession, len(seq), sha256(seq.encode()).hexdigest())
        alignment = aligner.align(target, reference)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(f"{native} vs {donor}: {counts.identities}/{paired} identical aligned pairs "
              f"({100 * counts.identities / paired:.1f}%).")
        if native == "Q88D05":
            pdb = read_input("https://files.rcsb.org/download/1WDN.pdb", "1WDN.pdb", cache)
            binding_contacts(pdb, alignment, target, reference)
    genes = ["PP_5024", "PP_5023", "PP_5022", "PP_1071"]
    with (raw_data / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in genes}
    with (raw_data / "updated_sample_table.csv").open(newline="") as stream:
        conditions = {"L-Glutamine (N)", "L-Asparagine (N)", "L-Aspartate (N)"}
        samples = [(r["expDesc"], r["expName"]) for r in csv.DictReader(stream)
                   if r["setName"] == "Putida_ML5_set27" and r["expDesc"] in conditions]
    for condition in sorted(conditions):
        experiments = sorted(s for c, s in samples if c == condition)
        if len(experiments) != 2:
            raise ValueError(f"Expected two matched samples for {condition}")
        for sample in experiments:
            values = [f"{float(scores[g][sample]):.3f}" for g in genes]
            print("| " + " | ".join([condition, sample, *values]) + " |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_data", type=Path, help="Published putida-code/data/raw_data directory")
    parser.add_argument("--cache", type=Path, help="Optional local directory with FASTA files and 1WDN.pdb")
    args = parser.parse_args()
    main(args.raw_data, args.cache)
