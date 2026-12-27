# FPGS review notes

- The Falcon and Perplexity-lite deep-research providers both failed before producing output in
  this checkout, so this file records the manual evidence triage instead of a
  `FPGS-deep-research-<provider>.md` artifact.
- Human FPGS is the sole reviewed human member of PTHR11136 and sits in
  PTHR11136:SF5, the folylpolyglutamate synthase branch. SF0 mixes bacterial
  bifunctional FolC proteins with fungal monofunctional dihydrofolate synthases, so
  the broad PTN000123998 GO:0004326 IBD is unresolved only because it also reaches
  fungal DHFS proteins; it is correct for human FPGS.
- PMIDs 1409616, 3619447, 7721888, 8408020, 8662720 and 16169100 are cached as
  abstract-only records. Their abstracts are enough to support the human catalytic
  activity and the split cytosolic/mitochondrial locations, but the review does not
  make wrong-reference or wrong-gene claims from absent full text.
- PMID:8662720 purified recombinant human cytosolic FPGS, measured
  tetrahydrofolate and dihydrofolate as preferred substrates, and showed that a
  reconstructed FPGS locus could restore both cytosolic and mitochondrial folate
  metabolism in an FPGS-deficient hamster system.
- PMID:7721888 identified upstream transcript structures and proposed that a single
  human FPGS gene produces cytosolic and mitochondrial translation products that
  differ by a 42-residue N-terminal mitochondrial leader.
- PMID:16169100 fractionated human T-lymphoblastic leukemia cells and mitochondria,
  supporting a matrix plus inner-membrane-associated distribution for the
  mitochondrial FPGS isoform.
- GO:0006139 nucleobase-containing compound metabolic process is an over-annotation
  rather than a false reference. PMID:7721888 shows the expected rescue of glycine,
  thymidine and purine auxotrophy when FPGS is restored, but FPGS itself ligates
  glutamate onto folates rather than directly metabolizing nucleobase-containing
  compounds.
- The HTP PMID:34800366 mitochondrion row is kept because independent FPGS-specific
  work already supports mitochondrion. The cached body explains the MitoCoP
  high-throughput workflow but does not contain the supplementary FPGS table row.
- Reactome's production events cover cytosolic FPGS-2 acting on THF and
  5-methyl-THF and mitochondrial FPGS-1 acting on THF. They do not require a
  separate human module here because FPGS is a single folate-polyglutamylation
  enzyme downstream of folate uptake.
