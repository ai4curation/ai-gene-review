# DPEP2 curation notes

## 2026-12-07

Reviewed DPEP2 as the active human PTHR10443:SF9 member beside already-reviewed
DPEP1 and inactive DPEP3. The decisive curated lines are in `DPEP2-uniprot.txt`:

- FUNCTION states that DPEP2 hydrolyzes leukotriene D4 to leukotriene E4 and
  cystinyl-bis-glycine, both attributed to PMID:32325220.
- CATALYTIC ACTIVITY records EC=3.4.13.19, an LTD4-to-LTE4 reaction and an
  L-cystine-bis-glycine reaction.
- SUBCELLULAR LOCATION transfers a membrane, GPI-anchor location from mouse
  Dpep2.

PMID:32325220 is abstract-only in the local cache, so the review uses its abstract
only for the DPEP3 structural divergence and for the statement that DPEP3 is
inactive unlike DPEP1/DPEP2. The DPEP2-specific LTD4 and cystinyl-bis-glycine
rows are grounded in UniProt's CC FUNCTION / CATALYTIC ACTIVITY extraction and
the cached Reactome reactions.

PANTHER PTHR10443 has a root `GO:0016805` IBD that descends to DPEP2 and a
Chordata `GO:0005886` plasma-membrane IBD. DPEP2 is itself a seed for the
root dipeptidase node, so the IBA is not circular; it is a true parent of the
InterPro2GO `GO:0070573` metallodipeptidase activity row.

The current DPEP2 GOA rows are mostly phylogenetic or orthology transfers backed
by the conserved M19 active site and by the direct Hayashi et al. DPEP2/DPEP3
biochemical contrast; keep that curation provenance in the row reasons rather
than in the top-level biological description.
