# Manual deep research: TOR1

## Summary

Candida albicans `TOR1` encodes a large target-of-rapamycin PIKK-family protein
kinase. It is the organism's single Tor kinase and falls in the conserved
mTOR/TOR subfamily. Its core endogenous role is TORC1 signaling: sensing
nitrogen and other nutrient states, promoting translation and ribosome
biogenesis during favorable growth, and repressing starvation and autophagy
programs until TORC1 is inhibited.

## Primary evidence

- Cruz et al. 2001 established the rapamycin drug-target mechanism in C.
  albicans. The local cache is abstract-only, but that abstract reports that
  `rbp1/rbp1` FKBP12 mutants were rapamycin resistant, that rapamycin promoted
  FKBP12 binding to wild-type Tor1 but not S1972R rapamycin-resistant Tor1, and
  that FKBP12 and TOR mutations conferred resistance to rapamycin and analogs in
  C. albicans [PMID:11600372].

- Bastidas et al. 2009 profiled C. albicans cells treated with 20 nM rapamycin.
  The authors found repression of many genes encoding the translational
  machinery and induction of nitrogen-catabolite-repressed genes, showing a
  conserved Tor1 starvation-like output. In Spider medium, rapamycin also
  induced adhesin genes including `ALS1`, `ALS3`, `HWP1`, and `ECE1`, increased
  Als3 cell-wall signal, and caused Als1/Als3-dependent cell aggregation
  [PMID:19197361].

- Lavoie et al. 2010 studied the ribosomal-protein transcription-factor network
  in C. albicans and S. cerevisiae. Rapamycin treatment down-regulated RP genes
  and produced rapamycin-sensitive H3K9 acetylation changes near RP promoters,
  but the main direct assays were promoter occupancy and transcription-factor
  behavior, not direct Tor1 participation in RNA polymerase I or II
  transcription [PMID:20231876].

- Qi et al. 2022 genetically perturbed the single remaining TOR1 allele by
  placing full-length or N-terminally truncated TOR1 under tetO control. The
  full-length depletion and HEAT-repeat truncation experiments showed that
  Candida TORC1 loss of function perturbs interlocking nutrient, anabolic,
  catabolic, oxidative-stress, cell-wall-stress, heat-stress, and hyphal
  programs [PMID:35687592].

## PAINT and electronic annotations

- PAINT node `PTN000124197` is the broad active-PIKK node. Protein
  serine/threonine kinase activity is appropriate there; nucleus is much less
  safe because the seeds combine TOR proteins with predominantly nuclear
  ATM/ATR/DNA-PK/SMG1 DNA-damage kinases.

- PAINT node `PTN000124327` is a eukaryotic TOR branch that carries cytoplasm,
  TOR complex, negative regulation of macroautophagy, and TOR signaling. Those
  process and complex assertions are consistent with Candida Tor1, although
  cytoplasm is a coarse location.

- PAINT node `PTN000124328` carries both TORC1 and TORC2 signaling. TORC1 is
  well supported by Candida rapamycin and tetO-TOR1 data. The TORC2 transfer is
  not independently supported for C. albicans by the cached literature, and the
  same node is too broad for fungal TOR paralogs with only TORC1 evidence.

## GO review consequences

- Keep the protein Ser/Thr kinase, TOR signaling, TOR complex, TORC1 signaling,
  negative regulation of autophagy/macroautophagy, nitrogen-starvation response,
  ribosome-biogenesis, and rapamycin-response rows.

- Mark `rRNA transcription` and `positive regulation of transcription by RNA
  polymerase II` over-annotated. Rapamycin affects RP transcription and rDNA/RP
  outputs indirectly through TORC1 signaling and the Tbf1/Fhl1/Ifh1 circuit.

- Mark nucleus, vacuole-membrane, plasma-membrane, TORC2, generic
  protein-containing complex binding, and snRNA pseudouridine synthesis
  over-annotated until Candida-local evidence supports them.
