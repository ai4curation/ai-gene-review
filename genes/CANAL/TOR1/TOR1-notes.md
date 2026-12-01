# TOR1 notes

## 2026-12-01 review

- `TOR1` is `A0A1D8PHX3`, a Candida albicans SC5314 TrEMBL entry for the
  single Candida target-of-rapamycin kinase. The local UniProt record places it
  in PANTHER `PTHR11139:SF9`, the mTOR/TOR subfamily, and in InterPro
  `IPR026683` for the TOR catalytic domain.

- PTHR11139 is a broad PIKK family. Its `PTN000124197` node safely carries
  protein serine/threonine kinase activity for active PIKKs, but the same node
  also carries nucleus and is seeded by many ATM/ATR/DNA-PK/SMG1 proteins.
  There is no cached Candida localization evidence for nuclear Tor1.

- The TOR-branch PAINT nodes support `TOR complex`, `TORC1 signaling`, and
  `negative regulation of macroautophagy`. I accepted those except for the
  `TORC2 signaling` transfer: `PTN000124328` carries both TORC1 and TORC2, is
  not blocked from fungal Tor paralogs such as S. cerevisiae Tor1, and the
  Candida TOR1 literature here explicitly centers on TORC1.

- Cruz et al. 2001 is abstract-only in the local cache. The abstract is still
  enough to support the drug-target biology: FKBP12 and Tor mutations confer
  rapamycin resistance, and FKBP12-rapamycin binds wild-type Tor1 but not the
  S1972R rapamycin-resistant Tor1 kinase.

- Bastidas et al. 2009 gives the strongest direct Candida support for the
  rapamycin-sensitive TORC1 transcriptional program. Rapamycin down-regulated a
  large translational-machinery cluster and induced nitrogen-catabolite-repressed
  genes; a rapamycin-resistant `TOR1-1/TOR1` strain largely lost the same
  transcriptional effects. The adhesin and hyphal-growth phenotypes are real
  but downstream, so I did not add process rows for them as core functions.

- Lavoie et al. 2010 used rapamycin and a conditional Tor allele while studying
  the Tbf1/Fhl1/Ifh1 ribosomal transcription-factor circuit. CGD annotated its
  TOR1 rows to `rRNA transcription` and `positive regulation of transcription by
  RNA polymerase II`; I marked both over-annotated because Tor1 is the upstream
  kinase target of rapamycin, not a component of either transcriptional
  machinery.

- The Lavoie supplement mentions `TOR2` shutoff, while current Candida
  PathoYeastract/CGD records list `TOR2` as a historical alias of the current
  `TOR1` locus. That wording was not treated as a wrong-gene defect.

- Qi et al. 2022 adds genetic Candida TOR1 perturbation through tetO-regulated
  full-length TOR1 and a truncated allele lacking the eight N-terminal HEAT
  repeats. I used it as support for TORC1 control of nutrient and stress
  responses, and as a warning that Candida Tor1 domain-level regulation is not a
  simple copy of mammalian mTOR.
