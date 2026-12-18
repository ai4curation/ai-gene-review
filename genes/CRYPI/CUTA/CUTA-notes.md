# CUTA (Q5CX58, cgd6_2410)

## What the Iowa II structure establishes

Buchko et al. solved Cp-CutA1 at 2.0 Å. The authors’ biological assembly contains three copies of one protein chain. The deposited nonpolymer ligand is chloride. In section 3.2 the authors report precipitation in excess copper and discuss two possible intermolecular binding geometries. They observed no divalent-ion density in the Cp-CutA1 crystal. Precipitation does not distinguish specific coordination from aggregation, and an unoccupied crystal cannot exclude binding in solution. The homotrimer is the established assembly. The core molecular activity remains open, so the review leaves core_functions empty. [Primary paper, section 3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4427160/) · [PDB 4E98](https://www.rcsb.org/structure/4E98) · [Deposited ligand inventory](https://www.ebi.ac.uk/pdbe/api/pdb/entry/ligand_monomers/4e98)

## Evidence behind the electronic annotations

The two GOA rows have different sources. TreeGrafter supplies copper ion binding. The family has two experimentally supported PAINT donors. Arabidopsis AtCutAp bound Cu(II) selectively, and spectroscopy demonstrated coordination in E. coli CutA1. The rat homolog precipitated upon copper addition. These observations support the plausibility of specific binding in Iowa II, while leaving its affinity and site unresolved. [Arabidopsis study](https://pubmed.ncbi.nlm.nih.gov/12795705/) · [E. coli and rat comparison](https://pubmed.ncbi.nlm.nih.gov/12949080/)

InterPro maps IPR004323 to response to metal ion. Selim et al. found no metal-tolerance phenotype in their cyanobacterial experiments or copper-tolerance effect in their E. coli experiments. Wagner et al. subsequently identified pteridine ligands in bacterial CutA, reported enhanced copper affinity with pterins, and found decreased copper resistance in E. coli mutants. The studies disagree on the bacterial phenotype. Neither measures a cellular metal response in C. parvum. A pteridine-binding molecular function and a metal-response process therefore remain hypotheses for Cp-CutA1. [2020 study](https://pubmed.ncbi.nlm.nih.gov/32599651/) · [2025 study](https://pubmed.ncbi.nlm.nih.gov/41289401/)

## PAINT coverage

The 2026-08-28 PAINT IBD file records a copper-binding gain at PTN000602692 with two donors, UniProtKB:P69488 and AGI_LocusCode:AT2G33740. QuickGO assigns their copper-binding IDAs to the two papers above. The PANTHER 20 tree places the gain identifier at the family root and includes the E. coli, Arabidopsis and Plasmodium falciparum proteins in SF8. Its 102 leaves include no Q5CX58. The TreeGrafter identifier in the Iowa II GOA row, PTN000602752, does not occur in that tree export. The exact TreeGrafter branch cannot be matched between releases. The root gain still predicts binding for a member anywhere in this family. The project’s taxon audit finds no Iowa II leaf in the PAINT reference set, which explains the missing IBA row. The source audit supplies no family IBD for the metal-response term. [PAINT assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR23419) · [Taxon audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

## Source search

I searched by Q5CX58, cgd6_2410, Cp-CutA1 and Cryptosporidium CutA and checked the primary crystal-structure paper, deposited assembly, and ortholog studies above. Falcon and the Perplexity fallback were unavailable. QuickGO’s display-field request returned HTTP 500. Its plain search and separate TSV export agreed on both annotations, including qualifiers, evidence, source IDs and dates. I used the repository’s converter and seeder with those records and the cached GO labels.

## Donor-site comparison and scope

Q5CX58 and both positive donors share PTHR23419:SF8 within the family covered by the root gain. The locus-specific uncertainty comes from the divergent binding results and incomplete conservation of the proposed bacterial site. Selim et al. reported no detectable Cu2+ binding in their cyanobacterial study. The Arabidopsis result shows that conservation of the three bacterial candidate ligands is unnecessary for all family members to bind copper. [Alignment results](CUTA-bioinformatics/RESULTS.md) · [Selim et al.](https://pubmed.ncbi.nlm.nih.gov/32599651/)

The trimer is a structural assembly. GO:0070207 would assign its formation as a biological process. The solved assembly alone does not establish that claim. UniProt flags the older EAK90138.1 gene model, while 4E98 maps to residues 2–117 of the reviewed Q5CX58 sequence. The primary paper reports precipitation in excess Cu²⁺ in section 3.2. The publication fetcher classifies this paper as publisher-free access and returns an abstract-only cache. [4E98](https://www.rcsb.org/structure/4E98) · [Buchko et al., section 3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4427160/)
