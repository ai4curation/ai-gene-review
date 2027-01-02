# sea-2 notes

- Identity/sign: sea-2 (K10G6.3, chromosome II, UniProtKB:A0A0K3AUE4, reviewed) is an
  autosomal signal element (ASE), not an X-signal element: it activates xol-1
  transcription dose-dependently, cumulatively with sea-1 and opposing the XSEs
  sex-1/ceh-39/fox-1 [source: PMID:23666922 "Together, these results show that sea-2 is an ASE that counters the action of XSEs to promote the male fate"]. Last cloned signal
  element added to the nematode_sex_determination module on PR #8406; sea-3 remains
  uncloned and sex-2 partially characterized.
- Core MF judgement: transcription coactivator activity (GO:0003713), not DNA-binding
  transcription activator activity (GO:0001228, asserted for SEA-1). SEA-2 associates
  with xol-1 in vivo at multiple sites [source: PMID:23666922 "These data show that SEA-2 associates with xol-1 directly or indirectly via multiple sites throughout the gene"]
  but purified SEA-2 failed xol-1 EMSA [source: PMID:23666922 "We were unable to detect binding to any of the 300-bp probes"]. Zinc finger 1 binds DNA in vitro non-specifically
  (UniProt DOMAIN, PMID:21471153), which does not establish sequence-specific binding.
- IBA family PTHR46007 is MED15/GAL11: mediator complex (GO:0016592) REMOVE because
  worm MED15 is MDT-15 [source: PMID:16651656 "identification of MDT-15, a subunit of the C. elegans Mediator complex"]; phylo run, root node PTN008702713 at Eukaryota,
  11 steps/3 duplications, mostly paralog seeds. Coactivator and positive-regulation
  IBA rows ACCEPT on direct worm evidence with the adverse tree quoted.
- Second core: ss/ds RNA binding (zinc fingers 1 and 5, EMSA, not sequence specific)
  post-transcriptionally repressing lin-28 [source: PMID:21471153 "controls developmental timing in C. elegans larvae by regulating expression of the heterochronic gene lin-28 at the post-transcriptional level"]; heterochronic, negative regulation of gene
  expression and adult lifespan ACCEPT, response to heat MARK_AS_OVER_ANNOTATED
  (DAF-16-dependent downstream phenotype; wild-type SEA-2 limits heat resistance,
  so involved_in participation is not asserted). No mRNA 3'-UTR binding NEW: in vitro RNA
  binding is not sequence specific.
- GO:0042464 MARK_AS_OVER_ANNOTATED on sign, matching sea-1/xol-1 in PR #8406:
  SEA-2 prevents dosage compensation by activating xol-1; SDC/DCC does the
  hypoactivation work.
- PMID:21471153 cached record is abstract-only: abstract sentences are supporting_text;
  supplement/full-text sentences (RNA-binding EMSA, heat-shock survival) are
  supporting_text_fulltext only, verified against the publisher supplement/full text.
- Cytoplasm rows TOO_GENERAL with NEW cytosol (IC) from diffuse L3 localization;
  nucleus ACCEPT x3 (embryo IDA, larva IDA, IEA).
- lin-66 label verified for WB:WBGene00001562 (formerly gei-5, which explains the
  low WBGene number for a lin-* symbol); the id-symbol pair in the review is correct.
