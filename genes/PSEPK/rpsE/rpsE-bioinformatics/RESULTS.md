# RNA and protein contacts of PAO1 uS5

KT2440 Q88QL8 and PAO1 Q9HWF2 share 155 identities across 166 aligned positions (lengths 166 and 166).

In 7UNU the closest modeled heavy atoms of PAO1 uS5 and 16S Ribosomal RNA (chain A) are 2.4 Å apart. Of 49 uS5 positions within 5 Å, 48 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS5 and 30S ribosomal protein S4 (chain D) are 3.1 Å apart. Of 9 uS5 positions within 5 Å, 9 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS5 and 30S ribosomal protein S8 (chain H) are 2.4 Å apart. Of 14 uS5 positions within 5 Å, 10 are identical in KT2440.

The PAO1 initiation complex provides the structural comparison. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The coordinate file used here is PDB 7UNU structure-model revision 2.1 (2026-09-23), first released 2022-06-22. Its gzip SHA-256 is `430e933bbef416470d48aefbc2d9f58f81818e847636996ea10d43900187c7eb`. Chain E is Q9HWF2. Distances are between modeled heavy atoms. Interface conservation uses a global BLOSUM62 alignment, a gap-open score of −10 and a gap-extension score of −0.5. Run the script with Biopython, SciPy and the [PDB 7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
