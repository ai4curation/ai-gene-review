# CDPK5 review notes

## Inputs

- `just fetch-gene PLABA CDPK5` initialized the review from the UniProt/GOA
  snapshot for `A0A509AQE6` and found one experimental reference,
  PMID:32866196.
- `just fetch-gene-pmids PLABA CDPK5` reported that PMID:32866196 was already
  present in `publications/` and did not need to be fetched.
- `just deep-research-falcon PLABA CDPK5 --fallback perplexity-lite` could not
  run because the configured research backend offered only `claude_code` in
  this environment and the fallback provider resolved to the unavailable
  `perplexity` provider.
- `just paint-losses PLABA CDPK5` reported that `A0A509AQE6` is present in
  `PTHR24349` but is not a leaf of the cached PAINT tree, so no lineage-specific
  IRD/IKR losses were available to inspect.

## Evidence synthesis

Govindasamy and Bhanot 2020 is full text in the local cache. They tagged the
endogenous P. berghei `PBANKA_1351500` locus with AID-HA, confirmed auxin
depletion of CDPK5-aid-HA in the relevant stages, and measured:

- CDPK5-aid-HA expression in sporozoites, late 65 h liver stages and the
  periphery of released merosomes/detached cells.
- Loss of uninterrupted circular gliding after sporozoite CDPK5 depletion.
- Roughly 50% lower invasion of HepG2 cells by CDPK5-depleted sporozoites, with
  no detectable loss of cell traversal.
- Fewer merosomes after liver-stage CDPK5 depletion starting at 48 h
  post-infection.
- A 24 h blood-infection delay from intact CDPK5-depleted merosomes that was
  largely rescued by mechanically rupturing the merosomes before injection.

That paper supports the existing `GO:2000147` positive-regulation-of-motility
IMP row and a new `GO:0035891` exit-from-host-cell row for merosome egress from
infected HepG2 cells. The paper is appropriately cautious that the
CDPK5-dependent merosome-rupture model is consistent with, but not proven by,
the intact versus ruptured merosome assays.

The molecular-function rows are by InterPro, EC and ISS, but the UniProt feature
table records the expected CDPK architecture: a kinase domain, a junction domain
and four EF-hand domains. PANTHER has `GO:0009931` calcium-dependent protein
serine/threonine kinase activity at `PTN000681419` with P. falciparum CDPK5 as
one IBD seed. The blank subfamily column for P. falciparum CDPK5 in
`PTHR24349-entries.csv` is therefore only a subfamily-assignment gap, while
P. berghei CDPK5 is absent from the cached PAINT leaf set. The `GO:0009931` row
is a candidate PAINT gain if P. berghei CDPK5 can be placed, not a missing
QuickGO export for the current leaf.

The cellular-component rows are all transfers from P. falciparum CDPK5. I kept
the microneme-membrane row as non-core because it is tied to the PfCDPK5
blood-stage microneme-secretion/merozoite-egress mechanism, kept the
plasma-membrane rows as non-core because the direct P. berghei
merosome-periphery signal did not identify a membrane, and kept the propagated
cytoplasm rows as non-core because they do not resolve a cytosolic or other
cytoplasm-child pool.
