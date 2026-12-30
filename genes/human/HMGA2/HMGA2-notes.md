# HMGA2 review notes

## Research inputs

- `just fetch-gene human HMGA2` seeded 95 existing GOA rows for the reviewed
  Swiss-Prot entry P52926 in the shared PTHR23341 PANTHER family.
- `just fetch-gene-pmids human HMGA2` confirmed 23 PMID sources were cached.
- `just fetch-panther-paint PTHR23341` found five PAINT node assertions for the
  HMGA family: minor groove of adenine-thymine-rich DNA binding, nucleus,
  transcription coregulator activity, regulation of DNA-templated transcription,
  and intracellular signal transduction.
- `just paint-losses human HMGA2` reported no IRD or IKR loss on the human HMGA2
  lineage.
- Falcon and perplexity-lite deep research were unavailable in this checkout
  because the installed research backend exposed only `claude_code`; this review
  was built manually from the cached UniProt/GOA records, Reactome records, PAINT
  rows and PMID caches.

## Row-level decisions

- HMGA2 is kept as a nuclear AT-hook architectural transcription regulator whose
  direct, conserved activity is binding AT-rich regulatory DNA and chromatin.
- HMGA2 has a real but secondary BER-associated 5'-deoxyribose-5-phosphate/AP
  site lyase activity. The cached DNA-repair paper supports lyase chemistry and
  HMGA2-APEX1 association, but not a canonical AP endonuclease activity.
- TGF-beta/SMAD-driven epithelial-to-mesenchymal transition, senescence, stem and
  mesenchymal cell outputs, chondrocyte and adipocyte assays, cytomegalovirus
  repression of HMGA2, and NHEJ inhibition were all kept non-core where supported
  by the row's cached PMID.
- Rat Ensembl transfers of broad JAK-STAT or steroid-receptor pathway regulation
  were marked over-annotated because the cached human and family evidence supports
  HMGA2 as a chromatin transcription regulator rather than a pathway component.
