# PAO1 bL36 in the 70S initiation complex

KT2440 P61113 and PAO1 Q9HWF6 share 36 identities across 38 aligned positions (lengths 38 and 38).

The PAO1 and KT2440 sequences conserve the candidate ligands Cys11, Cys14, Cys27 and His33.

PAO1 bL36 C11 ligand atom to the same modeled Zn: 2.3 Å.

PAO1 bL36 C14 ligand atom to the same modeled Zn: 2.3 Å.

PAO1 bL36 C27 ligand atom to the same modeled Zn: 2.3 Å.

PAO1 bL36 H33 ligand atom to the same modeled Zn: 2.1 Å.

The nearest modeled zinc ion is 2.1 Å from a PAO1 bL36 heavy atom.

In 7UNU the closest modeled heavy atoms of PAO1 bL36 and 23S Ribosomal RNA (chain Y) are 2.4 Å apart. Of 25 bL36 positions within 5 Å, 24 are identical in KT2440.

Chain EB is PAO1 RpmJ1 (Q9HWF6). “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script aligns the whole KT2440 and PAO1 sequences with BLOSUM62 (gap opening −10, extension −0.5), measures modeled heavy-atom contacts within 5 Å of 23S RNA, and measures distances from the cysteine sulfur and histidine ND1 atoms to the nearest modeled zinc ion. Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
