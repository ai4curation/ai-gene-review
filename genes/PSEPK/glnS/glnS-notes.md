# glnS curation notes

- Q88IU5 is a reviewed class I glutamine--tRNA ligase with the exact reaction
  tRNA(Gln) + L-glutamine + ATP -> Gln-tRNA(Gln) + AMP + diphosphate
  [source: file:PSEPK/glnS/glnS-uniprot.txt "Reaction=tRNA(Gln) + L-glutamine + ATP"].
- The electronic `glutamyl-tRNA aminoacylation` annotation conflicts with that
  substrate-specific record and was removed.

## 2026-10-26 complete annotation reassessment

GlnS is a cytosolic class-I glutaminyl-tRNA synthetase. It activates glutamine with ATP and transfers it directly to tRNA(Gln), producing the charged tRNA used to decode glutamine codons. This direct route is chemically distinct from GatABC-dependent amidation of Glu-tRNA(Gln).

Exact accession Q88IU5 and KT2440 symbol/locus were checked against the immutable UniProt record and current fetched identity snapshot. All original machine-seeded row fields and order are preserved. Actual Falcon/fallback attempts failed; no provider report was fabricated. Normal publication caching completed; FEBA retrieval was attempted but no data source was reachable.

The target biochemical assignment rests on curated HAMAP/family and site evidence, augmented by the source-specific comparative papers below. No generic family label is treated as a native kinetic assay. Ordinary relationship metadata does not negate a real complex contribution; contributes_to cores explicitly represent shared catalytic work. Integral substrate/cofactor binding and the supported intracellular location are not classified as peripheral solely because they are binding or location. Current QuickGO retires the amino-acid-specific BP terms; original ids/labels remain unchanged and reviews use current supported process replacements.

- PMID:14729703: Native PAO1 uses direct GlnRS and indirect Asn formation; its GatABC also transamidates supplied heterologous Glu-tRNA(Gln) in vitro. Do not infer native KT2440 Gln-transamidation flux from that capacity.
