# KT2440 uL16 and its bacterial orthologs

KT2440 Q88QM8 and PAO1 Q9HWE2 share 130 identities across 137 aligned residue pairs (sequence lengths 137 and 137).

KT2440 Q88QM8 and E. coli K-12 P0ADY7 share 108 identities across 136 aligned residue pairs (sequence lengths 137 and 136).

The closest modeled heavy atoms of PAO1 uL16 (LA) and 23S rRNA (Y) in 7UNU are 2.2 Å apart.

The closest modeled heavy atoms of PAO1 uL16 (LA) and P-site initiator tRNA (V) in 7UNU are 6.1 Å apart.

The 23S RNA approaches uL16 directly in this model. The distance to P-site initiator tRNA is specific to this initiation state. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

To reproduce, download [7UNU.cif.gz](https://files.rcsb.org/download/7UNU.cif.gz) and the [P0ADY7 Swiss-Prot record](https://rest.uniprot.org/uniprotkb/P0ADY7.txt). Run the following from this directory with Biopython and SciPy installed.

```sh
python check_structure.py 7UNU.cif.gz P0ADY7.txt
```

Alignments are global with BLOSUM62, a gap-opening score of −10 and a gap-extension score of −0.5. Distances use the deposited heavy atoms and label chain IDs.
