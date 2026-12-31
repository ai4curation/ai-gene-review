# PGF manual review notes

Manual synthesis was used for this review because Perplexity deep research was unavailable during PR preparation.

## Core biology

PGF encodes placenta growth factor, a secreted disulfide-linked VEGF-family ligand. UniProt lists four alternative isoforms. PlGF binds FLT1/VEGFR1; PlGF-2 also binds neuropilin-1 and neuropilin-2 in a heparin-dependent manner.

PMID:9467961 is the core paper in the seeded GOA rows. It shows that PlGF binds only Flt1, stimulates DNA synthesis in porcine aortic endothelial cells expressing Flt1, activates MAP kinase in those cells, and does not induce migration or PLC-gamma phosphorylation under the same assay conditions. PMID:14684734 adds direct structural support for PlGF bound to VEGFR1 domain 2.

## Peripheral and unresolved rows

PMID:11329059 showed that PlGF loss impairs angiogenesis in pathological models of ischemia, inflammation, wound healing, and cancer; angiogenesis is kept as a broad, non-core vascular outcome of PlGF/FLT1 signaling.

PGF is not a VEGFR2 ligand in the seeded human evidence. The PMID:20660291 row is a generic protein-binding IPI to FLT1 on a Gremlin/VEGFR2 paper whose cached abstract does not mention PlGF; this review modifies that row to the directly supported FLT1/VEGFR1 binding term and records the cached abstract's limitation.

PMID:21215706 links tumor macrophage polarization and vessel normalization to PlGF down-regulation. That establishes a tumor-microenvironment role for PlGF but is not the cleanest support for core FLT1 growth factor activity.

## 2026-12-05 LIGANDS_IN_SIGNALING decision 4 (VEGF-family reconciliation)

Receptor-specific binding rows (VEGF receptor binding GO:0005172 and its VEGFR-1/2/3 children, and IPI protein-binding rows recording a VEGFR partner) are MODIFY to receptor ligand activity (GO:0048018), per decision 4 of projects/LIGANDS_IN_SIGNALING.md: binding evidence supports the ligand activity, while the more specific growth factor activity (GO:0008083) keeps its own rows. The GO:0048018 rows previously marked TOO_GENERAL are ACCEPT: it is the decision-4 ligand term and is informative on its own (maintainer ruling 2026-11-14). IBA MODIFY rows carry a propagation_review: the VEGF-family PAINT node places receptor engagement correctly; only the term is wrong.

Core function: growth factor activity, in VEGFR-1 signaling. NEW involved_in GO:0036323 (VEGFR-1 signaling pathway, IDA, PMID:9467961): PlGF binds Flt-1 but not KDR [source: PMID:7929268 "While the PIGF proteins bound with high affinity to Flt-1, they failed to bind to Flk-1/KDR."] and activates MAP kinase in Flt-1 cells [source: PMID:9467961 "MAP kinase, examined as a marker for DNA synthesis, was activated both by VEGF-stimulation of the KDR cells and by PlGF-stimulation of the Flt 1 cells"].
