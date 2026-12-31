# HMGA1 review notes

## Research inputs

- `just fetch-gene human HMGA1` seeded 85 existing GOA rows for the reviewed
  Swiss-Prot entry P17096 and fetched the shared PTHR23341 PANTHER family.
- `just fetch-gene-pmids human HMGA1` confirmed 20 PMID sources were cached.
- `just fetch-panther-paint PTHR23341` found five PAINT node assertions for the
  HMGA family: minor groove of adenine-thymine-rich DNA binding, nucleus,
  transcription coregulator activity, regulation of DNA-templated transcription,
  and intracellular signal transduction.
- `just paint-losses human HMGA1` reported no IRD or IKR loss on the human HMGA1
  lineage.
- Falcon and perplexity-lite deep research were unavailable in this checkout
  because the installed research backend exposed only `claude_code`; this review
  was built manually from the cached UniProt/GOA records, Reactome records, PAINT
  rows and PMID caches.

## Row-level decisions

- HMGA1/HMG-I/Y is kept as an AT-hook architectural chromatin protein: its
  core activity is binding the minor groove of AT-rich DNA, bending or organizing
  DNA in chromatin, and contextually activating or repressing Pol II enhancer and
  promoter output.
- Bare `GO:0005515` protein-binding rows were removed as uninformative. The
  individual interactions are not asserted false; specific DNA, RNA, PRMT6 and
  nuclear receptor interactions are kept where the cached source supports them.
- Reactome HIV pre-integration-complex rows were kept unresolved or
  over-annotated when their cached summaries only mention HMGA as an incompletely
  clarified candidate PIC-binding protein or do not mention HMGA1 at all.
- The PAINT intracellular-signal-transduction row was treated as over-propagated:
  its evidence fits an HMGA2/SMAD developmental-EMT context and should not be
  generalized to HMGA1.
