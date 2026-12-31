# PLABA BP1 notes

## 2026-12-10

- `just fetch-gene PLABA BP1` seeded the P. berghei ANKA berghepain-1 review
  for Swiss-Prot `A0A509APV9`, PlasmoDB locus `PBANKA_1321700`, and PANTHER
  family `PTHR12411`.
- `just fetch-gene-pmids PLABA BP1` confirmed that PMID:28922424 is cached with
  full text in PMC5602738.
- `just deep-research-falcon PLABA BP1 --fallback perplexity-lite` failed
  locally because the Falcon/Edison and Perplexity providers were not available
  in this session; the review therefore uses the cached full text, the
  Swiss-Prot record, the InterPro/PANTHER family metadata and the QuickGO seed.
- Hopp et al. 2017 knocked out `BP1`, expressed C-terminally tagged
  berghepain-1, and found that BP1 is dispensable for mosquito-stage
  development, sporozoite gliding, hepatocyte infection, late liver-stage
  growth, merosome formation and merosome rupture. Injected BP1-KO merosomes
  were much less infectious than controls, and blood-stage BP1-KO parasites
  stayed restricted to reticulocytes while BP1-CON parasites invaded normocytes
  as infection progressed.
- BP1's direct substrate remains unknown. The paper argues for proteolytic
  priming of ligands needed for merozoite infectivity but leaves open whether
  the critical cleavage occurs in late EEFs, hepatic merozoites, blood-stage
  schizonts, or mature erythrocyte entry itself.
- Endogenous BP1-myc is transiently BiP-positive at 33 h in liver-stage
  parasites, then perinuclear from 48-56 h, and does not colocalize with the
  cytosolic HSP70, merozoite-membrane MSP1 or CSP markers. Because this does
  not distinguish ER residence from secretory-pathway transit to a mature
  apical compartment, the UniProtKB-SubCell `GO:0016020` row stays at generic
  membrane and the review does not add a `GO:0005789` ER-membrane row.
- `just paint-losses PLABA BP1` reported that `A0A509APV9` is not a leaf of the
  local PTHR12411 tree, so losses could not be checked. No IRD or IKR was found
  on the BP1 lineage; candidate PAINT follow-up is to add BP1 as a
  `PTHR12411` Plasmodium/falcipain leaf and check whether the ancestral
  `PTN000274640` cysteine-type endopeptidase activity should propagate to
  Plasmodium falcipain-1/berghepain-1. BP1 is still curated by UniProt as EC
  3.4.22.- by similarity to P. falciparum falcipain-1, and PTN000274640 carries
  `GO:0004197` by IBD, supporting the core endopeptidase function once BP1 is
  placed in the PAINT tree.
