## 2026-12-12 codex review

Reviewed the HEY branch of PTHR10985 after fetch-gene, UniProt/GOA seeding, PAINT lineage extraction, and cached primary-paper review.

- HEY proteins are nuclear bHLH repressors and Notch effectors; PMID:10964718 and PMID:11095750 support the Notch-response claim across the HEY clade.
- The PAINT GO:0050767 neurogenesis assertion is over-deep for HEY1/HEY2/HEYL: the PTHR10985 seed MRCA sits in a different branch below PTN000105428, so the IBA rows are marked over-propagated rather than used as core developmental functions.
- Many narrow cardiac and renal process transfers were left UNDECIDED because the cached sources do not expose row-specific evidence for direct participation by the human proteins.
- PMID:10692439 and PMID:16293227 provide HEY2-specific evidence for repression of ARNT/EPAS1- and GATA6-dependent promoters, respectively; SIRT1 and HDAC binding were retained as non-core repressive cofactor interactions.

## 2026-12-12 review follow-up

- PMID:10692439 is abstract-only but directly supports HEY2/CHF1 repression of ARNT/EPAS1 output: "Co-transfection of CHF1 inhibited ARNT/EPAS1-dependent transcription by 85%" and the same abstract reports an ARNT yeast two-hybrid interaction.
- PMID:16293227 is abstract-only but directly supports the HEY2/GATA6 interaction and repression rows: "CHF1/Hey2 reduced GATA-6-dependent activation of the promoter by 90%" and coimmunoprecipitation "demonstrated that CHF1/Hey2 interacts directly with GATA-6."
- PMID:20951801 is an abstract-only NOTCH1 LVOT-variant paper; its abstract reports defective EMT through impaired induction of "Snail and Hes family members" but does not say which HES/HEY genes were tested, so the HEY2 TAS endocardial-cushion row remains UNDECIDED.
- The PMID:15821257 abstract names Hes1, Hes5, Hey1 and HeyL in mouse nephron patterning and does not name HEY2, so the HEY2 vascular-smooth-muscle row is not promoted from that cache.

## 2026-12-29 update

The donor papers behind the propagated rows have since been cached and read. This supersedes the 2026-12-12 statement that many narrow cardiac and renal transfers were left UNDECIDED. Current state, 144 rows: 63 KEEP_AS_NON_CORE, 28 ACCEPT, 25 REMOVE, 15 TOO_GENERAL, 7 UNDECIDED, 6 MARK_AS_OVER_ANNOTATED.

- 7 rows remain UNDECIDED (4 of them ISS or Ensembl transfers): GO:0003161, GO:0003198, GO:0014031, GO:0060317, GO:0097084.
- The vascular phenotype in PMID:15107403 is that of a Hey1/Hey2 double knockout, so it does not isolate the contribution of HEY2.
- HuRI (PMID:32296183) protein-binding rows stay REMOVE under the repository-wide policy; the BMP10 review keeps the same kind of row under the ClinGen Mendelian project exception. HEY2 is on that project's gene list too, so whether to align these rows is an open decision. The difference is policy, not evidence.
- 2 upstream reference queries are now structured `source_defects` (SUSPECTED, CHECK).
