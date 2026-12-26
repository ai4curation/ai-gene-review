"""Check 7UNU chain J, the E. coli NusB interface, and BoxA in KT2440 rRNA leaders."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("structure", type=Path, help="7UNU.cif.gz")
parser.add_argument("ecoli", type=Path, help="P0A7R5 entry version 174 in Swiss-Prot format")
parser.add_argument("genome", type=Path, help="GCF_000007565.2 genomic FASTA, gzipped")
parser.add_argument("features", type=Path, help="GCF_000007565.2 genomic GFF, gzipped")
args = parser.parse_args()

target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsJ-uniprot.txt", "swiss")
donor = SeqIO.read(args.ecoli, "swiss")
assert target.id == "Q88QN6" and donor.id == "P0A7R5"
with gzip.open(args.structure, "rt") as stream:
    cif = MMCIF2Dict(stream)
assert cif["_entry.id"] == ["7UNU"]
entities = dict(zip(cif["_struct_asym.id"], cif["_struct_asym.entity_id"]))
descriptions = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
sequences = dict(zip(cif["_entity_poly.entity_id"], cif["_entity_poly.pdbx_seq_one_letter_code_can"]))
assert descriptions[entities["J"]] == "30S ribosomal protein S10"
pa = sequences[entities["J"]].replace("\n", "")
aligner = Align.PairwiseAligner(mode="global")
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
# Align to the coordinate system of the experimentally tested S10.
coordinates = {}
for label, sequence in [("KT2440", str(target.seq)), ("PAO1", pa)]:
    alignment = aligner.align(str(donor.seq), sequence)[0]
    rows = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    coordinates[label] = {i + 1: (j + 1, sequence[j]) for i, j in rows}
    matches = sum(donor.seq[i] == sequence[j] for i, j in rows)
    print(f"E. coli P0A7R5 and {label} uS10 share {matches} identities over {len(rows)} aligned residue pairs.")
print("E. coli\tKT2440\tPAO1")
for site in [15, 37, 39, 40, 41, 43, 44, 70, 72]:
    kt_pos, kt_res = coordinates["KT2440"][site]
    pa_pos, pa_res = coordinates["PAO1"][site]
    print(f"{donor.seq[site-1]}{site}\t{kt_res}{kt_pos}\t{pa_res}{pa_pos}")

with gzip.open(args.genome, "rt") as stream:
    chromosome = SeqIO.read(stream, "fasta")
assert chromosome.id == "NC_002947.4"
# Table 3, PMID:18757535. Coordinates use the strand of each rRNA.
box_a = "GCTCTTTAACAA"
window_size = 250
print("16S left\t16S right\tstrand\tBoxA left\tBoxA right\t5' offset from 16S start")
with gzip.open(args.features, "rt") as stream:
    for line in stream:
        fields = line.rstrip().split("\t")
        if len(fields) != 9 or fields[2] != "rRNA" or "product=16S ribosomal RNA" not in fields[8]:
            continue
        assert fields[0] == chromosome.id
        start, end = map(int, fields[3:5])
        strand = fields[6]
        if strand == "+":
            upstream = chromosome.seq[start - 1 - window_size:start - 1]
        else:
            assert strand == "-"
            upstream = chromosome.seq[end:end + window_size].reverse_complement()
        offsets = [i for i in range(len(upstream) - len(box_a) + 1) if upstream[i:i+len(box_a)] == box_a]
        if not offsets:
            print(f"{start}\t{end}\t{strand}\t.\t.\t.")
        for offset in offsets:
            left = start - window_size + offset if strand == "+" else end + window_size - offset - len(box_a) + 1
            print(f"{start}\t{end}\t{strand}\t{left}\t{left+len(box_a)-1}\t{offset-window_size}")
