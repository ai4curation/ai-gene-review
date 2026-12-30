# zyg-1

ZYG-1 is a centrosomal serine/threonine kinase that initiates daughter centriole formation. SPD-2 recruits it to the parent centriole. Binding to SAS-6 and phosphorylation of SAS-5 permit recruitment and stable incorporation of cartwheel proteins.

Primary evidence [PMID:38744971](https://pubmed.ncbi.nlm.nih.gov/38744971/): “ZYG-1 binds SAS-5 and phosphorylates it in vitro.”

## Experimental evidence and annotation decisions

The cryptic polo-box dimer binds an acidic region of the centriolar receptor SPD-2. This identifies both a genuine self-interaction and a molecular explanation for targeting active ZYG-1. [PMID:24980795](https://pubmed.ncbi.nlm.nih.gov/24980795/)

Biochemical and embryonic perturbation experiments place ZYG-1 upstream of the cartwheel protein SAS-5. This role is independent of a proposed eIF2α stress response. [PMID:38744971](https://pubmed.ncbi.nlm.nih.gov/38744971/)

Temperature is the means to alter activity of zyg-1(it25), while centrosome duplication and embryonic viability are the readouts. The WormBase temperature-detection row therefore requires correction. [PMID:27689799](https://pubmed.ncbi.nlm.nih.gov/27689799/)

The PANTHER placement in PTHR11042:SF136 groups ZYG-1 with eIF2α kinases. PTN000867953 transfers yeast Gcn2 cytosolic activity from an alignment covering 32% of ZYG-1. PTN000113601 spans the wider family and its 15 nuclear seeds are all paralogs outside the target branch. Neither node supplies a worm localization experiment. [PAINT tree and IBA seed alignments](zyg-1-phylo.yaml)

## Session 2026-12-26 (claude-code): re-check of the REMOVE and over-annotated rows

Scope: every non-`protein binding` row that this review rejected, checked against the GOA row, the
way the resource annotated the whole paper (QuickGO by reference), and the paper itself.

No verdicts changed. The five rows from PMID:18765790 (GO:0090268, GO:1905342) stay over-annotated. They now carry quotes and state that the cached text does not name ZYG-1: the monopolar spindles are made by blocking centriole duplication, so the checkpoint is active when ZYG-1 is presumably missing. GO:0016048 detection of temperature stimulus stays REMOVE: 24°C is the restrictive temperature for the it25 allele, not a stimulus being tested. Its source defect was addressed to WormBase, but GOA shows the row was assigned by UniProt, which also gave atx-2 this term from the same paper; the resource is now UNIPROT.
