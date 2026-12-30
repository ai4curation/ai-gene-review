# HNV1 curation notes

## Evidence checked

- `just fetch-gene CANAL HNV1` created the UniProt and GOA seed for A0A1D8PES5 on 2026-12-05.
- The GOA seed contains two CGD ND root rows and two CGD IMP rows from Yang et al. 2025: `GO:0034599` cellular response to oxidative stress and `GO:0050709` negative regulation of protein secretion.
- The CGD GOA rows date the two Yang et al. IMP rows to 2025-07-08 and the MF/CC ND rows to 2026-01-28, after the HNV1 paper had already been curated.
- Deep research was attempted with `perplexity-lite`, but the configured provider was unavailable; no provider research artifact was created.
- The cached Yang et al. record is abstract-only. It reports that HNV1 was previously uncharacterized, that HNV1 is induced by HU, MMS, and H2O2, and that deleting HNV1 increased oxidative-stress resistance and hypervirulence.
- An exact PubMed title/abstract query on 2026-12-05 for `"HNV1"`, `orf19.4872`, `orf19.12336`, `CAALFM_C110050WA`, `C1_10050W_A`, `CAL0000187748`, and `A0A1D8PES5` found only PMID:40484102.
- No direct molecular-function assay was found in the cached Yang et al. record, the HNV1 UniProt record, or the fetched GOA seed.
- No endogenous localization assay or specific active compartment for Hnv1 was found in the cached Yang et al. record, the UniProt record, or the fetched GOA seed.

## Review decisions

- `GO:0034599` is accepted at CGD's broad oxidative-stress response level. The accessible Yang et al. abstract supports an oxidative-stress role, but it does not say enough to replace the row with a signed `regulation of response to oxidative stress` term.
- `GO:0050709` is accepted. The abstract describes Hnv1 as suppressing extracellular protease secretion but then describes SAP4/SAP5/SAP6 upregulation as the mechanism; because those genes encode the secreted proteases, the clause is internally inconsistent about direction. CGD's signed IMP term and UniProt's independently curated FUNCTION statement both choose negative regulation, so the review follows them pending full-text review.
- Hnv1 has no PANTHER family in the UniProt record and no PAINT/IBA rows to review.
- The UniProt `FT SIGNAL 1..28` prediction is not enough for a cellular-component annotation because it predicts secretory entry rather than a mature active compartment.
- The HNV1 UniProt record's lone signature match is `DR   PROSITE; PS51257; PROKAR_LIPOPROTEIN; 1.`. This profile describes a prokaryotic lipoprotein lipid-attachment site, and its target cysteine would be Hnv1 Cys26 inside the predicted signal peptide rather than a mature fungal molecular activity, so it does not close the MF gap.
