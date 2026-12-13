# VEGFC manual review notes

Manual synthesis was used for this review because Perplexity deep research was unavailable during PR preparation.

## Core biology

VEGFC is a secreted VEGF-family precursor. Proteolytic processing trims the N- and C-terminal propeptides around the VEGF homology domain and changes receptor specificity: partially processed species act mainly through VEGFR3/FLT4, whereas fully processed VEGFC can also activate VEGFR2/KDR.

PMID:8617204 purified and cloned human VEGFC as the Flt4/VEGFR3 ligand and showed that it induces tyrosine autophosphorylation of VEGFR3 and VEGFR2 and stimulates bovine capillary endothelial-cell migration. PMID:9233800 showed that stepwise proteolysis increases activity toward VEGFR3, that only fully processed VEGFC activates VEGFR2, and that mature VEGFC increases vascular permeability, endothelial migration and endothelial proliferation.

The later structural papers map the two core receptor interfaces: PMID:20145116 crystallized VEGFC with the VEGFR2 high-affinity site and PMID:23878260 crystallized VEGFC with VEGFR3 domains D1-D2 and analyzed VEGFR3 activation. Together these support VEGFR2/VEGFR3 binding and downstream VEGF receptor signaling.

## Peripheral and unsupported rows

PMID:19275959 showed that VEGFC induces human mast-cell chemotaxis. That supports chemoattractant and mast-cell chemotaxis rows but as an inflammatory cell context, not the central VEGFR3 lymphangiogenic role.

Several IEA rows come from mouse or rat phenotypes and name very specific organismal readouts. QuickGO source audit: rat Vegfc/O35757 carries GO:0009410 response to xenobiotic stimulus from PMID:19147132, a pentoxifylline treatment study in a rat endometriosis model. QuickGO source audit: rat Vegfc/O35757 carries GO:0045776 negative regulation of blood pressure from PMID:19412173, a high-salt diet study of rat skin macrophage TonEBP-VEGF-C signaling. QuickGO source audit: rat Vegfc/O35757 carries GO:0050679 positive regulation of epithelial cell proliferation and GO:0050714 positive regulation of protein secretion from PMID:16618418, a rat cholangiocyte autocrine VEGF/VEGFR model. QuickGO source audit: mouse Vegfc/P97953 carries GO:0045668 negative regulation of osteoblast differentiation and GO:1902462 positive regulation of mesenchymal stem cell proliferation from PMID:26934950, a mouse Flt4-positive mesenchymal stem-cell study. The current human review keeps these source-checked transfers as non-core and avoids elevating the rodent treatment, blood-pressure, cholangiocyte, osteoblast, or mesenchymal stem-cell phenotypes to core human VEGFC functions.

## 2026-12-05 LIGANDS_IN_SIGNALING decision 4 (VEGF-family reconciliation)

Receptor-specific binding rows (VEGF receptor binding GO:0005172 and its VEGFR-1/2/3 children, and IPI protein-binding rows recording a VEGFR partner) are MODIFY to receptor ligand activity (GO:0048018), per decision 4 of projects/LIGANDS_IN_SIGNALING.md: binding evidence supports the ligand activity, while the more specific growth factor activity (GO:0008083) keeps its own rows. The GO:0048018 rows previously marked TOO_GENERAL are ACCEPT: it is the decision-4 ligand term and is informative on its own (maintainer ruling 2026-11-14). IBA MODIFY rows carry a propagation_review: the VEGF-family PAINT node places receptor engagement correctly; only the term is wrong.

Core functions merged into one: growth factor activity, in VEGFR-3 signaling, lymphangiogenesis and lymph vessel development. NEW involved_in GO:0036325 (VEGFR-3 signaling, IDA, PMID:23878260) and NEW GO:0001946 lymphangiogenesis (ISO, PMID:14634646: "In Vegfc-/- mice, endothelial cells commit to the lymphatic lineage but do not sprout to form lymph vessels.").

Two follow-ups from review of the batch-4 PR. First, both lymph vessel development (GO:0001945) and its child lymphangiogenesis (GO:0001946) are kept as NEW. The parent row predates this batch; the child names the sprouting step VEGF-C drives, and FLT4 carries both in GOA. Merging them onto GO:0001946 is left for a later pass. Second, only the VEGFR-3 pathway (GO:0036325) is proposed, although fully processed VEGF-C also activates VEGFR-2 [PMID:9233800]. GO:0048010 covers that generically. A NEW VEGFR-2 signaling row (GO:0036324) is deferred, not judged unsupported. The lymphangiogenesis ISO row names the mouse ortholog (MGI:109124 Vegfc).
