# EIF4E1B manual notes

Automated Falcon and Perplexity deep-research generation were not available in
this checkout; only `claude_code` is configured as a deep-research provider. I
therefore used the fetched GOA/UniProt/PANTHER context and cached interaction
papers directly.

EIF4E1B is a human eIF4E-family member in PTHR11960:SF3, aligned inside the
PTN000238767 clade that contains all PAINT seeds for translation initiation
factor activity and translational initiation. The PANTHER phylogenetic summary
records that for GO:0003743, "EIF4E1B is inside that clade. By the tree the
seeds are 7 orthologs across later duplications and 2 paralogs of EIF4E1B. The
nearest, MGI:MGI:95305 (MOUSE), joins EIF4E1B at PTN004328938, a duplication
node after Euteleostomi before Tetrapoda, at tree distance 0.45; 70% identity
over 174 aligned columns".

The two direct protein-binding rows are high-throughput EIF4E1B-EIF4G1
interactions from global human interactome maps. They support a physical
interaction but only annotate the uninformative bare protein-binding term, so
they are not retained as molecular functions.
