# P. berghei P52 / PBS36P notes

## Working summary

P52/PBS36P is a reviewed P. berghei 6-cys protein on the sporozoite surface.
Its GOA rows are the same two UniProtKB-SubCell locations as P36,
`GO:0005886` plasma membrane and `GO:0009986` cell surface.

Ishino et al. 2005 [PMID:16313615] identify Pbs36p and Pbs36 as the two
Plasmodium 6-cys proteins needed for productive hepatocyte infection. The
cached record is abstract-only, so the full localization and GPI-anchor
passages curated by UniProt are not available here.

The P36p single-mutant PNAS paper [PMID:16103357] is also abstract-only in
the local cache. Its abstract says P36p-deficient sporozoites can still infect
and traverse hepatocytes but abort during development within the hepatocyte.
Ploemen et al. 2012 [PMID:23227206] extends that picture for p52/p36 double
mutants: most abort soon after invasion, while a minority develop without an
apparent parasitophorous vacuole membrane.

## Curation decisions

- Accept the two existing IEA SubCell rows on the curated Swiss-Prot
  sporozoite-surface and GPI-anchor statements.
- Add `GO:0009897` external side of plasma membrane by IC. P52 has a signal
  peptide plus a predicted GPI-anchor amidated serine, and the mature protein
  is curated as a sporozoite surface/cell-membrane protein.
- Do not add `GO:0046718` symbiont entry into host cell. The P36p single
  mutant can still infect and traverse hepatocytes; the molecular activity is
  more specific to productive liver-stage development than to host-cell entry
  itself.

