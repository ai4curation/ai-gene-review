# uL2 at the intersubunit interface

KT2440 uL2 and PAO1 Q9HWD8 (7UNU chain AA) share 250 identities over 273 aligned residue pairs (sequence lengths 274 and 273).

KT2440 uL2 and E. coli K-12 P60422 share 210 identities over 272 aligned residue pairs (sequence lengths 274 and 273).

In the PAO1 model, the closest uL2 and 23S rRNA heavy atoms are ARG221 NH1 (chain AA) and A1776 OP2 (chain Y), 2.3 Å apart.

In the PAO1 model, the closest uL2 and 16S rRNA heavy atoms are ARG175 NH2 (chain AA) and G707 OP1 (chain A), 3.2 Å apart.

The distances are model coordinates from PAO1 at initiation. They do not resolve affinity or occupancy in KT2440. The RNA partner on the opposite subunit is present only in the joined particle measured here. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The analysis uses global BLOSUM62 alignments (gap open −10, extension −0.5) and a nearest-neighbor search over non-hydrogen atoms using mmCIF label identifiers. With Biopython and SciPy installed, run the following from this directory.

```sh
curl -fsSLO https://files.rcsb.org/download/7UNU.cif.gz
curl -fsSL https://rest.uniprot.org/uniprotkb/P60422.txt -o P60422.txt
python check_structure.py 7UNU.cif.gz P60422.txt
```
