# NLK review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `NLK-uniprot.txt` (Q9UBE8): function, catalytic activity, activity regulation, subunit, location (by similarity
  to mouse O54949), domain (TQE loop), CAUTION (retracted PMID:17952062 on CHD7/SETDB1).
- Cached publications: PMID:26588989 (NLK phosphorylates Raptor S863; full text), PMID:9448268 (mouse Nlk cloning,
  nuclear; new cache file), PMID:15004007 (Xenopus TAK1-NLK-STAT3), PMID:16714285 (NARF/RNF138),
  PMID:21454679 (ZIPK/DAPK3), PMID:22773187 (DP1/TFDP1), PMID:25512613 (ATF5), PMID:10863097 (Fugu genomics), and
  interactome screens PMID:16713569, PMID:21516116, PMID:21988832, PMID:23602568, PMID:25416956, PMID:25910212,
  PMID:31515488, PMID:32296183, PMID:32814053.
- QuickGO (mouse Nlk O54949 annotations) to identify the sources behind the ISS/IEA rows: PMID:9448268 (Mg, MAPK
  activity, nucleus), PMID:15004007 (SH2 domain binding with STAT3; STAT signalling), PMID:14720327 (transcription),
  PMID:15082531 (negative regulation of Wnt), PMID:17785444 (peptidyl-threonine phosphorylation). Not read.
- Reactome: R-HSA-4086398 and R-HSA-4411383 titles filled from HEAD; R-HSA-4411373, R-HSA-4411402, R-HSA-4518585
  not cached (reactome.org blocked), titles stay TODO.
- No PubMed searches beyond the cached set; no deep-research file.

Key findings and decisions:
- Core 1: nuclear Ser/Thr kinase repressing canonical Wnt targets via TCF7L2/LEF1 phosphorylation (UniProt,
  PMID:21454679, PMID:16714285).
- Core 2: stress-induced mTORC1 inhibition via Raptor S863 [source: PMID:26588989 "NLK phosphorylates Raptor on S863 to disrupt its interaction with the Rag GTPase"]; TORC1 and osmotic stress rows ACCEPT.
- MAP kinase activity and MAPK cascade rows KEEP_AS_NON_CORE (atypical MAPK: TQE loop, autophosphorylation, no MAP2K).
- 19 protein binding rows REMOVE (ATXN1, DAPK3, ZHX3, SMAD4, RCHY1, TFDP1, KRTAP5-9, GRN, QRICH1, KRTAP5-6,
  KRTAP4-2, NDOR1, HTT).
- Generic terms (protein kinase activity, signal transduction, regulation of signal transduction, cellular response
  to stress, intracellular signal transduction) TOO_GENERAL.
- Cytoplasm rows all KEEP_AS_NON_CORE (IBA is_active_in not covered by located_in cytosol; IEA/ISS kept consistent
  with it to avoid a split verdict on one term).

Limits: PANTHER tree unavailable; mouse source papers for the ISS rows not read; several papers abstract-only.
