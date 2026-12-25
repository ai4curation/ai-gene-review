# AGAP005542 in Anopheles gambiae

Q7Q727 carries the QTRT2-specific HAMAP profile MF_03043 and PANTHER PTHR46064:SF1. The local UniRule UR000106225 function text identifies a noncatalytic subunit, but the resulting GOA annotation assigns standalone catalytic activity. The two generic InterPro2GO mappings provide process evidence only.

Human QTRT1 and QTRT2 (then called QTRTD1) copurified as a heterodimer. QTRT1 mutagenesis identified the catalytic subunit [PMID:20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/). The later human structure and RNA crosslinking identify substrate contact on QTRT2 [PMID:34241577](https://pubmed.ncbi.nlm.nih.gov/34241577/). These studies support an accessory substrate-binding function for the mosquito ortholog. No direct assay of the mosquito subunit was identified by a search for AGAP005542 or Anopheles QTRT2.

The mosquito UniProt entry gives cytoplasm. Neither the mammalian localization literature nor a predicted heterodimer specifies where within mosquito cells AGAP005542 acts. All four source annotations are electronic. Human Q9H974 has experimental IPI evidence for GO:0120507 with QTRT1 (Q9BXR0), which supports a candidate PAINT review within PTHR46064:SF1. No missing pre-existing ancestral node was established.

### Candidate PAINT request

In PANTHER 19.0 the mosquito Q7Q727 leaf is AN62 (PTN001379526) and the human Q9H974 leaf is AN17 (PTN002501472). Their common ancestor is the speciation node AN4 (PTN000239049) in PTHR46064:SF1. The human IPI annotation to GO:0120507 cites the biochemical heterodimer study. A reviewer can start at AN4 and check the descendant lineages when evaluating ancestral complex membership. The human experimental result does not measure complex formation in the mosquito. To reproduce the node lookup, join `Tree_MSF/PTHR46064.tree` to `PAINT_Annotations/PAINT_Annotatations_TOTAL.txt` in the PANTHER 19.0 data archive. [Experimental annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9H974&goId=GO%3A0120507) · [PANTHER 19.0 archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)
