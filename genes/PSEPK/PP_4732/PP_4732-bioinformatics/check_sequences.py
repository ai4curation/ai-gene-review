"""Compare the two KT2440 start annotations and the assayed Caulobacter homolog."""
from pathlib import Path
from urllib.request import urlopen
from io import StringIO

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

folder = Path(__file__).resolve().parents[1]
target = SeqIO.read(folder / "PP_4732-uniprot.txt", "swiss").seq

def fasta(url):
    with urlopen(url, timeout=60) as response:
        return SeqIO.read(StringIO(response.read().decode()), "fasta").seq

refseq = fasta("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=WP_003249916.1&rettype=fasta&retmode=text")
homolog = fasta("https://rest.uniprot.org/uniprotkb/Q9A7I7.fasta")
print(f"Q88DT7 {len(target)} aa; RefSeq {len(refseq)} aa; identical suffix {target.endswith(refseq)}")
aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                               open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(target, homolog)[0]
pairs = [(i, j) for i, j in zip(*alignment.indices) if i >= 0 and j >= 0]
print(f"Identities {sum(target[i] == homolog[j] for i, j in pairs)}/{len(pairs)} paired residues")
for i, j in pairs:
    if j + 1 in (70, 115):
        print(f"Q9A7I7 {homolog[j]}{j + 1} aligns to Q88DT7 {target[i]}{i + 1}")
