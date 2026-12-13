# PLABA G37 notes

## Summary

G37 / `PBANKA_0603300` encodes the *P. berghei* sexual-stage protein
`A0A509AET3` / `PBG37_PLABA`. Liu et al. selected the locus from a Plasmodium
conservation, signal-peptide, transmembrane-region and gametocyte-expression
screen and characterized it as a seven-pass sexual-stage protein present in
gametocytes, zygotes and lower-abundance ookinetes [PMID:29866905].

The same study fractionated gametocyte proteins, localized the extracellular
N-terminal region of Pbg37 by immunofluorescence, and knocked out `pbg37`.
Surface staining on gametes and zygotes and the plasma-membrane fractionation
support the existing plasma-membrane rows. The knockout produced fewer mature
male gametocytes and impaired microgametocyte exflagellation, so the existing
`GO:0048232` male gamete generation row is a direct mutant-phenotype annotation
to the core developmental process [PMID:29866905].

The in-vitro fertilization, zygote-to-ookinete and mosquito-oocyst phenotypes
were not added as extra biological-process rows in this pass. Full text shows
that these phenotypes could arise from the earlier male gametocyte and
fertilization defects, and the antibody-blocking experiments did not establish a
separate zygote-to-ookinete role for the gene product itself [PMID:29866905].

## PANTHER and PAINT

G37 has Pfam `PF29586` / PBG37_TM and InterPro `IPR062438` / PBG37
cross-references in UniProtKB, but no PANTHER family. `just paint-losses PLABA
G37` reports:

> No PANTHER family in G37-uniprot.txt; losses not checked.

The candidate PANTHER follow-up is to add a Plasmodium G37 family before any
PAINT curation can represent G37 membrane localization or the male
gamete-generation phenotype on a PTN node. *P. berghei* ANKA is also absent from
the GO/PANTHER reference-taxon set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`, so PLABA terminal IBAs
would still require adding `PLABA` to the PAINT export set after a family exists.
