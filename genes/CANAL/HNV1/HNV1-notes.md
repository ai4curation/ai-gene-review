# HNV1 curation notes

## Evidence checked

- `just fetch-gene CANAL HNV1` created the UniProt and GOA seed for A0A1D8PES5 on 2026-12-05.
- The GOA seed contains two CGD ND root rows and two CGD IMP rows from Yang et al. 2025: `GO:0034599` cellular response to oxidative stress and `GO:0050709` negative regulation of protein secretion.
- Deep research was attempted with `perplexity-lite`, but the configured provider was unavailable; no provider research artifact was created.
- The cached Yang et al. record is abstract-only. It reports that HNV1 was previously uncharacterized, that HNV1 is induced by HU, MMS, and H2O2, and that deleting HNV1 increased oxidative-stress resistance and hypervirulence.
- No direct molecular-function assay was found in the cached Yang et al. record, the HNV1 UniProt record, or the fetched GOA seed.
- No endogenous localization assay or specific active compartment for Hnv1 was found in the cached Yang et al. record, the UniProt record, or the fetched GOA seed.

## Review decisions

- `GO:0034599` is accepted at CGD's broad oxidative-stress response level. The accessible Yang et al. abstract supports an oxidative-stress role, but it does not say enough to replace the row with a signed `regulation of response to oxidative stress` term.
- `GO:0050709` is accepted. The abstract describes Hnv1 as suppressing extracellular protease secretion, and the GO cache has no narrower extracellular-protease secretion child for the available evidence.
- Hnv1 has no PANTHER family in the UniProt record and no PAINT/IBA rows to review.
- The UniProt `FT SIGNAL 1..28` prediction is not enough for a cellular-component annotation because it predicts secretory entry rather than a mature active compartment.
