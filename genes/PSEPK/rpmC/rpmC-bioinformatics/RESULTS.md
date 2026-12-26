# uL29 contacts in two bacterial ribosome structures

KT2440 Q88QM7 and PAO1 Q9HWE3 share 61 identities across 63 aligned residue pairs (sequence lengths 64 and 63).

In 7UNU, the closest modeled heavy atoms of uL29 (XA) and 23S Ribosomal RNA (Y) are 2.3 Å apart.

In 7UNU, the closest modeled heavy atoms of uL29 (XA) and 50S ribosomal protein L23 (SA) are 3.5 Å apart.

KT2440 Q88QM7 and E. coli K-12 P0A7M6 share 45 identities across 63 aligned residue pairs (sequence lengths 64 and 63).

In 5GAF, the closest modeled heavy atoms of uL29 (BA) and Signal recognition particle protein (IA) are 2.3 Å apart.

Of 12 modeled uL29 residue positions within 5.0 Å of Ffh in 5GAF, 8 align to identical residues in KT2440.

The PAO1 structure is an initiation particle. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The E. coli complex contains an SRP-bound ribosome carrying a defined nascent chain. “Here we present snapshots of key co-translational-targeting complexes solved by cryo-electron microscopy at near-atomic resolution, establishing the molecular contacts between the Escherichia coli translating ribosome, the signal recognition particle and the translocon.” “To obtain high-resolution structures of co-translational-targeting complexes using cryo-electron microscopy, we utilized a well-characterized system to produce SecM-stalled RNC39 bearing a modified SS of the PhoA protein, which contains nine leucines and one alanine (1A9L)404142 (Methods).” “The interaction areas of the NG domain with the RNC approach the mean resolution of the complex (4.3 Å) and are established through NG loops 1 and 2, which clamp the N-terminal helix of uL29 and contact the C-terminal tail of uL23 (Fig. 2d–e).” [PMID 26804923](https://pubmed.ncbi.nlm.nih.gov/26804923/)

The distance comparison uses the modeled heavy atoms. The 5 Å cutoff describes interface conservation at the resolution of the 5GAF model. Sequence alignments use global BLOSUM62 with gap opening −10 and extension −0.5. Download [7UNU](https://files.rcsb.org/download/7UNU.cif.gz), [5GAF](https://files.rcsb.org/download/5GAF.cif.gz) and the [E. coli reference sequence](https://rest.uniprot.org/uniprotkb/P0A7M6.txt), then run this command from this directory with Biopython and SciPy.

```sh
python check_structure.py 7UNU.cif.gz 5GAF.cif.gz P0A7M6.txt
```
