# Aedes aegypti AAEL010968 (QTRT2)

AAEL010968 encodes a 421-residue protein (UniProtKB Q16RF5). Both HAMAP MF_03043 and PANTHER PTHR46064:SF1 identify the accessory subunit. The catalytic paralog in this species is AAEL010993 (A0A6I8TJV6).

## Mosquito evidence

Kelley and colleagues identify the species and tissue comparison in their abstract. “Tissues-specific expressional studies revealed higher transcript levels for tRNA-modifying enzymes in the ovaries for Aedes aegypti, but not male reproductive tissues.” Section 3.5 gives the subunit-specific result. “Both Q transferase subunits (i.e., QTRT1 and QTRT2) had higher expression in the ovaries than the whole body.” This measures transcript abundance. The protein’s intracellular location and RNA-contact activity in the mosquito remain inferred. [PMID:35181477, Results §3.5](https://pubmed.ncbi.nlm.nih.gov/35181477/)

A Europe PMC title/abstract search for `AAEL010968 OR Q16RF5` returned zero hits on 2026-12-26. Searching the full text for `QTRT2 AND "Aedes aegypti"` retrieved mosquito expression studies. I found no biochemical assay of isolated mosquito QTRT2 or of the reconstituted mosquito pair.

## Evidence for the two subunit roles

In human enzyme preparations, “We find that human QTRTD1 (hQTRTD1) co-purifies with polyhistidine-tagged human QTRT1 (ht-hQTRT1) via Ni(2+) affinity chromatography.” The active site belongs to the partner: “Furthermore, site-directed mutagenesis confirms that the hQTRT1 subunit is responsible for the transglycosylase activity.” [PMID:20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/)

The human RNA-contact study used a minimal RNA for crystallography and tested the accessory contact separately. “Here, we report the crystal structure of human TGT in its heterodimeric form and in complex with a 25-mer stem loop RNA, enabling detailed analysis of its dimer interface and interaction with a minimal substrate RNA.” The authors report “Based on a model of bound tRNA, we addressed a potential functional role of the catalytically inactive subunit QTRT2 by UV-crosslinking and mutagenesis experiments, identifying the two-stranded βEβF-sheet of the QTRT2 subunit as an additional RNA-binding motif.” [PMID:34241577](https://pubmed.ncbi.nlm.nih.gov/34241577/)

The human substrate comparison supports the free-queuine process term. “The 510-fold lower kcat/Km for preQ1, relative to queuine, with the human TGT indicates that the enzyme preferentially utilizes queuine.” [PMID:21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/)

QuickGO lists four electronic annotations for Q16RF5. UniRule UR000106225 describes a noncatalytic subunit but emits GO:0008479 as an enabled function. GO:0140767 captures the inferred activity of QTRT2, and the heterodimer carries out base exchange. The two InterPro2GO mappings identify the general tRNA modification process. The cytoplasm prediction derives from the mosquito’s HAMAP classification.

## Candidate PAINT request

Human Q9H974 has an IPI annotation for membership in the tRNA-guanine transglycosylase complex with QTRT1 (Q9BXR0), based on the co-purification experiment quoted above. In the PANTHER 19.0 PTHR46064 tree, the human AN17 and *Anopheles* Q7Q727 AN62 leaves have the bilaterian speciation node AN4 (PTN000239049) as their most recent common ancestor. This is a candidate node for curator assessment of GO:0120507. Q16RF5 has the subfamily assignment but no reference-tree leaf, consistent with the project’s zero-IBA inventory for *Aedes*. Assigning an ancestral gain and including the mosquito taxon in the reference set are separate decisions. [QuickGO donor annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9H974&goId=GO%3A0120507) · [PANTHER 19.0 tree data](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)
