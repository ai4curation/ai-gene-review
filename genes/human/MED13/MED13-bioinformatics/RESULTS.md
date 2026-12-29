# MED13 source records

Run `python sources.py > sources.tsv` with Python 3 and requests. The script reads the InterPro2GO and UniProt subcellular-location mappings, Human Protein Atlas ICC/IF records, human and mouse UniProt classifications, Reactome event compartments and participant identifiers, and IntAct positive interactions.

The IPR009401 mapping yields coregulator activity, Pol II transcriptional regulation and Mediator membership. Human MED13 and mouse Med13 are assigned to SF4. HPA067939 gives a reproducible nucleoplasmic location in three cell lines at a gene-level Supported reliability grade. Each of the five Reactome participants includes Q9UHV7. IntAct records distinguish two-hybrid evidence from a proximity screen and spoke-expanded tagged coimmunoprecipitation for MED23.
