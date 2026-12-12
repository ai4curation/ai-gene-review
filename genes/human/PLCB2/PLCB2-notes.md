# PLCB2 notes

Deep research providers were unavailable in this workspace on 2026-11-29: the
Falcon wrapper reported `Provider 'falcon' not available` and the configured
Perplexity Lite fallback reported `Provider 'perplexity' not available`. These
manual notes therefore record the primary evidence used for the PLCB2 review.

PLCB2 is a hematopoietic PLC-beta isozyme that makes the second messengers DAG
and IP3 by hydrolyzing phosphatidylinositol phosphates. UniProt states that
"The production of the second messenger molecules diacylglycerol (DAG) and
inositol 1,4,5-trisphosphate (IP3) is mediated by activated
phosphatidylinositol-specific phospholipase C enzymes" and cites PMID:1644792
and PMID:9188725. The PMID:1644792 abstract reports cloning of human PLC-beta 2
and that "the catalytic activity of PLC-beta 2 was entirely dependent on Ca2+,
and PLC-beta 2 preferred phosphatidyl-inositol 4,5-bisphosphate to
phosphatidylinositol as substrate"; it also found purified G alpha q activated
PLCB1 but not PLCB2, so a PLCB2 Gq-coupled role should not be inferred from the
PLCB1 experiment.

PMID:9188725 assayed PLC-beta1, beta2 and beta3 with photoactivatable
phosphoinositide analogs and found that PLC-beta isozymes did not share
PLC-delta1's high-affinity PH-domain PI(4,5)P2/IP3 binding site. The abstract is
still useful support for beta-isozyme catalytic activity, but the paper is
abstract-only in this cache.

The PLCB2 GOA file is dominated by the conserved PIP2 phospholipase reaction,
cytosolic localization, G beta/gamma complex handling, and bare protein-binding
rows. The PANTHER PTN007434641 PIP2-phospholipase IBD and the PTHR10336 family
review support accepting the catalytic rows; generic lipid metabolism, generic
phosphodiesterase activity and generic signal transduction add no information
beside that core.
