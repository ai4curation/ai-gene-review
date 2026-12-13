# CSP notes

## Deep research

`just deep-research-falcon PLABA CSP --fallback perplexity-lite` did not
produce a provider research file in this checkout because the Falcon and
Perplexity Lite providers were not available; only the `claude_code` provider
was listed by the wrapper. I therefore used the cached GOA-driven primary
papers and the Swiss-Prot record directly.

## Literature

Wang et al. tested CSP C-terminal anchoring in mosquito oocyst sporogony. Their
abstract reports that removing the GPI-addition sequence left CS-DeltaGPI in the
oocyst cytoplasm, replacing the GPI signal with TRAP transmembrane sequences
placed CS-TM1 and CS-TM2 on the oocyst plasma membrane, and all three alleles
lost sporozoite budding and development. The AIGR cache is abstract-only for
PMID:16207248, so the review does not quote full-text Results or Methods from
this paper.

Coppi et al. 2005 showed that P. berghei CSP is proteolytically cleaved by a
parasite papain-family cysteine protease, that cleavage occurs on the
sporozoite surface at target-cell contact, and that cysteine-protease
inhibitors block productive invasion while leaving migration through cells
detectable [PMID:15630135]. This paper supports the surface localization rows
and the rows tying CSP processing to hepatocyte entry.

Coppi et al. 2007 showed that highly sulfated hepatocyte HSPGs switch rodent
malaria sporozoites from migration to productive invasion and that this switch
is accompanied by cleavage of the sporozoite major surface protein
[PMID:18005753]. The AIGR cache is abstract-only; UniProt identifies the major
surface protein as CSP in this context, and I used only the abstract text for
paper quotes.

Coppi et al. 2011 separated the P. berghei CSP conformation and invasion
phenotypes with endogenous replacement alleles. Deleting region I impaired CSP
cleavage and caused an approximately fivefold loss of productive Hepa1-6
invasion, whereas deleting the N-terminal third left the C-terminal TSR
constitutively exposed, increased oocyst sporozoite numbers but caused a large
salivary-gland colonization defect, and strongly reduced mammalian infection
after intradermal inoculation [PMID:21262960].

Yoshida et al. 1980 predated CSP cloning but identified the protective P.
berghei Pb44 antigen on the surface membrane of sporozoites and showed that
antibodies to Pb44 abolished sporozoite infectivity [PMID:6985745]. The AIGR
cache is abstract-only; later CSP papers and the P. berghei UniProt record
identify 3D11 as a CSP repeat-region antibody from this work.

## Orthologs and PANTHER/PAINT

`P23093` (`PBANKA_0403200`) has InterPro cross-references for the Plasmodium
circumsporozoite protein family and the TSP1 repeat, but has no PANTHER family
cross-reference in UniProtKB release 2026_04. `just paint-losses PLABA CSP`
therefore reports no PANTHER family in `CSP-uniprot.txt`.

A candidate PAINT request is to create a Plasmodium CSP family covering the
orthologous circumsporozoite proteins so that the experimentally grounded
GPI-anchored surface, mosquito-oocyst development, host-cell adhesion and
vacuolar hepatocyte-entry annotations can be placed on PTN nodes. As noted in
the eukaryotic-pathogen export-gap survey, P. berghei ANKA is not exported as a
current PAINT reference taxon, so the PLABA terminal would also need export
coverage before P. berghei CSP could receive IBA annotations.
