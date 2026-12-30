# NfuA in Pseudomonas putida KT2440

PP_2378, PP_RS12400 and Q88KB2 identify the same locus. Searches of Europe PMC for these aliases and for NfuA in KT2440 retrieved expression datasets. I found no target-specific biochemical assay of cluster binding, assembly or transfer. The [footprint matrix](nfuA-bioinformatics/RS-counts.csv) contains counts in all three cultures in [Tibocha-Bonilla et al.](https://pubmed.ncbi.nlm.nih.gov/40413180/). The [shotgun proteomics table](nfuA-bioinformatics/Weimer-Table-S1.tsv) identifies the gene, locus and Q88KB2 accession and quantifies it in the three controls in [Weimer et al.](https://pubmed.ncbi.nlm.nih.gov/39261865/). Peptide uniqueness would need checking to revise the UniProt protein-existence level. Neither dataset establishes a cluster client.

## Biochemical evidence

Angelini et al. report the following for the reconstituted E. coli protein. “Mössbauer and UV-visible spectroscopic analyses revealed that, upon reconstitution, NfuA binds a [4Fe-4S] cluster.” “Moreover, NfuA can transfer this cluster to apo-aconitase.” [PMID:18339628](https://pubmed.ncbi.nlm.nih.gov/18339628/)

The A. vinelandii ortholog could be reconstituted with a single cubane per dimer and activated apo-aconitase in vitro. This independent measurement supports the type of cluster. The [sequence comparison](nfuA-bioinformatics/RESULTS.md) aligns both E. coli ligand cysteines to the two predicted ligands in KT2440. [PMID:18339629](https://pubmed.ncbi.nlm.nih.gov/18339629/)

Py et al. identify the direction of transfer in E. coli. “NfuA receives Fe-S clusters from IscU/HscBA and SufBCD scaffolds and eventually transfers them to the ATCs IscA and SufA.” This accounts for the protein-maturation role without assuming that NfuA incorporates exogenous iron and sulfur in vivo. The apo-aconitase and AcnB experiments establish maturation in the comparator. No specific recipient is assigned in KT2440. [PMID:22966982](https://pubmed.ncbi.nlm.nih.gov/22966982/)

## Comparator and ontology checks

The [QuickGO exact-term comparator query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P63020&goId=GO:0140132,GO:0016226&goUsage=exact) returns an EcoCyc IDA for P63020 (enables GO:0140132, PMID:22966982) and an EcoliWiki IDA for the same donor (acts_upstream_of_or_within GO:0016226, PMID:18339628). Human NFU1 also carries the chaperone term in this corpus. Its review discusses additional cluster forms and a later assembly step. The bacterial biochemical evidence above determines the scope for PP_2378. UniRule UR000081067 version 14 uses P63020 as its template, HAMAP MF_01637, a gammaproteobacterial taxon condition and a nonfragment condition.

[GO:0140132](https://www.ebi.ac.uk/QuickGO/term/GO:0140132) requires delivery to an acceptor. Its is_a/part_of ancestors returned by QuickGO are GO:0140104, GO:0016530 and the molecular-function root. None of the five imported annotations asserts delivery. [GO:0016226](https://www.ebi.ac.uk/QuickGO/term/GO:0016226) specifies incorporation of iron and exogenous sulfur into a cluster. QuickGO confirms a direct is_a edge from GO:0051539 to GO:0051536 and no is_a/part_of path from GO:0051539 to GO:0005506. The GO-CAM index has no Q88KB2 or PP_2378 entry. PTHR11178 has metadata, members and PAINT data on main with no curated family review.

The PSEPK and ECOLI IscA reviews accept GO:0016226 for carriers. The AZOVI HscA review accepts it for chaperone-assisted transfer, and the bacterial ISC module pairs GO:0140132 with GO:0016226 for its IscA carrier. The E. coli NfuA genetics link it to both the ISC and SUF systems. Its measured receipt and delivery of clusters support the same process assignment for the conserved KT2440 carrier. The order of individual handoffs in KT2440 remains open. [Angelini et al.](https://pubmed.ncbi.nlm.nih.gov/18339628/) · [Py et al.](https://pubmed.ncbi.nlm.nih.gov/22966982/)

The KT2440 protein and footprint measurements used here do not resolve a compartment. Q88KB2 has no imported cellular-component annotation. E. coli P63020 has EcoCyc cytosol IDAs from PMID:15911532 and PMID:18304323, which document the donor annotation. A KT2440 compartment assignment remains open. [QuickGO P63020 cytosol query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P63020&goId=GO:0005829&goUsage=exact)

The automated research provider and FEBA fitness data were unavailable. The evidence above comes from the primary studies, accession-level data and the alignment.
