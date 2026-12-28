# BOP1 source observations

Human Protein Atlas ENSG00000261236. Source https://www.proteinatlas.org/ENSG00000261236.xml.

Mainly localized to the nucleoli and nucleoli rim. In addition localized to the nucleoplasm and mitotic chromosome.

Reactome R-HSA-6791219. Source https://reactome.org/ContentService/data/query/R-HSA-6791219.

32S pre-rRNA is nucleolytically processed at site 4 (4a) to yield 12S pre-rRNA and 28S rRNA

R-HSA-6791219 compartment: nucleoplasm

Reference entities: https://reactome.org/ContentService/data/participants/R-HSA-6791219/referenceEntities.

UniProt:Q14137 BOP1

PDB 8FKP (PMID:37410842), human nucleolar pre-60S state A1, model 1. Author chains were checked against https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/8fkp. Data source https://files.rcsb.org/download/8FKP.cif.gz, SHA-256 e3ab3025eac160cb9b7735a5910cbc0a48b9d9180a8394ca83819f8a491454d9.

Chain SS (Ribosome biogenesis protein BOP1) forms 43 residue pairs within 4.0 angstroms of chain L3 (28S ribosomal RNA).

Chain SS (Ribosome biogenesis protein BOP1) forms 0 residue pairs within 4.0 angstroms of chain L1 (5.8S ribosomal RNA).

Chain SS (Ribosome biogenesis protein BOP1) forms 106 residue pairs within 4.0 angstroms of chain SM (Pescadillo homolog).

Counts are unique author-residue pairs across positive-occupancy non-hydrogen ATOM coordinates. They describe contacts in the deposited particle; they do not measure binding affinity.

Reproduce the three 8FKP counts from the repository root using the compressed model identified above.

```bash
curl --fail --location --output 8FKP.cif.gz https://files.rcsb.org/download/8FKP.cif.gz && python genes/human/BOP1/BOP1-bioinformatics/contacts.py 8FKP.cif.gz
```

PANTHER 19.0 leaf PTN000426833 is ARATH|TAIR=locus=2063099|UniProtKB=F4IH25 in PTHR17605:SF0. The Arabidopsis BOP1 experiment (PMID:27440937) therefore samples the plant side of the eukaryotic gain.

InterPro IPR012953, BOP1, N-terminal domain. Source https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012953/

This domain is found in the N-terminal region of BOP1-like WD40 proteins. Bop1 is a nucleolar protein involved in rRNA processing, thereby controlling the cell cycle [[cite:PUB00043628]]. It is required for the maturation of the 25S and 5.8S ribosomal RNAs. It may serve as an essential factor in ribosome formation that coordinates processing of the spacer regions in pre-rRNA.

InterPro IPR028598, WD repeat BOP1/Erb1. Source https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR028598/

This entry represents the WD repeat BOP1/Erb1 family. Members of this family are ribosome biogenesis proteins.

In humans and mice, BOP1 is a component of the PeBoW complex (composed of BOP1, PES1 and WDR12), which is required for maturation of 28S and 5.8S ribosomal RNAs and formation of the 60S ribosome [[cite:PUB00043630]].

## HeLa mRNA interactome

Castello et al., Table S1, worksheet 1 (`HeLa mRNA interactome.txt`), Excel row 691. Selected columns in worksheet order (A–E and H). SHA-256 of the workbook: `5597b8c3690f652d31f419df9e0c4866d08ab8680526425f9768bfb53bc83a3b`. [Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls)

ENSEMBLID | Symbol | mRNAbinding | IdentifiedCL | IdentifiedControl | RefSeq

ENSG00000170727 | BOP1 | mRNA-interactome | identified | not identified | NP_056016
