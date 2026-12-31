# uS19 RNA and protein contacts

KT2440 uS19 and PAO1 Q9HWD9 (7UNU chain S) share 87 identities over 91 aligned residue pairs (sequence lengths 91 and 91).

KT2440 uS19 and E. coli K-12 P0A7U3 share 74 identities over 91 aligned residue pairs (sequence lengths 91 and 92).

In the PAO1 model, the closest uS19 and 16S rRNA heavy atoms are ARG37 NH2 (chain S) and G1214 OP1 (chain A), 2.5 Å apart.

In the PAO1 model, the closest uS19 and uS13 heavy atoms are GLU73 O (chain S) and TYR86 N (chain M), 3.0 Å apart.

In the PAO1 model, the closest uS19 and 23S rRNA heavy atoms are TYR80 O (chain S) and C877 N3 (chain Y), 9.8 Å apart.

In the unrotated E. coli 7K00 particle, the closest modeled uS19 and A-site tRNA heavy atoms are ALA85 O (chain S) and G42 OP1 (chain BB), 9.0 Å apart.

The protein and RNA chain names are mmCIF label asym IDs. Distances are nearest modeled heavy-atom distances and depend on both particle state and model completeness. The PAO1 structure contains an initiation complex. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The unrotated E. coli structure contains an A-site tRNA, but does not resolve the tail of uS19. “Using cryo-electron microscopy (cryo-EM), we determined the structure of the Escherichia coli 70S ribosome with a global resolution of 2.0 Å.” “However, the C-terminal tails of ribosomal proteins uS13 and uS19, which come from the 30S subunit head domain and are lysine-rich, are not visible in the map, suggesting they do not make specific contacts with the tRNA when the ribosome is in the unrotated state.” [PMID 32924932](https://pubmed.ncbi.nlm.nih.gov/32924932/)

The script uses global BLOSUM62 alignments, gap open −10 and extension −0.5. With Biopython and SciPy installed, run these commands from this directory.

```sh
curl -fsSLO https://files.rcsb.org/download/7UNU.cif.gz
curl -fsSLO https://files.rcsb.org/download/7K00.cif.gz
curl -fsSL https://rest.uniprot.org/uniprotkb/P0A7U3.txt -o P0A7U3.txt
python check_structure.py 7UNU.cif.gz P0A7U3.txt 7K00.cif.gz
```
