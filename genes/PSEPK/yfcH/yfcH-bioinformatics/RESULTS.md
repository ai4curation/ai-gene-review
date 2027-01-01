# YfcH cofactor-pocket comparison

Human SDR39U1 was expressed in Escherichia coli BL21(DE3) for structure 4B4O. SIFTS maps the recombinant chain to residues 1–291 of the displayed human sequence Q9NRG7 (UniProt isoform Q9NRG7-2). The depositor calls the construct isoform2. The SIFTS sequence includes the N-terminal phosphate contacts. NDP is present in chains A–H. [4B4O deposition](https://www.rcsb.org/structure/4B4O) · [SIFTS chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/4b4o)

All eight chains of 4B4O place Thr9, Ser31 and Arg32 within 3.5 Å of the adenosine 2′-phosphate of the modeled NADPH. In chain A the shortest side-chain contacts are Thr9 OG1–O3X at 2.55 Å, Ser31 OG–O3X at 2.55 Å and Arg32 NE–O1X at 2.79 Å. KT2440 YfcH and human SDR39U1 share 112 identical residues across 311 global alignment columns. Thr9, Ser31 and Arg32 of the human structure align to identical residues at positions 9, 31 and 32 of KT2440 YfcH. The repeated chains are copies from one crystal. [4B4O coordinates](https://files.rcsb.org/download/4B4O.cif)

Applying the same alignment to the NAD-bound E. coli UDP-glucose 4-epimerase GalE maps Thr9, Ser31 and Arg32 to Ser9, Glu45 and Arg46. The aligned acidic side chain in GalE replaces a phosphate-contacting hydroxyl in SDR39U1. The GalE control structure 1A9Y contains NAD and UPG. A single control tests whether this pocket pattern is inevitable for an epimerase fold; it cannot establish exclusion of NAD by YfcH. [1A9Y ligand records](https://www.ebi.ac.uk/pdbe/api/pdb/entry/ligand_monomers/1a9y)

Run `python compare_sites.py 4B4O.cif Q9NRG7.txt P09147.txt` with Biopython and the named UniProt flat files. The script checks sequence versions, measures side-chain N/O distances to the three nonbridging 2′-phosphate oxygens in all eight chains and aligns full sequences with BLOSUM62.

## Native expression

The published PP_0743 row records 16329, 22747 and 7015 counts for the glucose-grown KT2440 samples PPutida_1, PPutida_2 and PPutida_4. The authors’ OmicsOverview notebook loads RS-counts.csv as ribosome profiling and the separate RNA-counts.csv as RNA sequencing. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)
