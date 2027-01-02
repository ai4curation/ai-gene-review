# GWT1 in Cryptococcus neoformans H99

## Record identity

Swiss-Prot Q873N0 links the H99 locus CNAG_04187 to the H99 genomic record CP003828 (AFR96919.1) and the earlier genomic clone AB092505 (BAC66176.1). The latter deposit cites Umemura et al. and identifies the organism at species level. Its source has no strain qualifier. Keep the strain attribution for the sequence distinct from that of the enzyme experiments. [ENA AB092505](https://www.ebi.ac.uk/ena/browser/view/AB092505)

## Electronic annotation sources

All eight GOA rows are IEA. TreeGrafter uses PTN001073314. In PANTHER release 19 this is PTHR20661/AN95, the CRYNJ leaf for P0CP64 (JEC21). The path from PTN000464299 to this leaf contains only speciation events. Release 19 has no leaf with accession Q873N0. The family membership file places both JEC21 and H99 in SF0. The root PAINT assertions cover GPI synthesis, the GlcN-PI reaction and ER localization. The location seed is rat RGD:727962. The transfer to H99 remains electronic. [Family membership](../../../interpro/panther/PTHR20661/PTHR20661-entries.csv) · [PAINT assertions](../../../interpro/panther/PTHR20661/PTHR20661-paint.tsv)

I checked the PANTHER 19 release database with `PantherRelease.locate_node("PTN001073314")`, then traced AN95 with `FamilyTree.lineage`. The root-to-leaf node suffixes are 000464299, 000464300, 000464301, 001073303, 001073304, 001073313 and 001073314 (all PTN). The six internal events are speciations. The leaf resolves to P0CP64. A separate accession lookup returned no Q873N0 leaf. The repository's per-gene phylogeny producer emits files only for IBA annotations.

ARBA00026294 includes a eukaryotic condition set requiring IPR009447 and PTHR20661:SF0. Q873N0 matches both. The applicable set identifies the GPI biosynthetic family, supporting refinement to GO:0006506. [ARBA rule](https://rest.uniprot.org/arba/ARBA00026294.json)

## Candidate experimental annotation

Figure 6B of Umemura et al. reports donor-dependent inositol acylation using the cloned cryptococcal enzyme expressed in budding yeast. The authors associate the cryptococcal sequence with AB092505, which Swiss-Prot links to Q873N0. A GO curator can check the source isolate and product mapping when evaluating experimental evidence for GO:0032216. All eight current H99 rows are electronic. The local publication contains only the abstract, and the full-text request records the figure and clone to check. [Umemura et al., Fig. 6](https://doi.org/10.1074/jbc.M301044200) · [Genomic deposit](https://www.ebi.ac.uk/ena/browser/view/AB092505)

## Drug-target evidence

Kapoor et al. identify manogepix as the inhibitor of fungal Gwt1. Shaw et al. measured antifungal activity of this class against Cryptococcus. Whole-cell susceptibility establishes drug activity in the organism. The evidence for the catalytic reaction itself comes from Franzot and Doering and from Umemura et al. [Kapoor et al.](https://pubmed.ncbi.nlm.nih.gov/31611349/) · [Shaw et al.](https://doi.org/10.1128/AAC.00523-18)
