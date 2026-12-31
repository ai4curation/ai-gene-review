# PSMG1 evidence notes

InterPro IPR016565 describes the core particle step explicitly. “Assembly of the catalytic 20S proteasome CP (core particle) initiates with the formation of rings composed of seven alpha subunits and involves proteasome-assembly chaperones PAC1-PAC2, PAC3-PAC4 and UMP1” [InterPro](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR016565/)

Hirano and colleagues identified PAC1 and PAC2 on precursors of the mammalian 20S proteasome. Their heterodimer supports α-ring formation before the β ring is complete. The yeast Poc1/Poc2 pair provides independent functional evidence for a conserved assembly mechanism. [Human precursors](https://pubmed.ncbi.nlm.nih.gov/16251969/) · [Yeast and mammalian chaperone pairs](https://pubmed.ncbi.nlm.nih.gov/17707236/)

The Human Protein Atlas reports the following locations for PSMG1 (ENSG00000183527). The images locate the protein. They do not measure the compartment in which α-ring assembly occurs. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000183527-PSMG1/subcellular)

Gene = "PSMG1"
Subcellular main location = ["Golgi apparatus", "Cytosol"]
Subcellular additional location = ["Nucleoplasm"]

QuickGO checked on 2026-12-31. GO:0070628 defines the binding partner as a proteasome that catalyzes protein degradation. The path from GO:0019773 (α ring) to GO:0005839 (core) to GO:0000502 (proteasome) has two `part_of` edges. An α-ring contact can identify proteasome binding when the ring belongs to an assembled particle. Figure 5a shows one PAC1–PAC2 cap on a fused, four-ring human 20S barrel. The premature core lacks visible POMP and propeptides. Supplementary Video 10 places the chaperone tails in the open α-ring pockets on the capped face. This establishes binding to the proteasome during late maturation. Proteolytic turnover of this particle was not measured. The PSMA5 and PSMA7 contacts support the assembly annotation. [QuickGO definition](https://www.ebi.ac.uk/QuickGO/term/GO:0070628) · [QuickGO relationship path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0019773/paths/GO:0000502?relations=is_a,part_of) · [Human precursor study](https://pubmed.ncbi.nlm.nih.gov/16251969/) · [Structural comparison](https://pubmed.ncbi.nlm.nih.gov/38600324/)

Mouse Psmg1 and human PSMG1 share the branch below the Unikont PAINT node and meet at the Euarchontoglires speciation. Their one-to-one relationship supports transfer if the assay identifies the binding partner. Loss of free 20S proteasomes in knockout hepatocytes measures a consequence of disrupting assembly. The mouse Psmg1 entry Q9JK23 has an IDA proteasome-binding annotation from the conditional knockout study. The particle in the mouse assay remains an open provenance question. The human structure independently supports ACCEPT for proteasome binding on both the PAINT and Ensembl rows. [Mouse experiments](https://pubmed.ncbi.nlm.nih.gov/20498273/) · [Mouse annotation](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9JK23&goId=GO:0070628)

Budding yeast provides a positive comparator for binding to an assembled particle. Stadtmueller and colleagues assayed Pba1–Pba2 binding to mature 20S in vitro and deposited its structure. The PAC1-bound face of the human premature core superimposes on the yeast complex. This conserved interface supports the family assignment. [Primary study](https://pubmed.ncbi.nlm.nih.gov/22930756/) · [Structure 4G4S and source organism](https://www.rcsb.org/structure/4G4S)

The family sequence check joins the 30 leaf identifiers in the PTHR15069 release tree to their full-length release sequences and takes the last 12 residues. Both Dictyostelium proteins end in MYM. The Nematostella sequence ends in GKL, so a canonical HbYX tail cannot be assumed for every member. These sequences test a structural prediction across the root split. The binding measurements are from human and budding yeast. [Leaf-by-leaf sequences](../../../interpro/panther/PTHR15069/PTHR15069-terminal-sequences.tsv) · [PANTHER 19.0 source FASTA](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)

For each Reactome event, the list gives the input and its nested physical-entity components as returned by ContentService. The PSMG1 component is in the cytosol, including when the immediate input is a half-proteasome.

R-HSA-9907898 | input > PSMG1:PSMG2:20S CP outer ring:POMP [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907898)
R-HSA-9907919 | input > Half-proteasome [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907919)
R-HSA-9907925 | input > PSMG1:PSMG2:20S CP outer ring:POMP [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907925)
R-HSA-9907928 | input > PSMG1:PSMG2:20S CP outer ring:POMP [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907928)
R-HSA-9907940 | input > Half-thymoproteasome [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907940)
R-HSA-9907941 | input > Half-immunoproteasome [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9907941)
R-HSA-9908051 | input > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9908051)
R-HSA-9908052 | input > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9908052)
R-HSA-9908069 | input > PSMG1:PSMG2:20S CP outer ring:PSMG3:PSMG4 [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9908069)
R-HSA-9908101 | input > Preholoproteasome [cytosol] > Half-proteasome [cytosol] > PSMG1:PSMG2 [cytosol] > PSMG1 [cytosol] · [Reactome](https://reactome.org/content/detail/R-HSA-9908101)

The Perplexity research provider was unavailable on 2026-12-20. The source comparisons above were checked manually against the primary papers, HPA, InterPro and Reactome.
