# MGME1 localization and experimental records

Human MitoCoP detected protein group 9716 (Q9BQP7 and Q5QPE7). MitoCarta assigns MGME1 to the matrix and lists matrix-targeted APEX among its evidence. The Reactome replication event uses matrix-localized human MGME1 as its catalyst. HPA antibody HPA040913 labels mitochondria in A-431 and U2OS. HPA assigns the gene-level immunofluorescence result a Supported grade. [Proteomic inventories](inventories.tsv) · [HPA, Reactome and mapping records](records.tsv)

IntAct reports three positive HuRI experiments for each of the two annotated MGME1 partners. The records distinguish Q9NRD5 from Q9UHG0 and identify the assay for each pair. [Interaction records](interactions.tsv)

In the PXD000143 mESC worksheet, the Q9CXC3/Q3TIC0 group is enriched on hydroxymethylcytosine bait in reciprocal labeling. These measurements come from mouse embryonic stem cell extract. They leave the identity of the directly bound protein and the relevance to human MGME1 open. [Mouse group and ratios](mouse.tsv) · [PMID:23434322](https://pubmed.ncbi.nlm.nih.gov/23434322/) “We applied quantitative mass-spectrometry-based proteomics to identify readers for mC and hmC in mouse embryonic stem cells (mESC), neuronal progenitor cells (NPC), and adult mouse brain tissue.”

## Reproduction

Run the commands below from the repository root with Requests, xlrd and openpyxl. Download the original workbooks with their indicated names. [Human MitoCarta3.0](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.xls) · [Mouse MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/mouse.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [PXD000143 Results.xls](https://ftp.pride.ebi.ac.uk/pride/data/archive/2013/02/PXD000143/Results.xls)

```sh
d=genes/human/MGME1/MGME1-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/mouse.py" Results.xls > "$d/mouse.tsv"
python "$d/members.py" mouse.mitocarta3.0.xls > "$d/members.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
```
