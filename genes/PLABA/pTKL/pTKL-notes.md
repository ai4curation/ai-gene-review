# pTKL notes

## Evidence summary

`pTKL` (`A0A509AIU5`, `PBANKA_0940100`) is a reviewed 1313 aa *Plasmodium
berghei* inactive TKL-family pseudokinase. The only direct GO-annotated paper is
PMID:31148576, which is full text in the local cache. Gnangnon et al. combine
P. falciparum biochemistry with P. berghei localization and genetics: Pf pTKL's
kinase-like domain binds ATP but lacks detectable protein kinase activity, Pf
pTKL's RVxF motifs bind PP1c, its SAM domain binds SERA5, and endogenous
PbpTKL-AID-HA is exported through the parasitophorous vacuole to infected
erythrocytes where it associates with the erythrocyte ghost fraction in
trophozoites.

The protein kinase activity rows are removed. The local PTHR44329 review already
records P. falciparum pTKL as a catalytically inactive member exception to
family-wide `GO:0004672`, and the current PAINT table carries
`GO:0004674`/`protein serine/threonine kinase activity` as an IRD loss on
`PTN008455266`. The `GO:0005524` ATP-binding row is retained as a non-catalytic
pseudokinase property because the recombinant Pf pTKL kinase-like domain binds
ATP directly.

The localization rows split into two confidence tiers. The IDA and SubCell rows
for `GO:0020003` symbiont-containing vacuole and `GO:0030430` host cell
cytoplasm are accepted because the PbpTKL-AID-HA imaging and fractionation show
parasite export and PV retention directly. The SubCell host cell plasma membrane
and host cytoskeleton rows are kept as peripheral synthesis: PbpTKL fractionates
with erythrocyte ghosts, which contain membrane and cytoskeleton, but the paper
does not directly resolve a cytoskeletal ligand or a membrane-facing activity.

## PANTHER and PAINT

A0A509AIU5 maps to `PTHR44329:SF140`, the inactive protein tyrosine kinase pTKL
subfamily. The local PANTHER entry list contains the PLABA accession, but
`just paint-losses PLABA pTKL` reports that A0A509AIU5 is not a PAINT leaf, and
the PLABA taxon receives no terminal IBA rows. The current PAINT snapshot prunes
`GO:0004674` at `PTN008455266` under NCBITaxon:36329, which is P. falciparum
3D7; the candidate PAINT request is to scope the serine/threonine kinase loss to
the Plasmodium pTKL clade so it can cover P. berghei once the PLABA terminal IBA
export gap is fixed.

## Research log

- 2026-12-09: `just deep-research-falcon PLABA pTKL --fallback perplexity-lite`
  failed before writing a provider report because neither the Falcon nor
  Perplexity provider was available in this checkout.
- 2026-12-09: `just fetch-gene-pmids PLABA pTKL` found only PMID:31148576 and
  confirmed it was already present in `publications/`, so no existing
  publication cache was re-fetched.
