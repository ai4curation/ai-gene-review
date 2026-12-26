# RPL12 annotation decisions

## Large-subunit assignment

The eEF2-bound human 80S structure 4V6X maps chain CK to RPL12. The higher-resolution human 80S structure 8YOO maps chain Lt to P30050. The 4UG0 entry accompanying the 2015 human 80S paper does not assign a chain to P30050, so membership in that complex is independently corroborated by 4V6X and 8YOO. [Source](https://www.rcsb.org/structure/4V6X)

In the human 8YOO cytosolic large subunit, RPL12 chain Lt Arg16 NH1 lies 2.48 Å from the O6 atom of 28S rRNA G1975 on chain L5. [Source](https://www.rcsb.org/structure/8YOO)

Canonical RPL12 contains Ser38. The splice product P30050-2 lacks residues 38–70. The measured Ser38 phosphorylation and its mitotic effects therefore concern the protein containing this segment. [Source](https://pubmed.ncbi.nlm.nih.gov/30220558/)

## Evidence for annotation refinements

The primary-workbook identification and its assay-specific interpretation are recorded in the [capture table](../../../interpro/panther/PTHR11661/rna_capture.tsv).

The RPL12 exosome annotation carries part_of(CL:0000639), a basophil cell of the anterior pituitary. The primary study explicitly analyzed B-cell-derived exosomes. The experiment supports the exosome location in a B-cell context. [Source](https://pubmed.ncbi.nlm.nih.gov/20458337/)

The muscle-force study perturbed RPL3L in mice. Its striated muscle contraction annotation appears on the human muscle 60S complex and 45 constituent gene products in the same ComplexPortal release. [Source](https://pubmed.ncbi.nlm.nih.gov/34081545/)

The myoblast experiment linked impaired cell fusion to RPL3L expression. The same negative-regulation term was attached to the muscle 60S complex and 45 constituent gene products on the same date. [Source](https://pubmed.ncbi.nlm.nih.gov/26684695/)

The male germ-cell ribosome study identified RPL39L and tested a specialized particle in mice. ComplexPortal projected spermatogenesis to the germ-cell 60S complex and 44 constituent genes on the same date. [Source](https://pubmed.ncbi.nlm.nih.gov/36517592/)

The 5.0 Å human model 4V6X assigns the full 163-residue canonical sequence to chain CK. The 2.0 Å model 8YOO resolves canonical residues 7–87 and 104–163 in chain Lt, including the segment absent in P30050-2. Both model Ser38. The phosphorylation-dependent translation annotation identifies P30050-1 on the strength of the mitotic phosphoproteomics study. A modeled serine alone cannot establish its phosphorylation state. [4V6X](https://www.rcsb.org/structure/4V6X) · [8YOO](https://www.rcsb.org/structure/8YOO) · [Mitotic phosphorylation study](https://pubmed.ncbi.nlm.nih.gov/30220558/)

## RNA capture and the bound RNA in the human particle

Baltz Table S1 row 667 identifies RPL12 in class II. The enrichment identifies the protein and leaves its crosslinked RNA unspecified. [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “Application to a human embryonic kidney cell line identified close to 800 proteins.”

The 8YOO coordinates directly resolve RPL12 against cytosolic 28S rRNA. [PMID:38942792](https://pubmed.ncbi.nlm.nih.gov/38942792/) “Here, we present cryo-EM structures of tigecycline-bound human mitochondrial 55S, 39S, cytoplasmic 80S and yeast cytoplasmic 80S ribosomes.” [Atom contacts](../../../interpro/panther/PTHR11661/rna_contacts.tsv)
