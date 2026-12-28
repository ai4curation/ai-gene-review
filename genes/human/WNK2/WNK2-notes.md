# WNK2 manual review notes

Perplexity deep research was unavailable in this checkout (`Provider perplexity not available. Available: claude_code`), so this file records the manual synthesis used for the WNK2 review.

WNK2 retains the conserved WNK serine/threonine kinase architecture and is propagated by PAINT from the WNK kinase node for `protein serine/threonine kinase activity`. The curated UniProt WNK2 record describes WNK2 as a WNK2-SPAK/OSR1 cascade component that regulates electrolyte homeostasis, cell signaling, survival, and proliferation, with experimental support from PMID:17667937, PMID:18593598, and PMID:21733846.

PMID:21733846 is the strongest WNK2-specific cation-chloride cotransporter paper. It showed that human WNK2 promotes chloride accumulation by activating NKCC1 and inhibiting KCC2, and it isolated a native mouse-brain WNK2 phosphoprotein complex containing SPAK phosphorylated at a WNK recognition site. Those data support keeping WNK2 as a regulator of monovalent cation transmembrane transport and sodium transporter activity, but not as a renal WNK.

PMID:17667937 and PMID:18593598 support the non-core ERK/MAPK branch: WNK2 depletion increases ERK1/2 pathway activation and cell-cycle progression, and WNK2 modulates MEK1 activation through RhoA/Rac1/PAK1. Those rows are genuine WNK2 signaling rows, but they are secondary to the family-defining WNK-SPAK/OSR1 transporter pathway.

The WNK1/WNK2 Wnt annotation rests on PMID:23797875, which identified Drosophila Wnk and human WNK1/WNK2 as positive regulators of canonical Wnt/beta-catenin signaling. This is a plausible non-core signaling role for WNK2.
