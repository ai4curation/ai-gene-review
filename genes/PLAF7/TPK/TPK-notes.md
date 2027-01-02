# Thiamine activation by PfTPK

UniProtKB C0H556 identifies the 3D7 locus PF3D7_0924300. Eschbach et al. identified the species and distinguished the parasite protein from the recombinant enzyme. The cached abstract does not identify an isolate, expression host or construct boundaries. [PMID:17132104](https://pubmed.ncbi.nlm.nih.gov/17132104/)

> The human malaria parasite P. falciparum expresses an N-terminally extended pyrophosphokinase throughout the entire erythrocytic life cycle, which was analysed by Northern and Western blotting. The recombinant enzyme shows a specific activity of 27 nmol min(-1) mg(-1) protein and specificity for thiamine with a K(m) value of 73 microM, while thiamine monophosphate is not accepted.

## Compartment

Immunofluorescence supports the cytosol annotation. [PMID:17132104](https://pubmed.ncbi.nlm.nih.gov/17132104/)

> To verify the location of the parasite TPK within the cell, immunofluorescence analyses were performed. Co-staining of PfTPK with a GFP marker visualised its cytosolic localisation.

The earlier apicoplast annotation cites the PATS sequence classifier. It supplies no direct evidence of an apicoplast pool of PfTPK. [PMID:11738814](https://pubmed.ncbi.nlm.nih.gov/11738814/)

> A novel prediction system (PATS, predict apicoplast-targeted sequences) was developed based on various sequence features, yielding a Matthews correlation coefficient of 0.91 (97% correct predictions) in a 40-fold cross-validation study.

## PAINT and thiamine salvage

All 11 saved QuickGO rows matched the live records for C0H556 on 2026-12-26, including qualifiers and WITH/FROM identifiers. Four IBAs place the 3D7 recipient PTN001006972 in PTHR13622:SF8 under the eukaryotic speciation node PTN000341466. The activity and cytosol donors span both daughter branches. The diphosphate biosynthesis donors all lie on the opisthokont branch. The parasite assay above provides independent evidence for this latter transfer. [Gene tree and alignments](TPK-phylo.yaml) · [PAINT assertions](../../../interpro/panther/PTHR13622/PTHR13622-paint.tsv)

The sole salvage seed, fission-yeast Tnr3, carries a fused Nudix domain. Its assay addressed hydrolysis of damaged vitamers. [PMID:23834287](https://pubmed.ncbi.nlm.nih.gov/23834287/)

> A distinctive Nudix domain fused to Tnr3 (thiamin diphosphokinase) in Schizosaccharomyces pombe was evaluated as a candidate for these functions. […] Supporting this prediction, recombinant Tnr3 and its Saccharomyces cerevisiae, Arabidopsis and maize Nudix homologues lacked thiamin monophosphate phosphatase activity, but were active against ThDP, and up to 60-fold more active against diphosphates of the toxic thiamin degradation products oxy- and oxo-thiamin.

Candidate PAINT request: revisit GO:0036172 on PTN000341466. GO defines this process by production of free thiamine from derivatives. The parasite kinase consumes free thiamine, and the yeast study supplies no evidence for regeneration by the parasite kinase. The separate GO:0009229 assertion captures cofactor synthesis. [GO definition](https://www.ebi.ac.uk/QuickGO/term/GO:0036172) · [Family assessment](../../../interpro/panther/PTHR13622/PTHR13622-review.yaml)

## Electronic process mappings

The InterPro family identifies the substrate-specific kinase. One sufficient ARBA00028583 condition set requires IPR006282, IPR007371 and PTHR13622, all present in C0H556. These inputs identify the reaction that refines the two broad metabolic process rows to thiamine diphosphate biosynthesis. [Mapping inputs](TPK-mappings.txt) · [UniProt domain assignments](TPK-uniprot.txt) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)
