"""Map MassIVE peptide matches and the published RT-PCR primer pair."""
import csv
import re
from pathlib import Path

from Bio import SeqIO
from Bio.Seq import Seq

folder = Path(__file__).resolve().parent
human = SeqIO.read(folder.parent / "FAM157C-uniprot.txt", "swiss")
comparators = list(SeqIO.parse(folder / "comparison-proteins.fa", "fasta"))
with (folder / "massive.tsv").open() as stream:
    print("PSM\tpeptide\tP0CG43 first exact match (1-based)\tother exact matches")
    for row in csv.DictReader(stream, delimiter="\t"):
        peptide = re.sub(r"[^A-Z]", "", row["sequence"])
        position = str(human.seq).index(peptide) + 1
        others = [rec.id for rec in comparators if peptide in rec.seq]
        print(row["psmid"], peptide, position, ",".join(others), sep="\t")

# Table 2, PMID:36607351, FAM157C qRT-PCR primers (independent of the shRNA).
transcript = SeqIO.read(folder / "NR_126161.1.fa", "fasta")
forward = "AAGACGGAGCAGCACAGTCATTC"
reverse = Seq("TGTTCGGACAGTTACACGCCATG").reverse_complement()
start = transcript.seq.index(forward)
end = transcript.seq.index(reverse, start + len(forward)) + len(reverse)
print(f"{transcript.id} amplicon: {start + 1}-{end} ({end - start} nt)")
