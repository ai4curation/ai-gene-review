# Which PK1-R sequence supports the activity assignment?

Lajevardi and Paluzzi identify EAT35008.1 as the partial reference for the PK1-R coding sequence they amplified. This matters because the current reference-proteome entry A0A903UT81 is considerably longer. The comparison used the protein version specified by the authors. [Primary study, receptor expression constructs](https://doi.org/10.3389/fphys.2020.00490) · [GenPept EAT35008.1](https://www.ncbi.nlm.nih.gov/protein/EAT35008.1)

The 374-residue EAT35008.1 and the 682-residue A0A903UT81 are identical through residue 371, including all seven predicted transmembrane helices of A0A903UT81. The helices span residues 68–96, 108–126, 146–168, 189–209, 238–257, 293–313 and 333–358 (1-based, inclusive). UniParc UPI0000DAB4C4 independently records EAT35008.1 and RefSeq XP_001662936.1 as the same protein sequence. [UniParc sequence and cross-references](https://www.uniprot.org/uniparc/UPI0000DAB4C4) · [A0A903UT81](https://www.uniprot.org/uniprotkb/A0A903UT81/entry)

The shared receptor domain and the functional assay at AAEL012796 support transfer of pyrokinin receptor activity to A0A903UT81. The sequences diverge after residue 371. The published activity measurement therefore remains attached to the receptor construct, and its numerical potency cannot be assigned to the 682-residue product.

Run `python genes/AEDAE/PK1-R/PK1-R-bioinformatics/compare_receptor.py` from the repository environment to repeat the comparison. It reads the committed UniProt flat file, retrieves the versioned historical record, and checks its sequence against the archived RefSeq cross-reference.
