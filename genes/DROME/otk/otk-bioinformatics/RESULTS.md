# otk kinase-homology domain: catalytic-motif comparison

Question: does the cytoplasmic kinase-homology domain of Drosophila Off-track (UniProtKB:Q6AWJ9,
residues 692-1028 per the UniProt DOMAIN feature) retain the residues an active protein kinase needs,
or does it carry the substitutions seen in its vertebrate ortholog PTK7, a structurally characterised
pseudokinase (PMID:32619402)?

Method: `kinase_motifs.py` reads the otk sequence from `../otk-uniprot.txt`, aligns the domain
globally (Biopython PairwiseAligner, BLOSUM62, gap open -10, extend -0.5) with human PTK7
(UniProtKB:Q13308, residues 780-1060) and with human insulin receptor (UniProtKB:P06213, residues
1010-1300), and prints the otk residue aligned to each named catalytic position. Reference
sequences are fetched from UniProt REST, or read from local FASTA files given as arguments. The
raw output is in `kinase_motifs_output.txt`. Every otk residue below was also checked against the
UniProt sequence with `ai-gene-review sequence-read residues` (`sequence-read/residue-checks.md`).

Results (otk vs PTK7, 45% identity over 264 aligned columns):

| Site | Insulin receptor (active RTK) | PTK7 (pseudokinase) | otk |
|---|---|---|---|
| beta3 lysine (VAIK) | K1057 | K830 | K786 (retained) |
| alphaC glutamate | E1074 | E846 | Q803 (substituted) |
| hinge residue two after the gatekeeper | (L) | Y877, occludes the adenine pocket | Y834 (as in PTK7) |
| catalytic-loop Asp (HRD) | D1159 | D930 | D892 (retained) |
| catalytic-loop Asn | N1164 | N935 | N897 (retained) |
| DFG motif Asp-Phe-Gly | D1177-F1178-G1179 | A948-L949-G950 (ALG) | Y910-P911-A912 (YPA) |

Interpretation: otk keeps the beta3 lysine and the catalytic-loop Asp and Asn, but has lost the
Mg2+-coordinating DFG aspartate (Tyr910) and the alphaC glutamate that forms the salt bridge with
the beta3 lysine (Gln803), and it carries the hinge tyrosine (Tyr834) that in PTK7 projects into the
adenine-binding site and blocks ATP binding (PMID:32619402). The DFG and alphaC substitutions are
each individually associated with loss of catalytic activity in protein kinases. The domain is
therefore most likely a pseudokinase like PTK7. This is a sequence-level inference; no kinase assay
with a catalytically dead otk control, and no nucleotide-binding measurement on otk, has been
reported.
