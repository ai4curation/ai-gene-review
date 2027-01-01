# MPZL2 source and comparator checks

Run `python sources.py` with requests and openpyxl. The script reads the current InterPro2GO map, UniProt subcellular-location record, IntAct PSICQUIC record, Human Protein Atlas XML and QuickGO responses. The receptor screen comes from the archived Data S4 workbook for PMID:32822567 at PMC7440162.1. Tables retain identifiers and assay direction.

- Both IEA inputs, IPR000920 and SL-0162, map to generic membrane. Neither mapping distinguishes the cell surface.
- Human MPZL2 and MPZL3 have reciprocal surface plasmon resonance records from PMID:21982860 in IntAct. The primary Data S4 of PMID:32822567 identifies both orientations in rows 294 and 295. The mean screen signals were 3.79-fold and 3.61-fold over background.
- Human Protein Atlas antibody HPA060740 stains RT-4 cell junctions. Approved is the gene-level ICC/IF grade for this single antibody.
- The human QuickGO exact and descendant queries for GO:0098632 both return zero for MPZL2, F11R, CADM1, NCAM1 and CDH1. DSCAM carries the term by IBA, and CLDN3 by IBA and IDA. These positive controls show that the mediator annotation is used for cell-surface adhesion molecules. The MPZL2 proposal rests on its own cellular adhesion evidence.
- GO:0005911 is used directly for F11R, CADM1 and CLDN3. CDH1 has descendants including adherens junction. The term and descendant queries return zero for MPZL2. Microscopy determines the appropriate depth for MPZL2. The Ig fold alone supplies no junction identity.
