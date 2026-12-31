# MAN2B2 evidence records

## Catalytic center and family tree

Run `python genes/human/MAN2B2/MAN2B2-bioinformatics/family.py` from the repository root with the PANTHER 19.0 release database available. The script embeds the Q9Y2E5 alignment row in its full release sequence and compares the same four columns across all 375 tree leaves. Asp151 aligns with bovine MAN2B1 Asp197. Of the 375 sequences, 365 have Asp, one has Thr, one has Tyr, and eight have gaps at that column. A gap leaves the residue unknown. The intact signature does not distinguish the two human lysosomal substrate preferences. [Computed columns, counts and members](family.tsv) · [Human paralog comparison](https://pubmed.ncbi.nlm.nih.gov/19722277/)

SF3 has 203 leaves. Of these, 67 fall below the Golgi membrane gain at PTN000176398 and 62 below the lysosome gain at PTN000176486. This explains how fly and plant Golgi enzymes share a subfamily label with human lysosomal MAN2B1. The four human paralogs and their node paths can be looked up by UniProt accession. [Release measurements](family.tsv)

## Annotation and reaction records

Run `mappings.py` with Python to retrieve the source lines for EC2GO, InterPro2GO, the UniProt location mapping and the matching ARBA conditions. Run `records.py` to extract the Reactome participants, catalyst and the rat identifier and domain records from their native APIs. Each script writes its TSV in the same directory. These services return current records. [Mapping lines](mappings.tsv) · [Reaction and identifier records](records.tsv)

The Reactome event lists the branched Man3GlcNAc substrate, one ManGlcNAc and two mannoses. Its catalyst record names the endomannanase term. Human MAN2B2 releases only the terminal α1,6 mannose from that input, leaving the α1,3 branch intact. [Reactome event](https://reactome.org/content/detail/R-HSA-6799581) · [Human substrate assay](https://pubmed.ncbi.nlm.nih.gov/16115860/)

## Prostatic secretion exosomes

Run `exosomes.py` with Python, requests and openpyxl to retrieve Supplemental Table 2 and extract the unique-peptide fields for Q9Y2E5. The four preparations contain 3, 5, 7 and 7 unique peptides. These measurements support detection in the isolated fractions. [Extracted accession row and source workbook link](exosomes.tsv) · [Proteomics paper](https://pubmed.ncbi.nlm.nih.gov/23533145/)
