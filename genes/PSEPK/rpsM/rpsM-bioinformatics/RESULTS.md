# RNA and uL5 contacts of PAO1 uS13

KT2440 Q88QL3 and PAO1 Q9HWF7 share 108 identities across 118 aligned positions (lengths 118 and 118).

In 7UNU the closest modeled heavy atoms of PAO1 uS13 and 16S Ribosomal RNA (chain A) are 2.3 Å apart. Of 47 uS13 positions within 5 Å, 45 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS13 and 23S Ribosomal RNA (chain Y) are 2.7 Å apart. Of 4 uS13 positions within 5 Å, 3 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS13 and P-site initiator tRNA (chain V) are 3.2 Å apart. Of 1 uS13 positions within 5 Å, 1 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS13 and 50S ribosomal protein L5 (chain DA) are 3.3 Å apart. Of 4 uS13 positions within 5 Å, 4 are identical in KT2440.

Chain M models 114 of 118 uS13 positions (label_seq_id 5 through 118). Positions without heavy-atom coordinates: 1, 2, 3, 4. The entire PAO1 C-terminal segment corresponding to KT2440 residues 92–118 has coordinates. The single position within 5 Å of P-site tRNA describes this initiation complex.

Chain M is PAO1 uS13 (Q9HWF7). “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script compares positions in a global BLOSUM62 alignment (gap opening −10, extension −0.5) and measures minimum modeled heavy-atom distances. Chains A, Y, V and DA identify 16S RNA, 23S RNA, P-site initiator tRNA and uL5. The measurements apply to this initiation state. Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
