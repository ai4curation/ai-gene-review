# HIPK3 curation notes

HIPK3 is a human PTHR24058 homeodomain-interacting protein kinase represented
by 24 fetched GOA rows. The initial evidence set includes direct kinase
activity literature and a smaller number of transferred process and localization
rows than HIPK1 or HIPK2.

Deep research note: HIPK1 confirmed that the claude-code deep-research provider
is unavailable in this workspace, failing with `Not logged in`. HIPK3 is being
reviewed manually from fetched GOA, UniProt, PAINT, Reactome and PMID caches
rather than from generated provider research.

PANTHER note: PTHR24058 is already locally reviewed as a heterogeneous DYRK,
HIPK and PRP4-family kinase family. HIPK3 rows should be checked against
HIPK3-specific literature and should not inherit localization claims from the
DYRK3, PRP4 or fungal Pom1 branches without direct support.

Reviewed annotations: HIPK3/FIST was curated as a Ser/Thr HIPK kinase with
direct autophosphorylation evidence, nuclear/cytoplasmic localization and
reported PML-body localization in the original FIST/HIPK3 paper. The
Fas/FADD/JNK and SF-1/CYP11A1 transcription rows were kept as context-specific
non-core biology, while the broad protein-tyrosine kinase PAINT transfer was
marked as over-propagated from distant Yak1-family seeds.
