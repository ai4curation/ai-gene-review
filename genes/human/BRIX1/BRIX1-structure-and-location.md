# BRIX1 in human nucleolar pre-60S state A1

PDB 8FKP (PMID:37410842), deposited atomic model of state A1. Chain identifiers below are author identifiers. Source https://files.rcsb.org/download/8FKP.cif.gz (SHA-256 e3ab3025eac160cb9b7735a5910cbc0a48b9d9180a8394ca83819f8a491454d9). Molecule identities from https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/8fkp.

5.8S ribosomal RNA | L1 | 1

28S ribosomal RNA | L3 | 3

Probable rRNA-processing protein EBP2 | SN | 40

Ribosome biogenesis protein BRX1 homolog | SO | 41

BRIX1 chain SO contacts 28S rRNA chain L3 across 60 residue–nucleotide pairs and EBP2 chain SN across 101 residue pairs. The same cutoff gives 0 pairs with 5.8S chain L1. Counts use unique author-residue pairs with at least one pair of modeled non-hydrogen ATOM coordinates within 4.0 angstroms, positive occupancy, model 1. These counts describe the deposited structure; they do not measure affinity.

To reproduce these counts, run the following from the repository root on the downloaded, checksum-verified mmCIF file.

```bash
python genes/human/BRIX1/BRIX1-bioinformatics/contacts.py 8FKP.cif.gz
```

Human Protein Atlas ENSG00000113460, cellExpression summary, https://www.proteinatlas.org/ENSG00000113460.xml.

Mainly localized to the nucleoli. In addition localized to the mitotic chromosome.

HPA039614 is the antibody listed for BRIX1 cellular immunofluorescence. Its RRID in the Human Protein Atlas XML record is AB_10963698.

Checked by codex on 2026-12-20.

InterPro2GO, IPR007109, Brix domain. Source https://current.geneontology.org/ontology/external2go/interpro2go.

InterPro:IPR007109 Brix domain > GO:rRNA binding ; GO:0019843
InterPro:IPR007109 Brix domain > GO:rRNA processing ; GO:0006364
