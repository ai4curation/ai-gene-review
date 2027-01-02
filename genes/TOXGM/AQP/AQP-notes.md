# AQP notes

- AQP is the reviewed Swiss-Prot entry `A0A125YZH9` (`AQP_TOXGM`) for the
  Toxoplasma gondii ME49 aquaglyceroporin encoded by `TGME49_215450`;
  UniProt places it in the MIP/aquaporin family and in PANTHER
  `PTHR45665:SF9` [source: file:TOXGM/AQP/AQP-uniprot.txt "PANTHER; PTHR45665:SF9; AQUAPORIN-8; 1."].
- Automated deep research was unavailable in this runtime: the Falcon provider
  failed because `agentapi` was not on `PATH`, and the Perplexity-lite fallback
  provider was also unavailable. No `AQP-deep-research-*.md` provider file was
  generated; this review uses the cached primary papers, the UniProt record and
  the local PANTHER/PAINT extract directly.
- `just fetch-gene TOXGM AQP` seeded 22 GOA rows and cached the three GOA PMIDs.
  `just fetch-gene-pmids TOXGM AQP` confirmed that PMID:14675763,
  PMID:16889642 and PMID:20398214 were already cached and did not re-download
  them.
- The two transporter papers are abstract-only in the local publication cache.
  PMID:14675763 identifies TgAQP as a bifunctional water/glycerol pore
  [source: PMID:14675763 "We established that the Toxoplasma aquaporin protein is a bifunctional membrane pore with intermediate water and high glycerol permeability."]. PMID:16889642 establishes the later ammonia result for
  TgAQP and related protozoan aquaglyceroporins [source: PMID:16889642 "Ammonia permeability was similarly established for the aquaglyceroporins from Toxoplasma gondii and Trypanosoma brucei."]. Exact urea, sugar-alcohol and
  methylamine/methylammonium support is therefore anchored to the reviewed
  UniProt `CC:FUNCTION` and `CC:CATALYTIC ACTIVITY` statements rather than to
  uncached figure/table text.
- PMID:20398214 localized TgAQP1 to the plant-like vacuole by overexpression
  and marker co-localization [source: PMID:20398214 "Further analysis using TgAQP1 overexpressing cells and the affinity purified antibody for TgAQP1 showed that the T. gondii aquaporin co-localized with both TgCPL (Fig. 4B) and TgVP1 (Fig. 4C) at the site of a large vacuolar structure as visualized by DIC microscopy."]. I accepted `GO:0005774 vacuolar membrane` for both the
  direct IDA row and the UniProtKB-SubCell row.
- I kept the water, glycerol, urea and polyol rows as AQP's direct activities
  and processes, and split them into separate `core_functions` so the high
  glycerol permeability and Swiss-Prot-curated urea/polyol conductance are not
  hidden under a single water-channel entry. The urea rows stay at
  `GO:0015204 urea transmembrane transporter activity` because the
  abstract-only transporter papers and Swiss-Prot catalytic line support urea
  flux but not enough TgAQP-specific channel mechanism to justify `GO:0015265`
  in this review.
- The `GO:0019755 one-carbon compound transport` ARBA row was kept as
  non-core: UniProt's methylamine/methylammonium statement supports a
  carbon-containing side permeability, while the 2006 paper's ammonia result is
  not itself a one-carbon-compound claim. I did not add `GO:0008519 ammonium
  channel activity` because the TgAQP support for ammonia is abstract-only.
- The InterPro and electronic generic rows were treated as true ancestors:
  `GO:0015267 channel activity`, `GO:0055085 transmembrane transport`,
  `GO:0005737 cytoplasm` and `GO:0016020 membrane` are all entailed by the
  accepted water/glycerol/urea/vacuolar-membrane functions but are too general
  to carry as the main statements.
- `just phylo TOXGM AQP` could not run because this checkout lacks
  `.cache/panther_release/PANTHER19.0.sqlite`. `just paint-losses TOXGM AQP`
  could inspect the small local family cache and reported that `A0A125YZH9` is
  not a leaf of the PTHR45665 tree and that there is no IRD or IKR loss on this
  gene lineage. The committed `PTHR45665-paint.tsv` table already has
  eukaryotic IBD rows for `GO:0015250 water channel activity`,
  `GO:0006833 water transport` and `GO:0016020 membrane`, so I recorded a
  candidate question asking whether TOXGM is missing terminal IBA rows because
  of TreeGrafter/PAINT leaf coverage or export. The two PANTHER-backed IEA
  reasons now spell out that the GOA rows cite PTN009181498 whereas the local
  PAINT evidence available in this checkout is the upstream PTN002318122 IBD
  node.
- The open wet-lab question about the in vivo flux split across water,
  glycerol, urea, ammonia, methylamine/methylammonium and other small neutral
  solutes is now recorded as a BIOLOGY knowledge gap.
