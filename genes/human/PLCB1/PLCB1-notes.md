# PLCB1 notes

Deep research providers were unavailable in this workspace on 2026-11-29: the
Falcon wrapper reported `Provider 'falcon' not available` and the configured
Perplexity Lite fallback reported `Provider 'perplexity' not available`. These
manual notes therefore record the primary evidence used for the PLCB1 review.

PLCB1 is a PLC-beta isozyme. UniProt summarizes the conserved reaction as
"Catalyzes the hydrolysis of 1-phosphatidylinositol 4,5-bisphosphate into
diacylglycerol (DAG) and inositol 1,4,5-trisphosphate (IP3)" and cites
PMID:9188725 for experimental support. That substrate-specific PLC reaction,
not generic phosphodiesterase or lipid metabolism, is the core molecular
function. The abstract of PMID:9188725 tested PLC-beta1, PLC-beta2 and
PLC-beta3 alongside PLC-delta1 and found that "no inhibition of PLC-beta1,
-beta2, or -beta3 activity was observed" under conditions where IP3 inhibited
PLC-delta1; this is abstract-only here, so no methods or result-panel details
from that paper are quoted.

PLCB1 also has a nuclear/nuclear-membrane branch in GOA. The human UniProt
entry explicitly localizes it to the nucleus membrane by similarity to rat and
notes that rat PLCB1 "Colocalizes with the adrenergic receptors, ADREN1A and
ADREN1B, at the nuclear membrane of cardiac myocytes." Those transferred
locations support keeping synthesis rows conservatively, but any cell-cycle,
transcriptional or fertility claims need their own direct papers rather than
being treated as catalytic-core functions.

Most of the numerous PLCB1 `GO:0005515` rows are IntAct or high-throughput
PDZ-fragment interactions. The UniProt interaction block lists DLG1, DLG2,
DLG3, DLG4, GRIP1, GRIP2, MAGI proteins, PATJ, SCRIB, TJP1 and related PDZ
scaffold hits, many sourced from PMID:36115835. Bare protein binding is not
informative for those rows under the protein-binding policy.
