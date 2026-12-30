"""Map the crystallized chain and the PTHR21139 yeast reference sites to Iowa II."""
from pathlib import Path
import json
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices
from Bio import SeqIO

directory = Path(__file__).resolve().parent
genes = directory.parents[2]
target = str(SeqIO.read(directory.parent / "cgd1_3040-uniprot.txt", "swiss").seq)
anchor = str(SeqIO.read(genes / "yeast/TPI1/TPI1-uniprot.txt", "swiss").seq)
url = "https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/3krs"
with urlopen(url, timeout=30) as response:
    entities = json.load(response)["3krs"]
protein, = [entry for entry in entities if entry["molecule_type"] == "polypeptide(L)"]
chain = protein["sequence"]
assert chain.endswith(target)
print(f"3KRS chains {', '.join(protein['in_chains'])} have {len(chain)} deposited residues, "
      f"including {len(chain) - len(target)} N-terminal vector residues. "
      f"All {len(target)} Iowa II residues match.")

aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
columns = aligner.align(anchor, target)[0].indices
for position in (10, 12, 95, 165, 230, 233):
    index, = (columns[0] == position - 1).nonzero()[0]
    mapped = columns[1, index]
    assert mapped >= 0
    print(f"Yeast P00942 {anchor[position-1]}{position} aligns to Iowa II Q5CSE7 {target[mapped]}{mapped+1}.")
