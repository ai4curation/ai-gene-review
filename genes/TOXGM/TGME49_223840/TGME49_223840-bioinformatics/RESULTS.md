# ME49 ACL and the PTHR23118 catalytic site

The archived human ACLY and ME49 ACL sequences were aligned globally with BLOSUM62, gap opening −11 and extension −1. The positions are one-based in the canonical UniProt sequences. The family review defines the six reference positions. The comparison tests sequence conservation. It does not measure turnover.

Run `python compare_sites.py` from this directory. The two input records and the family site definition are versioned in this repository.

    P53396.3	S8GEP4.1
    E599	E774
    H760	H935
    H900	H1075
    H975	H1150
    D1026	D1201
    R1065	R1240

## RH and ME49 ACL

RH A7LNF0 and ME49 S8GEP4 have 1275 identical residues in a global alignment of 1281 columns with 0 gaps. The RH sequence derives from mRNA EU038296 (ABS84822.1). The study tagged endogenous ACL in an RH-derived Ku80ko line. Its supplement and Figure 3 do not give the sequence of the expressed ACL-3Ty protein. The RH reference identifies the corresponding donor protein for a sequence-based transfer to ME49. [RH UniProt entry 70](https://rest.uniprot.org/unisave/A7LNF0?format=txt&versions=70)
