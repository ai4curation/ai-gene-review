# PP_2604 and free hexuronate transport

PP_2604 (Q88JP5) groups with the unassayed PAO1 carrier PA0241 and the experimentally characterized E. coli ExuT in PANTHER SF285. In the PANTHER v20 tree, PTN002268378 is the shared parent of the PA0241 leaf and the lineage containing ExuT. The strong match to PA0241 anchors the graft, while the E. coli mutant and revertant data supply the substrate evidence. The membrane topology is consistent with an inner-membrane carrier. [Nemoz et al.](https://pubmed.ncbi.nlm.nih.gov/783117/) · [Daley et al.](https://pubmed.ncbi.nlm.nih.gov/15919996/) · [PANTHER tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11662)

Searching PP_2604/Q88JP5 and PA0241/Q9I6P7 with glucuronate, galacturonate and transport did not identify a direct substrate assay on either Pseudomonas carrier. Published KT2440 fitness values stay near zero for PP_2604 on both free acids. The same samples show a strong PP_3600 phenotype on galacturonate. The measurements leave redundancy and expression conditions open. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Reproducible comparison](PP_2604-bioinformatics/RESULTS.md)

The source GOA has biological-process rows for both free hexuronate and its glycosides. QuickGO returns a direct part_of edge from GO:0015134 to each process. The MF definition names free hexuronate, whereas GO:0015778 specifies a glycosidic linkage. Removing the edge to GO:0015778 would prevent this inference while preserving the edge to GO:0015736. [GO definitions and evidence](PP_2604-bioinformatics/RESULTS.md)

Falcon, Perplexity and the live FEBA service were unavailable. The literature checks used the primary papers, and the fitness comparison used the authors' deposited matrix and sample table.
