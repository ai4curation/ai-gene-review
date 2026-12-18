# Comparison of Iowa II Q5CSN9 with budding yeast Fur1

The Q5CSN9–Fur1 alignment contains 94 identities among 216 residue pairs and covers all 216 residues of yeast Fur1. The Iowa II protein is 237 residues long. Identity is 43.5% across residue pairs. These results support homology to the experimentally characterized standalone uracil phosphoribosyltransferase. The activity of Iowa II Q5CSN9 remains inferred. [Yeast Fur1 enzymology](https://pubmed.ncbi.nlm.nih.gov/2189783/)

Run `python compare_fur1.py` from this directory in the repository environment. The script reads the tracked Q5CSN9 and P18562 UniProt records and takes the first optimal global alignment from Biopython's PairwiseAligner, using BLOSUM62 with gap opening −10 and extension −0.5. Both coverage and identity count columns with a residue in each protein. [Comparison script](compare_fur1.py)
