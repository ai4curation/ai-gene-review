# CDPK3 notes

## Evidence summary

CDPK3_PLABA (A0A509AFG4; PBANKA_0408200) is a reviewed 554 aa *Plasmodium berghei*
calcium-dependent protein kinase with a serine/threonine kinase domain followed by
four EF-hands. UniProt transfers EC:2.7.11.1, ATP use, Mg2+ use and calcium-dependent
activation from the *P. falciparum* CDPK3 ortholog and TgCDPK3/TgCDPK1, but the
two direct *P. berghei* papers are genetic/phenotypic rather than biochemical.

PMID:16430692 is abstract-only in the repository cache. The abstract states that
CDPK3 is made in ookinetes, that targeted disruption reduces mosquito-midgut
infection by nearly two orders of magnitude, that disruptant ookinetes cannot access
the epithelium through the surface-covering layer, and that they fail to migrate
through artificial gel. Use only those abstract-level claims unless a full-text cache
is added later.

PMID:16796674 is full text in the cache. It used an independent *P. berghei* cdpk3
knockout and episomal complementation to show that the midgut-infectivity defect is
CDPK3-dependent. Its video and aggregate-dispersal assays support a general defect
in productive ookinete gliding, not a defect only at a specialized transition point
at the edge of the mosquito blood meal.

The two primary studies agree that CDPK3 is needed for transmission to the mosquito
midgut, but Siden-Kiamos et al. explicitly disputed the Ishino et al. model that
CDPK3 controlled gel penetration separately from surface movement. Their Discussion
re-scored the movies from Ishino et al. and argued that the mutant instead had a
general productive-gliding defect.

The existing cytoplasm rows are retained as non-core. UniProt cites PMID:16430692
for the cytoplasm line, but the cache is abstract-only and the available local text
does not justify refining cytoplasm to cytosol or to a motility-machine compartment.

## PANTHER / PAINT

A0A509AFG4 maps to PTHR24349, the broad PANTHER serine/threonine protein kinase
family. *P. berghei* is not in the PAINT reference-proteome export set, so there are
no IBA rows to review for this gene. If PAINT curates a calcium-dependent protein
kinase subfamily below the broad kinase root, calcium ion binding, ATP binding and
protein serine/threonine kinase activity would be plausible inherited molecular
functions for CDPK3. The ookinete motility regulation phenotype should not be placed
on the broad PTHR24349 root; the phenotype is too stage- and subfamily-specific.

## Research log

- 2026-12-08: `just deep-research-falcon PLABA CDPK3 --fallback perplexity-lite`
  failed before writing a provider report. Falcon could not find
  `templates/gene_research_go_focused.md`, and the fallback exited because the
  Perplexity provider was unavailable in this checkout.
