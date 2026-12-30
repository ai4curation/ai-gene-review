# Thiamine activation in Plasmodium falciparum

## Scope of the representative

The module models the complete fungal THI4/THI5 route. PfTPK (PF3D7_0924300, UniProtKB C0H556) is a family representative for one reaction, pyrophosphorylation of free thiamine to thiamine diphosphate (ThDP). This placement makes no assignment of the upstream fungal synthases to the parasite. [3D7 locus](https://www.ncbi.nlm.nih.gov/gene/813519) · [PfTPK assay and localization](https://pubmed.ncbi.nlm.nih.gov/17132104/)

Wrenger et al. found that blood-stage parasites depended on an external supply of either hydroxymethylpyrimidine (HMP) or thiamine in minimal medium. They assayed the recombinant thiazole kinase PfThiM and HMP/HMP-phosphate kinase PfThiD. Complementation of a bacterial thiE mutant supported thiamine phosphate synthase activity for PfThiE. This establishes precursor-dependent synthesis under the conditions tested. The experiment does not establish the absence of every possible HMP-forming enzyme. [Wrenger et al., PMID 16497163](https://pubmed.ncbi.nlm.nih.gov/16497163/)

## Substrate and compartment

Recombinant PfTPK used free thiamine and did not accept thiamine monophosphate (TMP). Eschbach et al. localized PfTPK to the parasite cytosol by immunofluorescence. An archived GeneDB annotation for C0H556 assigns apicoplast localization (GO:0020011, ECO:0000245) and cites the PATS targeting-sequence prediction paper. The module uses the direct localization result for PfTPK. PATS predicts targeting from sequence features and did not measure PfTPK localization. [PfTPK study](https://pubmed.ncbi.nlm.nih.gov/17132104/) · [Archived GOA row](../projects/OMICS_EVIDENCE/rca/data/rca_goa_all.tsv) · [PATS study](https://pubmed.ncbi.nlm.nih.gov/11738814/)

The parasite substrate result independently supports the need to remove phosphate from TMP before TPK can use the thiamine. Knöckel et al. found a cytosolic parasite phosphatase capable of that reaction as well as hydrolysis of other substrates. The fungal assignment requires its own evidence. Purified budding-yeast YCR015C hydrolysed TMP, yet the deletion strain showed no significant increase in cellular TMP. The physiological contribution of YCR015C remains unresolved. The corresponding plant step has an identified enzyme, Arabidopsis TH2. [Parasite phosphatase](https://pubmed.ncbi.nlm.nih.gov/18067979/) · [Yeast YCR015C assay and deletion phenotype](https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/) · [Arabidopsis TH2](https://pubmed.ncbi.nlm.nih.gov/27677881/)

## Family assignment

The PANTHER 19.0 Plasmodium sequence classification assigns C0H556 to PTHR13622:SF8. The PANTHER 20 gene record assigns it to PTHR13622:SF14. The module uses the family PTHR13622, which agrees across releases. [Release 19 Plasmodium classification](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/PTHR19.0_plasmodium) · [PANTHER gene lookup for C0H556](https://www.pantherdb.org/services/oai/pantherdb/geneinfo?geneInputList=C0H556&organism=36329)

The reviewed PANTHER entries include Arabidopsis and Caenorhabditis representatives in the older SF8 grouping. Eschbach et al. distinguished plasmodial and mammalian TPKs in their phylogeny. [Reviewed family members](../interpro/panther/PTHR13622/PTHR13622-entries.csv) · [Primary phylogeny](https://pubmed.ncbi.nlm.nih.gov/17132104/)
