# Human MAN2A2 evidence records

## Catalytic reaction and physical interaction

Run `python records.py` from this directory with Python and requests to regenerate `records.tsv`. The script retrieves public records from the linked services; later releases can change the results.

Rhea cross-references reaction 56052 to EC 3.2.1.114 and GO:0004572. The equation releases two mannose molecules and retains the asparagine-bound glycan in the product. GO:0016799 instead requires hydrolysis of an N-glycosyl bond. The mouse Ensembl protein used for the electronic transfer maps to Man2a2 (Q8BRK9). The table also records the InterPro and UniProt subcellular-location mappings and the matching inputs for ARBA00026777. [Rhea reaction](https://www.rhea-db.org/rhea/56052) · [QuickGO definition](https://www.ebi.ac.uk/QuickGO/term/GO:0016799)

Reactome names MAN2A1 in the event title. Its catalyst set contains a human MAN2A2–zinc complex whose protein component is P49641 in the Golgi membrane. The BioPlex 293T affinity-purification network contains P49641-3 and B4GALT6. This observation identifies co-purifying proteins and leaves the physiological consequence of their association open. [Reactome event](https://reactome.org/content/detail/R-HSA-975814) · [BioPlex study](https://pubmed.ncbi.nlm.nih.gov/33961781/)

## Asp289 and the PANTHER alignment

Run `python site.py` in the repository environment with the PANTHER 19.0 release cache to regenerate `site.tsv`. The script matches the P49641 release sequence to the cached UniProt sequence, maps both reference proteins into the family alignment and counts residues at that column in the SF57 clade.

Human MAN2A2 Asp289 and MAN2B2 Asp151 align at column 161. All 21 members below PTN002613947 (SF57) have Asp there. The p.Asp289Ala MAN2A2 construct failed to restore complex-glycan lectin binding in MAN2A1/MAN2A2 double-knockout HEK293 cells. Asp conservation supports a shared catalytic site; the experiment and the alignment do not establish the substrate range of every family member. [Human complementation study](https://pubmed.ncbi.nlm.nih.gov/36357165/)
