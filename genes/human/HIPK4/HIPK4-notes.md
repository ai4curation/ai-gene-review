# HIPK4 curation notes

HIPK4 is a shorter, divergent human PTHR24058 homeodomain-interacting protein
kinase with 16 fetched GOA rows. Its annotation set is dominated by kinase,
protein-binding and sperm/TP53-related rows, so the review should avoid
importing nuclear transcriptional roles from HIPK1/2 unless direct HIPK4
evidence supports them.

Deep research note: HIPK1 confirmed that the claude-code deep-research provider
is unavailable in this workspace, failing with `Not logged in`. HIPK4 is being
reviewed manually from fetched GOA, UniProt, PAINT, Reactome and PMID caches
rather than from generated provider research.

PANTHER note: PTHR24058 is already locally reviewed as a heterogeneous DYRK,
HIPK and PRP4-family kinase family. The broad PAINT serine/threonine kinase
node reaches HIPK4, but HIPK4's compact architecture and male-germline evidence
need a paralog-specific read.

Reviewed annotations: HIPK4 was kept to the conservative claims supported by
the cached human record: ATP-dependent HIPK-family Ser/Thr kinase activity and
cytoplasmic localization. The broad nucleus IBA row was treated as an
over-transfer from HIPK1/2/3 because the reviewed HIPK4 record has only a
cytoplasmic by-similarity localization, the mouse-Hipk4 Ensembl
nucleus/histone rows were left undecided, bare protein-binding rows were
removed under policy, and the chromatin-remodeling transfer was left undecided
pending direct HIPK4 evidence.
