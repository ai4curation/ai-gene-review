# PP_2195 ligand recognition and physiological role

PP_2195 retains five of the six recognition residues mapped in E. coli PotF. Tyr236 replaces Trp244, preserving an aromatic side chain. PP_2195 has 159 identical residues in 370 global alignment columns with E. coli PotF, 121 in 371 with E. coli PotD and 96 in 396 with V. cholerae NspS. The acidic residues corresponding to E. coli Glu185, Asp247 and Asp278 are conserved. The substitution leaves the precise binding geometry and affinity open. Positions below use Q88KU4 sequence version 1. Run `python compare_receptors.py` with Biopython 1.85 to align the full precursors and verify the six reference positions. [Structural and mutational study](https://pubmed.ncbi.nlm.nih.gov/9651355/)

```text
P31133: 159/370 identical
  W37 -> W31
  S85 -> S79
  E185 -> E178
  W244 -> Y236
  D247 -> D239
  D278 -> D270
P0AFK9: 121/371 identical
Q9KU25: 96/396 identical
```

## Reference tree

The lowest-cost placement joins PP_2195 to the PA0295 terminal edge (PTN002410374) within the PotF branch PTN002524385, at 140 additional substitutions. The next edge requires 144. The runner-up (PTN002410373) descends from the other daughter of PTN002410366. The four-substitution margin favors the PotF branch modestly. InterPro also reports an SF18 model hit at residues 20–358. E. coli PotF is a member of PTN002524385. The NspS leaf lies on the other side of the duplication at PTN002410366. PA0295 is a reference sequence here, while the uptake experiment used to infer function was performed on E. coli PotF. [InterPro match for Q88KU4](https://www.ebi.ac.uk/interpro/api/entry/panther/PTHR30222/protein/uniprot/Q88KU4/) · [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30222)

The three imported rows are electronic, so `just phylo PSEPK PP_2195` wrote no IBA extract. Q88KU4 has no leaf in the PANTHER 19.0 reference tree. Run `PYTHONPATH=src python genes/PSEPK/PP_2195/PP_2195-bioinformatics/place_receptor.py` with MAFFT 7.505 and the PANTHER release database to add the precursor to the 113-leaf alignment. The script preserves all 389 reference columns, treats gaps as missing, and tests all 193 edges for the number of extra amino-acid substitutions. The scores measure parsimony under this alignment. They do not estimate confidence probabilities.

```text
113 reference leaves, 193 edges, 389 columns, 348 aligned query residues
140  PTN002524386 -> PTN002410374 (AN161, 1 descendant leaves)
144  PTN002410372 -> PTN002410373 (AN153, 1 descendant leaves)
149  PTN002410372 -> PTN002410377 (AN156, 1 descendant leaves)
150  PTN002410372 -> PTN002410379 (AN157, 1 descendant leaves)
150  PTN002524385 -> PTN002524386 (AN160, 2 descendant leaves)
151  PTN000766942 -> PTN002410366 (AN147, 15 descendant leaves)
151  PTN002015567 -> PTN002015566 (AN149, 1 descendant leaves)
151  PTN002015567 -> PTN002015577 (AN150, 1 descendant leaves)
152  PTN002410366 -> PTN002015567 (AN148, 9 descendant leaves)
152  PTN002410366 -> PTN002524385 (AN159, 6 descendant leaves)
P31133: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002524385 -> PTN002015570 -> PTN007824380 -> PTN000766953
P0AFK9: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN002410383 -> PTN001575706 -> PTN002015582 -> PTN000766975
Q9KU25: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002015577
Q9I6J1: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002410372 -> PTN002410379
Q9I6J0: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002410372 -> PTN002410380
```

## Native evidence

The two PP_2195 insertion fitness scores were −0.111 and 0.098 on putrescine dihydrochloride and 0.163 and 0.024 on spermidine as single nitrogen sources. The accompanying table includes each replicate for all five polyamine or diamine conditions. Select these condition_1 values in updated_sample_table.csv with expGroup equal to nitrogen source and condition_2 empty, then join expName to the columns of the PP_2195 row in rb_tn_Seq_332.csv. These growth measurements would miss redundant uptake. No gene reaction rule in iJN1463 names PP_2195. The putrescine reaction PTRCabcpp assigns multiple other receptors to a shared distal permease pair. PP_2196, annotated as an agmatinase, begins 55 intervening bases downstream on the same strand. This context is consistent with polyamine physiology but does not identify a substrate or a physical membrane partner. [KT2440 fitness compendium](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Fitness and sample files](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data) · [iJN1463 uptake rule](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/PTRCabcpp) · [KT2440 locus coordinates](https://rest.kegg.jp/get/ppu:PP_2195+ppu:PP_2196)

The ribosome-profiling matrix reports 776, 707 and 502 footprints for PP_2195 in three glucose-grown cultures. RS-counts.csv reproduces its header and complete row. This locus-level measurement establishes expression but does not resolve the start codon. [KT2440 profiling experiment](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

## Start-site comparison

The 362-residue Q88KU4 precursor starts at a GTG nine nucleotides upstream of the ATG used by the 359-residue RefSeq protein WP_049587507.1. The shorter translation matches Q88KU4 residues 4–362 exactly. The KEGG PP_2195 coding sequence spans 2501562–2502650 and begins GTGTCCGCCATG. In GCF_000007565.2 the PP_RS11385 CDS spans 2501571–2502650 on NC_002947.4. Removing the first nine nucleotides of the longer CDS gives the entire RefSeq CDS. Translating each with bacterial code 11 gives the precursors above. The mature binding domain is shared. To convert the six target positions to RefSeq coordinates, subtract three. Both start codons are possible in bacteria. [KEGG coding sequence](https://rest.kegg.jp/get/ppu:PP_2195/ntseq) · [RefSeq CDS sequences](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/007/565/GCF_000007565.2_ASM756v2/GCF_000007565.2_ASM756v2_cds_from_genomic.fna.gz)
