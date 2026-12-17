# PLCB4 notes

Deep research providers were unavailable in this workspace on 2026-11-29: the
Falcon wrapper reported `Provider 'falcon' not available` and the configured
Perplexity Lite fallback reported `Provider 'perplexity' not available`. These
manual notes therefore record the primary evidence used for the PLCB4 review.

PLCB4 is a PLC-beta isozyme and a direct effector of the EDNRA-Gq/11 pathway.
UniProt summarizes the PLC-beta function as "Activated
phosphatidylinositol-specific phospholipase C enzymes catalyze the production
of the second messenger molecules diacylglycerol (DAG) and inositol
1,4,5-trisphosphate (IP3) involved in G protein-coupled receptor signaling
pathways." The same UniProt FUNCTION block cites PMID:35284927 and states that
PLCB4 is a direct effector of EDNRA signaling in lower-jaw and middle-ear
development.

PMID:35284927 is the best direct human PLCB4 functional paper in this batch. Its
abstract states that "PLCB4 is a direct signaling effector of the endothelin
receptor type A (EDNRA)-Gq/11 pathway" and that ARCND2 missense variants exert
"a dominant-negative interference over EDNRA signaling." The full text also
grounds the disease mechanism in partial reduction of EDNRA-Gq/11-PLCB
signaling in neural crest cells, so the PLC-activating endothelin receptor
signaling term is a real PLCB4 branch. It should not be generalized to make all
EDNRA craniofacial patterning phenotypes core GO processes for PLCB4.

The current human UniProt PLCB4 entry records cell-membrane localization with
PubMed:35284927 evidence and says the protein is peripheral on the cytoplasmic
side. GOA also has cytosol rows and many high-throughput PDZ-fragment
`GO:0005515` protein-binding rows; the latter are uninformative unless a
specific, supported scaffold-binding function can be named.
