# VEGFB manual review notes

Manual synthesis was used for this review because Perplexity deep research was unavailable during PR preparation.

## Core biology

VEGFB is a secreted disulfide-linked VEGF-family homodimer. Human VEGF-B186 and VEGF-B167 share the VEGF homology domain; VEGF-B167 differs by alternative splicing and is heparin/neuropilin-1 associated in UniProt. The reviewed UniProt record describes the protein as a secreted growth factor for endothelial cells and notes that secreted VEGFB remains cell- or matrix-associated unless released by heparin.

PMID:9751730 established the best direct human functional evidence in the current GOA set: VEGF-B binds selectively to VEGFR1/FLT1, competes with VEGF for that receptor, and stimulates endothelial expression/activity of urokinase-type plasminogen activator and PAI-1. This supports core extracellular VEGFR1 ligand activity and VEGF receptor signaling. It supports migration-related extracellular-matrix remodeling better than a broad proliferation claim.

PMID:20228789 showed that VEGF-B controls endothelial fatty-acid uptake through transcriptional regulation of vascular fatty-acid transport proteins mediated by endothelial VEGFR1 and neuropilin-1. This is a VEGFB-specific endothelial transport phenotype rather than a sprouting-angiogenesis or mitogenic growth-factor assay.

## Peripheral and unresolved rows

PMID:19275959 directly shows that VEGF-B167 induces human mast-cell chemotaxis; this is a real but inflammatory-context function rather than the defining VEGFB role.

The PMID:19483306 IPI row records an extracellular tenascin-X/VEGFB interaction. It supports the interaction but does not establish a more specific GO molecular function than receptor binding.

The PMID:32296183 and PMID:40205054 KLHL12 rows come from large interaction maps and remain unresolved here: VEGFB is secreted, KLHL12 is a cytosolic COPII/Cullin-3 adaptor, and the exact constructs or pair-specific validation were not checked.

The inherited VEGFB GO:0001666 response-to-hypoxia row was not supported by a VEGFB hypoxia paper in this review; the direct VEGFB literature instead supports FLT1/VEGFR1 binding, matrix-remodeling signaling, mast-cell chemotaxis, and endothelial fatty-acid uptake.

## 2026-12-05 LIGANDS_IN_SIGNALING decision 4 (VEGF-family reconciliation)

Receptor-specific binding rows (VEGF receptor binding GO:0005172 and its VEGFR-1/2/3 children, and IPI protein-binding rows recording a VEGFR partner) are MODIFY to receptor ligand activity (GO:0048018), per decision 4 of projects/LIGANDS_IN_SIGNALING.md: binding evidence supports the ligand activity. For VEGF-B, growth factor activity (GO:0008083) is judged over-annotated, so receptor ligand activity is the most specific supported term. The GO:0048018 rows previously marked TOO_GENERAL are ACCEPT: it is the decision-4 ligand term and is informative on its own (maintainer ruling 2026-11-14). IBA MODIFY rows carry a propagation_review: the VEGF-family PAINT node places receptor engagement correctly; only the term is wrong.

Core function: receptor ligand activity (growth factor activity stays MARK_AS_OVER_ANNOTATED). `just phylo` (VEGFB-phylo.yaml) shows the growth-factor PAINT node reaches VEGFB only through paralogs: VEGFB is in its clade but no seed is a VEGFB ortholog, and the tree quote is now on that row. The earlier NEW VEGF receptor 1 binding row is retargeted to NEW involved_in GO:0036323 (VEGFR-1 signaling, IDA, PMID:9751730): "The binding of VEGF-B to its receptor on endothelial cells leads to increased expression and activity of urokinase type plasminogen activator" [PMID:9751730]. PANTHER places VEGFB in PTHR12025:SF12.
