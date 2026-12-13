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
This conflicts with Ishino et al. 2005 [PMID:16313615], whose abstract says
p36p-null and p36-null sporozoites cannot commit to infection and continue to
traverse hepatocytes.

Ploemen et al. 2012 [PMID:23227206] extends that picture for p52/p36 double
mutants: most abort soon after invasion, while a minority develop without an
apparent parasitophorous vacuole membrane.

van Dijk et al. 2010 [PMID:20386715] has full text in
`publications/PMID_20386715.md`; it records that p36p transcription is
sporozoite-exclusive, unlike p36.

An attempted Perplexity-lite deep-research run failed because that provider is
not configured in this checkout. The curation in this PR is therefore limited
to the Swiss-Prot records and the cached PMID:16313615, PMID:16103357,
PMID:20386715 and PMID:23227206 records. Manual search found later, uncached
work on P36 host-receptor usage and the P36/P52 complex, so the MF knowledge
gap here is intentionally limited to the direct P. berghei activity or complex
left unresolved by the cached local evidence.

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
- Do not add `GO:0085017` entry into host cell by a symbiont-containing vacuole.
  The P36/P52 phenotypes suggest defective productive invasion or PVM formation,
  but the participation of P52 in that membrane-remodeling step is still not
  resolved. BP1, RH2b and RIPR are not controlling because their perturbation
  phenotypes directly score erythrocyte invasion, whereas P36/P52's accessible
  local evidence conflicts over whether the block is before entry or after
  hepatocyte infection; PF12 is weaker because it only had localization.
