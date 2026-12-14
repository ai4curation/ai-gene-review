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

The two direct protein-binding rows are high-throughput EIF4E1B-EIF4EBP1
interactions from global human interactome maps, because `UniProtKB:Q13541` is
EIF4EBP1 rather than EIF4G1. They support a physical interaction with a 4E-BP
repressor and do not establish EIF4E1B as an eIF4G-containing eIF4F subunit, so
the bare protein-binding rows are not retained as molecular functions.

Manual PubMed follow-up on EIF4E1B orthologs found a specialized oocyte/germline
picture rather than a straightforward housekeeping eIF4F paralog. Robalino et
al. 2004 reported that zebrafish eIF4E-1B failed to bind m7GTP, eIF4G or 4E-BP
in their assays. Evsikov and Marin de Evsikova 2009 traced Tetrapoda Eif4e1b as
an oocyte-restricted duplicate and found that suppressing X. tropicalis Eif4e1b
accelerated progesterone-induced oocyte maturation, consistent with
translational repression of maternal mRNAs. Guo et al. 2023 and Yang et al. 2023
both found that mouse Eif4e1b is needed for selective maternal mRNA translation
during the oocyte-to-embryo transition. Lorenzo-Orts et al. 2024 directly tested
mouse and human EIF4E1Bs in vitro, found m7G-cap, EIF4EBP1 and EIF4ENIF1
binding without detectable EIF4G binding, and placed zebrafish eIF4E1b in an
EIF4ENIF1/P-body mRNA-dormancy pathway.

GOA currently captures human EIF4E1B RNA 7-methylguanosine cap binding only via
the PANTHER IBA row. The Lorenzo-Orts et al. 2024 human m7G pulldown, including
loss of binding after mutation of the conserved cap-binding tryptophans, is an
uncaptured IDA-grade curation gap.
