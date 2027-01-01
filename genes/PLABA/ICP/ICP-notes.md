# PLABA ICP notes

## Summary

`ICP` / `PBANKA_0813000` encodes the *P. berghei* falstatin homolog PbICP, a
secreted chagasin-like cysteine protease inhibitor. The 2010 exoerythrocytic
study expressed recombinant full-length PbICP and the C-terminal PbICP-C
domain, showed inhibition of papain, falcipain-2 and cathepsin L but not
cathepsin B, and localized PbICP to sporozoite secretory vesicles, partly to
TRAP-positive micronemes, to extracellular gliding trails, to the host
hepatocyte cytoplasm after invasion, and later to the parasitophorous vacuole
and host cytoplasm during liver-stage development [PMID:20361051].

That paper supports the existing GOA cellular-component rows for extracellular
region and host cell cytoplasm and the UniProt SubCell-derived microneme row. It
also supports missing rows for `GO:0020004` symbiont-containing vacuolar space,
`GO:0004869` cysteine-type endopeptidase inhibitor activity, and `GO:0010951`
negative regulation of endopeptidase activity. QuickGO shows that the
SubCell-derived `GO:0030133` transport vesicle row is not a parent of the
microneme row and is a constitutive-secretory-pathway term, so PbICP's broader
secretory-vesicle UniProt statement fits `GO:0099503` secretory vesicle better.
The later structure paper is abstract-only in our cache but confirms that the
PbICP C-terminal inhibitory domain forms a chagasin-like fold in complex with
falcipain-2 [PMID:21742259].

Boysen and Matuschewski then disrupted `icp` in *P. berghei* and found that
blood infection, oocyst formation and sporogony proceeded, but hemocoel
sporozoites failed to sustain continuous gliding motility, did not invade
salivary glands productively, could not infect cultured hepatoma cells or mice,
and had enhanced cleavage of the circumsporozoite protein in immature midgut
sporozoites [PMID:24281719]. Those data place the cysteine-protease inhibitor
activity in the sporozoite-transmission program but do not identify the direct
target protease.

PMID:20361051 also tests host-cell-death protection by expressing PbICP-C in
HepG2 cells before peroxide or camptothecin challenge. That shows that the
PbICP inhibitory domain can protect mammalian cells in a heterologous assay, but
does not establish that parasite-delivered PbICP directly modulates hepatocyte
apoptosis during infection, so no host-apoptosis BP row is proposed.

## PANTHER and PAINT

PbICP has Pfam `PF12628` / Inhibitor_I71 and InterPro `IPR024321` /
Prot_Inh_falstatin cross-references in UniProtKB, but no PANTHER family. `just
paint-losses PLABA ICP` reports:

> No PANTHER family in ICP-uniprot.txt; losses not checked.

The candidate PANTHER follow-up is to add a Plasmodium falstatin/ICP family
before PAINT can represent the cysteine-protease inhibitor activity or
sporozoite/liver-stage locations on a PTN node. *P. berghei* ANKA is also
absent from the GO/PANTHER reference-taxon set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`, so PLABA terminal IBAs
would still require adding `PLABA` to the PAINT export set after a family
exists.
