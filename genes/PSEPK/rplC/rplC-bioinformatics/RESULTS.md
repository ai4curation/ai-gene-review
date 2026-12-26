# KT2440 uL3, its orthologs and 23S RNA

The target is the reviewed Q88QN5 sequence (entry 116, sequence version 2). UniProt flags an erroneous initiation in the older genome translation AAN66084.1. [KT2440 record](../rplC-uniprot.txt)

KT2440 uL3 and PAO1 Q9HWD5 (7UNU chain BA) share 190 identities over 211 aligned residue pairs (sequence lengths 211 and 211). KT2440 uL3 and E. coli K-12 P60438 share 155 identities over 208 aligned residue pairs (sequence lengths 211 and 209).

In the PAO1 model, the closest uL3 and 23S rRNA heavy atoms are PRO143 O (chain BA) and U2498 O2' (chain Y), 2.2 Å apart. The distance describes the deposited coordinates. Leffers et al. measured binding to isolated E. coli domain VI. “Protein L3 bound to the isolated domain and its binding site was located at a long-range double helix containing a large internal loop.” [PAO1 model and sequence](https://www.rcsb.org/structure/7UNU) · [E. coli binding experiment, PMID 2465415](https://pubmed.ncbi.nlm.nih.gov/2465415/)

Run `python check_structure.py 7UNU.cif.gz P60438.txt` in this directory. The script reads mmCIF label-chain IDs, aligns both homologs against the KT2440 sequence with BLOSUM62, and checks all modeled heavy-atom pairs between uL3 and 23S RNA by nearest-neighbor search. [Coordinates](https://files.rcsb.org/download/7UNU.cif.gz) · [E. coli Swiss-Prot entry, sequence version 1](https://rest.uniprot.org/uniprotkb/P60438.txt)

Weimer et al. Table S1 (Additional file 3, worksheet Add. File_2_Tab1, row 56) lists “rplC”, “PP_0454”, “Q88QN5” and “50S ribosomal protein L3”. The TSV reproduces columns A–D and G–I, including all three control intensities. This establishes native protein detection. [PMID 39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) · [Workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) · [Extract](Weimer-Table-S1.tsv)
