# PLABA ACT2 Notes

## 2026-12-12

- `just fetch-gene PLABA ACT2` seeded the P. berghei ANKA actin II review for
  Swiss-Prot `Q4YU79`, PlasmoDB locus `PBANKA_1030100`, and PANTHER family
  `PTHR11937`.
- `just deep-research-falcon PLABA ACT2 --fallback perplexity-lite` could not
  generate provider research in this environment: the Falcon stack reported a
  missing `agentapi` module, and the Perplexity Lite fallback exited nonzero. I
  therefore used this manual notes file to summarize the cached papers.
- The direct male-gametocyte genetics paper, `PMID:21790945`, is cached as
  abstract-only. The abstract verifies that deleting `actin2` leaves asexual
  blood stages viable but specifically inhibits male gametogenesis after
  mosquito uptake: DNA replication and axoneme assembly proceed, while egress
  from the host erythrocyte and axoneme motility fail. Because the cache lacks
  the full text, I quoted UniProtKB's curated `CC:SUBCELLULAR LOCATION` text
  rather than the paper for the pre-activation cytoplasm and post-activation
  perinuclear-ring localization details.
- `PMID:24471657` is also cached as abstract-only. The abstract directly
  supports a maternal ACT2 role in ookinete formation and in oocyst sporogony
  in the mosquito midgut, and reports that replacing ACT2 with ACT1 only
  partially complements male gametogenesis.
- `PMID:24743229` is cached with full text. It solved the P. berghei ACT2
  Ca-ATP monomer structure, measured P. berghei ACT2 phosphate release, showed
  that purified P. berghei ACT2 forms much longer filaments than P. falciparum
  actin I under the same in-vitro polymerization conditions, and showed that
  wild-type ACT1 cannot fully replace ACT2 for exflagellation whereas an ACT1
  chimera with a canonical D-loop gives a stronger rescue.
- `PMID:31199804` is cached with full text. It independently measured PbActII
  phosphate-release rates under calcium, magnesium and magnesium/potassium
  conditions while dissecting ATP hydrolysis and phosphate release in PfActI.
- ACT2 maps to PANTHER `PTHR11937`, which has ancestral PAINT IBDs for
  `GO:0005200 structural constituent of cytoskeleton` and `GO:0015629 actin
  cytoskeleton`, but Q4YU79 is not a leaf in the local PAINT tree. `just
  paint-losses PLABA ACT2` therefore could not check losses on an ACT2 lineage
  and found no IRD or IKR. The candidate PANTHER follow-up is to add
  Plasmodium actin I and actin II leaves to the current PTHR11937 tree and
  inspect whether those structural and actin-cytoskeleton annotations should
  propagate to parasite ACT2.
