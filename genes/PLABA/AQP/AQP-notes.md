# AQP notes

## 2026-12-10

- `just fetch-gene PLABA AQP` seeded the Plasmodium berghei ANKA AQP review for
  Swiss-Prot `A0A509APT1`, PlasmoDB locus `PBANKA_0915600`, and PANTHER family
  `PTHR43829:SF9`.
- `just deep-research-falcon PLABA AQP --fallback perplexity-lite` failed
  locally because the Falcon/Edison and Perplexity providers were not available
  in this session; the review instead uses the cached primary papers, the
  Swiss-Prot record and the existing PTHR43829 family review.
- PMID:17284593 is cached as abstract-only. The review therefore quotes only its
  abstract for blood-stage PbAQP localization, water/glycerol permeability and
  PbAQP-null glycerol-uptake phenotypes, and defers to the UniProtKB
  `CC:FUNCTION` / `CC:CATALYTIC ACTIVITY` curation for the urea rows that
  UniProt traces to the 2007 full text.
- PMID:29330527 is cached with full text and directly supports
  plasma-membrane PbAQP in liver-stage merozoites, defective glycerol uptake in
  PbAQP-null hepatic merozoites, reduced glycerol incorporation into
  phosphatidylcholine and slower liver-stage replication.
- The PTHR43829 family review already covers the aquaglyceroporin family.
  PAINT nodes `PTN000440994` and `PTN000440995` would propagate glycerol channel
  activity, glycerol transmembrane transport, water channel activity and water
  transport to Plasmodium AQPs; `just paint-losses PLABA AQP` did not find an
  IRD or IKR loss on the local PbAQP lineage, although `A0A509APT1` was not a
  leaf in the local tree and therefore no exact-leaf loss check was possible.
- PbAQP has non-canonical NLA and NPS motifs at the two canonical NPA pore
  positions, matching its directly measured aquaglyceroporin permeability for
  both water and glycerol.
- Candidate PAINT follow-up: add `A0A509APT1` as a P. berghei leaf in the
  PTHR43829:SF9 Plasmodium/protist aquaglyceroporin branch, and check whether
  the vertebrate-seeded, locally unresolved `PTN000441001` urea transporter
  node should be extended or paralleled with a Plasmodium urea-permeability node
  seeded by PbAQP/PfAQP direct assays.
