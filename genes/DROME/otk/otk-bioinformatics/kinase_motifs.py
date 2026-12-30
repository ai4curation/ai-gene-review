"""Compare catalytic-motif residues of Drosophila Off-track (Q6AWJ9) with human PTK7 (Q13308).

Reproducible: reads the otk sequence from the gene folder's UniProt flat file and the PTK7
sequence from UniProt REST (or a local FASTA given as argv[1]), aligns the two kinase(-homology)
domains globally (BLOSUM62, gap open -10, extend -0.5) and reports, for each PTK7 position named
in Sheetz et al. 2020 (PMID:32619402) and for the canonical kinase motifs, the aligned otk residue.
Nothing is hard-coded except the PTK7 positions taken from that paper and the motif names.

Usage: uv run python kinase_motifs.py [ptk7.fasta]
"""
import sys
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
UNIPROT = HERE.parent / "otk-uniprot.txt"


def read_flatfile_seq(path):
    text = path.read_text()
    block = text.split("\nSQ ")[1].split("\n", 1)[1]
    return "".join(block.replace("//", "").split())


def read_fasta(text):
    return "".join(l.strip() for l in text.splitlines() if not l.startswith(">"))


otk = read_flatfile_seq(UNIPROT)
if len(sys.argv) > 1:
    ptk7 = read_fasta(Path(sys.argv[1]).read_text())
else:
    with urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/Q13308.fasta") as fh:
        ptk7 = read_fasta(fh.read().decode())

# Kinase(-homology) domain bounds: otk from its UniProt FT DOMAIN line (692..1028);
# PTK7 domain region taken generously (780..1060) so the alignment is not truncated.
OTK_START, OTK_END = 692, 1028
P_START, P_END = 780, 1060
a = otk[OTK_START - 1:OTK_END]
b = ptk7[P_START - 1:P_END]

aligner = Align.PairwiseAligner()
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
aligner.mode = "global"
aln = aligner.align(a, b)[0]

# map PTK7 position -> otk position
p2o = {}
for (os_, oe), (ps, pe) in zip(*aln.aligned):
    for i in range(oe - os_):
        p2o[P_START + ps + i] = OTK_START + os_ + i

ident = sum(1 for (os_, oe), (ps, pe) in zip(*aln.aligned) for i in range(oe - os_) if a[os_ + i] == b[ps + i])
cols = sum(oe - os_ for (os_, oe), _ in zip(*aln.aligned))
print(f"otk kinase-homology domain {OTK_START}-{OTK_END} vs PTK7 {P_START}-{P_END}: "
      f"{ident}/{cols} identical aligned columns ({ident / cols:.0%})")

# PTK7 positions named in Sheetz et al. 2020 (PMID:32619402): K830 (VAIK beta3 lysine),
# E846 (alphaC glutamate), Y877 (hinge tyrosine occluding the adenine pocket).
# The ALG motif (altered DFG) and HRD catalytic loop are located by sequence search in PTK7.
sites = {"beta3 lysine (VAIK; PTK7 K830)": 830, "alphaC glutamate (PTK7 E846)": 846,
         "hinge tyrosine occluding adenine site (PTK7 Y877)": 877}
# The altered DFG motif ("ALG" in PTK7, per the paper) and the catalytic loop are located in
# PTK7 by regular expression (PTK7's catalytic loop reads HKD, not HRD), then mapped to otk.
import re
m_alg = re.search(r"KVS(ALG)", ptk7)
alg = m_alg.start(1) + 1
m_cl = re.search(r"H[KR]D(L..RN)", ptk7)
cl = m_cl.start() + 1
m_gl = re.search(r"G...FG", ptk7[P_START - 1:])
gl = P_START + m_gl.start()
sites["glycine-rich loop first Gly (PTK7 GKSEFG, G%d)" % gl] = gl
sites["catalytic-loop His (HxD, PTK7 H%d)" % cl] = cl
sites["catalytic-loop position 2 (PTK7 %s%d)" % (ptk7[cl], cl + 1)] = cl + 1
sites["catalytic-loop Asp (HxD, PTK7 D%d)" % (cl + 2)] = cl + 2
sites["catalytic-loop Asn (HxDxxxxN, PTK7 N%d)" % (cl + 7)] = cl + 7
for k, nm in enumerate(["DFG-Asp position (PTK7 A%d of ALG)", "DFG-Phe position (PTK7 L%d of ALG)",
                        "DFG-Gly position (PTK7 G%d of ALG)"]):
    sites[nm % (alg + k)] = alg + k

print(f"{'site':60s} PTK7  otk")
for name, ppos in sites.items():
    opos = p2o.get(ppos)
    ores = f"{otk[opos - 1]}{opos}" if opos else "gap"
    print(f"{name:60s} {ptk7[ppos - 1]}{ppos}  {ores}")

print()
print(aln)


# --- Second reference: an active receptor tyrosine kinase, human insulin receptor (P06213). ---
# Catalytic residues in UniProt P06213 numbering (= the Hubbard et al. mature numbering + 27):
# beta3 Lys K1057 (K1030), alphaC Glu E1074 (E1047), catalytic-loop Asp D1159 (D1132),
# catalytic-loop Asn N1164 (N1137), DFG Asp D1177 (D1150), DFG Phe F1178, DFG Gly G1179.
if len(sys.argv) > 2:
    insr = read_fasta(Path(sys.argv[2]).read_text())
else:
    with urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/P06213.fasta") as fh:
        insr = read_fasta(fh.read().decode())
I_START, I_END = 1010, 1300
aln2 = aligner.align(a, insr[I_START - 1:I_END])[0]
i2o = {}
for (os_, oe), (ps, pe) in zip(*aln2.aligned):
    for i in range(oe - os_):
        i2o[I_START + ps + i] = OTK_START + os_ + i
print()
print("Human insulin receptor (P06213) catalytic residues and the aligned otk residue:")
for name, ipos in [("beta3 lysine", 1057), ("alphaC glutamate", 1074), ("catalytic-loop Asp (HRD)", 1159),
                   ("catalytic-loop Asn", 1164), ("DFG Asp", 1177), ("DFG Phe", 1178), ("DFG Gly", 1179)]:
    opos = i2o.get(ipos)
    ores = f"{otk[opos - 1]}{opos}" if opos else "gap"
    print(f"{name:40s} {insr[ipos - 1]}{ipos}  {ores}")
