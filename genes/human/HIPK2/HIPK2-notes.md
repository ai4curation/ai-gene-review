# HIPK2 curation notes

HIPK2 is the best-annotated human PTHR24058 HIPK paralog in this branch, with
99 fetched GOA rows spanning its serine/threonine kinase activity, transcription
coregulator roles, TP53/Wnt/TGF-beta signaling links and protein-interaction
screens.

Deep research note: HIPK1 confirmed that the claude-code deep-research provider
is unavailable in this workspace, failing with `Not logged in`. HIPK2 is being
reviewed manually from fetched GOA, UniProt, PAINT, Reactome and PMID caches
rather than from generated provider research.

PANTHER note: PTHR24058 is already locally reviewed as a heterogeneous DYRK,
HIPK and PRP4-family kinase family. HIPK2-specific rows should use HIPK2
literature and the HIPK subfamily context; broad DYRK/Pom1 branch localizations
are not automatically valid for HIPK2.

Reviewed annotations: HIPK2 was curated as the nuclear/PML-body HIPK paralog
with strong direct support for protein serine/threonine kinase activity,
SMAD/c-Ski corepressor function, p53- and RUNX1/p300-associated coactivator
activity, p53 DNA-damage signaling, DAZAP2 phosphorylation and
MECP2/ZBTB4/RUNX1 phosphorylation. The broad PAINT tyrosine-kinase transfer was
treated as over-annotation even after accounting for by-similarity Tyr-361
autophosphorylation, because that regulatory cis PTM does not establish a
trans protein-tyrosine kinase activity toward substrates. Nuclear body rows
were refined to PML body where the paper supported that child term; nucleoplasm
rows were left undecided because the cached Reactome and HPA records did not
themselves state the exact compartment. The positive-angiogenesis row from
PMID:19046997 was redirected to negative regulation of angiogenesis because
HIPK2 knockdown increases HIF1A and VEGF output.
