# uS3 contacts in bacterial ribosomes

KT2440 uS3 and PAO1 Q9HWE1 share 218 identities across 228 aligned residue pairs (lengths 228 and 228).

In 7UNU the nearest modeled heavy atoms of uS3 (C) and 16S Ribosomal RNA (A) are SER154 OG and G1051 OP1, 2.6 Å apart.

In 7UNU the nearest modeled heavy atoms of uS3 (C) and mRNA (W) are ILE162 CD1 and G18 O2', 25.6 Å apart.

KT2440 uS3 and E. coli K-12 P0A7V3 share 167 identities across 228 aligned residue pairs (lengths 228 and 233).

In 6BY1 the nearest modeled heavy atoms of uS3 (NA) and Messenger RNA (KA) are LYS134 NZ and A32 OP1, 2.3 Å apart.

The PAO1 initiation complex resolves a close contact with 16S RNA. The mRNA atoms modeled in that state do not approach the outer uS3 surface. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The E. coli elongation complex resolves the mRNA extending to uS3. “The structure presented here was obtained using wild-type E. coli 70S ribosomes in complex with a hairpin-containing mRNA.” “Here, we present a crystal structure of the Escherichia coli ribosome in which single-stranded mRNA is observed beyond the tunnel entrance, interacting in an extended conformation with a positively charged patch on ribosomal protein uS3 immediately outside the entrance.” [PMID 30552154](https://pubmed.ncbi.nlm.nih.gov/30552154/)

Chain identifiers and residue numbers above are mmCIF label identifiers. Distances use the closest modeled heavy atoms. The global protein alignments use BLOSUM62 with gap open −10 and extension −0.5. The coordinate script checks the deposited accessions and verifies that the E. coli construct sequence occurs in the full reference and compares KT2440 with the full K-12 reference. Run from this directory with Biopython and SciPy.

```sh
curl -fsSLO https://files.rcsb.org/download/7UNU.cif.gz
curl -fsSLO https://files.rcsb.org/download/6BY1.cif.gz
curl -fsSLO https://rest.uniprot.org/uniprotkb/P0A7V3.txt
python check_structure.py 7UNU.cif.gz 6BY1.cif.gz P0A7V3.txt
```
