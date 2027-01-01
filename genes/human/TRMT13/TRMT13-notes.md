# TRMT13 evidence notes

## Binding measurements behind the 21 IPI rows

Gogl et al. measured the TRMT13 C-terminal peptide NHSSSPETTA against individual PDZ domains. The table below transcribes the domain names and COMP pKd values from Supplementary Data 1, sheet “PDZ-PBM interactome”, for the partners in the human GOA file. The number following each domain is the worksheet row. For all 69 domain measurements the DAPF_n column records one assay. Each of the 68 zero COMP pKd entries has a normalized binding intensity below 0.05. DLG3 PDZ2 has normalized BI 0.17640899 and COMP pKd 4.09290451. A zero therefore denotes a measured signal below the threshold for converting binding intensity to affinity. Weaker interactions remain possible. Positive values are −log10(Kd in M). Rows were joined by peptide accession Q9NUP7 and partner accession, using the authors’ domain names and the IntAct IM-30294 domain records. These are measurements on fragments. [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9482650.2/41467_2022_33018_MOESM4_ESM.xlsx) · [Published study](https://pubmed.ncbi.nlm.nih.gov/36115835/) · [Authors’ domain mapping](https://github.com/GoglG/ProfAff/blob/85f5debbcde724f019ea3adc0deaabe538209363/database.sql)

| GOA partner | Gene | Domain (worksheet row) and COMP pKd |
| --- | --- | --- |
| A4D2P6 | GRID2IP | GRID2IP_2 (34672) = 0, GRID2IP_1 (41897) = 0 |
| O75970 | MPDZ | MPDZ_10 (42911) = 0, MPDZ_5 (44964) = 0, MPDZ_12 (52642) = 0 |
| P78352 | DLG4 | DLG4_3 (35132) = 0, DLG4_1 (35972) = 0, DLG4_2 (58399) = 0 |
| Q02410 | APBA1 | APBA1_2 (49133) = 0, APBA1_1 (60860) = 0 |
| Q07157 | TJP1 | TJP1_2 (35666) = 0, TJP1_3 (50480) = 0 |
| Q12959 | DLG1 | DLG1_1 (41608) = 0, DLG1_3 (49316) = 0, DLG1_2 (54722) = 0 |
| Q14005 | IL16 | IL16_4 (36157) = 0, IL16_1 (41557) = 0, IL16_3 (44842) = 0 |
| Q14160 | SCRIB | SCRIB_1 (53249) = 0, SCRIB_2 (53263) = 0, SCRIB_3 (57151) = 0 |
| Q5T2W1 | PDZK1 | NHERF3_4 (42647) = 0, NHERF3_3 (43543) = 0, NHERF3_1 (47204) = 0 |
| Q68DX3 | FRMPD2 | FRMPD2_3 (40916) = 0, FRMPD2_2 (51185) = 0, FRMPD2_1 (54290) = 0 |
| Q86UL8 | MAGI2 | MAGI2_4 (34690) = 0, MAGI2_6 (36300) = 0, MAGI2_2 (39792) = 0, MAGI2_5 (41691) = 0, MAGI2_3 (48045) = 0 |
| Q86UT5 | NHERF4 | NHERF4_4 (41795) = 0, NHERF4_2 (44809) = 0, NHERF4_1 (57746) = 0 |
| Q8N448 | LNX2 | LNX2_3 (40072) = 0, LNX2_2 (41927) = 0 |
| Q8NI35 | PATJ | Inadl_4 (38831) = 0, Inadl_6 (39856) = 0, Inadl_5 (40540) = 0, Inadl_8 (40666) = 0, Inadl_10 (40922) = 0, Inadl_3 (43145) = 0, Inadl_2 (48458) = 0, Inadl_9 (49400) = 0, Inadl_1 (56737) = 0 |
| Q8TBB1 | LNX1 | LNX1_1 (40034) = 0, LNX1_3 (42622) = 0, LNX1_2 (44832) = 0 |
| Q92796 | DLG3 | DLG3_2 (8309) = 4.0929, DLG3_3 (36483) = 0, DLG3_1 (58947) = 0 |
| Q96QZ7 | MAGI1 | MAGI1_2 (45404) = 0, MAGI1_1 (54041) = 0 |
| Q99767 | APBA2 | APBA2_1 (37574) = 0, APBA2_2 (41479) = 0 |
| Q9C0E4 | GRIP2 | GRIP2_3 (35430) = 0, GRIP2_6 (36011) = 0, GRIP2_5 (36426) = 0, GRIP2_7 (39885) = 0, GRIP2_4 (49674) = 0 |
| Q9P202 | WHRN | DFNB31_1 (35718) = 0, DFNB31_2 (50587) = 0, DFNB31_3 (53502) = 0 |
| Q9Y3R0 | GRIP1 | GRIP1_7 (37677) = 0, GRIP1_4 (39002) = 0, GRIP1_5 (42211) = 0, GRIP1_2 (45497) = 0, GRIP1_3 (51710) = 0 |

## DAPF intensity check

Each entry gives the highest normalized binding intensity (worksheet column M) among the measured domains of one GOA partner, preserving the original numeric precision. The number of domain assays is taken from the corresponding entries in column L. The authors used a DAPF detection threshold of BI = 0.05. [Supplementary Data 1, columns L, M, AG and AH](https://pmc-oa-opendata.s3.amazonaws.com/PMC9482650.2/41467_2022_33018_MOESM4_ESM.xlsx)

| Partner | DAPF domain assays | Highest normalized BI | Retrieved IMEx records for this pair |
| --- | ---: | ---: | --- |
| A4D2P6 | 2 | -0.02544898 | IM-30294-48042, IM-30294-61536 |
| O75970 | 3 | 0.00406725 | IM-30294-63384, IM-30294-67142, IM-30294-81276 |
| P78352 | 3 | 0.02002553 | IM-30294-48932, IM-30294-50528, IM-30294-94004 |
| Q02410 | 2 | 0.02853485 | IM-30294-105568, IM-30294-74792 |
| Q07157 | 2 | -0.00144677 | IM-30294-49948, IM-30294-77258 |
| Q12959 | 3 | 0.00946257 | IM-30294-61000, IM-30294-75122, IM-30294-87120 |
| Q14005 | 3 | -0.01608162 | IM-30294-50880, IM-30294-60898, IM-30294-66922 |
| Q14160 | 3 | 0.01627981 | IM-30294-82444, IM-30294-91650 |
| Q5T2W1 | 3 | -0.00970759 | IM-30294-64540, IM-30294-71254 |
| Q68DX3 | 3 | 0.00831226 | IM-30294-59706, IM-30294-78566, IM-30294-84392 |
| Q86UL8 | 5 | -0.00748432 | IM-30294-48078, IM-30294-57622, IM-30294-61152, IM-30294-72780 |
| Q86UT5 | 3 | 0.01799526 | IM-30294-61348, IM-30294-66866 |
| Q8N448 | 2 | -0.02536679 | IM-30294-58142, IM-30294-61590 |
| Q8NI35 | 9 | 0.01508599 | IM-30294-55854, IM-30294-57744, IM-30294-59012, IM-30294-59248, IM-30294-59714, IM-30294-63808, IM-30294-73548, IM-30294-75276, IM-30294-90878 |
| Q8TBB1 | 3 | -0.0161166 | IM-30294-58070, IM-30294-62854, IM-30294-66906 |
| Q92796 | 3 | 0.17640899 | IM-30294-16970, IM-30294-51488, IM-30294-95030 |
| Q96QZ7 | 2 | 0.00763023 | IM-30294-67954, IM-30294-83918 |
| Q99767 | 2 | -0.02707551 | IM-30294-60750 |
| Q9C0E4 | 5 | -0.00345134 | IM-30294-49500, IM-30294-50604, IM-30294-51380, IM-30294-57794, IM-30294-75778 |
| Q9P202 | 3 | 0.00621764 | IM-30294-50044, IM-30294-77464, IM-30294-82896 |
| Q9Y3R0 | 5 | 0.00167477 | IM-30294-53736, IM-30294-56172, IM-30294-62110, IM-30294-68126, IM-30294-79522 |

## Mapping and ontology checks

IPR007871 describes the enzyme family as follows: “This entry consists of eukaryotic and bacterial proteins that specifically methylates guanosine-4 in various tRNAs with a Gly(CCG), His or Pro signatures”. IPR039044 states: “Trm13 is a tRNA methylase that catalyzes 2'-O-methyladenosine (Am) nucleoside formation on tRNA(Gly)(GCC)”. Both identify tRNA methylation. The named bases and tRNAs in these descriptions do not specify the human reaction. [IPR007871](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007871/) · [IPR039044](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR039044/)

GO:0140386 specifies C4 on tRNA-Pro and tRNA-Gly(GCC), and A4 on tRNA-His. In humans the first two substrates have U4 and tRNA-His(GUG) was tested without detectable methylation. A position-4 ribose methyltransferase term that leaves the base open would also cover the yeast and rice enzymes. OLS searches for tRNA position-4 and uridine-4 ribose methyltransferases found the yeast-specific term and terms for other positions. GO:0008175 covers methyl transfer to a tRNA nucleoside, including to the ribose. [GO definition](https://www.ebi.ac.uk/QuickGO/term/GO:0140386) · [Parent activity](https://www.ebi.ac.uk/QuickGO/term/GO:0008175)

IPR007871 cites the yeast biochemical study (PMID:17242307) and cross-references EC 2.1.1.225. Both identify the ribose 2′-O-methylation step. The entry’s claim of guanosine specificity is narrower than the experimental substrate range. Human TRMT13 can generate Gm4 on an engineered G4 substrate as well as Cm4 and Um4 on endogenous tRNAs. [InterPro entry](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007871/) · [Human substrate panel, Fig. EV1](https://pubmed.ncbi.nlm.nih.gov/34850409/)
