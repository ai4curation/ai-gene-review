# CFAP299 source observations

## Residue-independent structural identifications

PDB entry, entity, author chain, molecule name, organism, InterPro-mapped UniProt accession and primary publication. Compared PDBe entry molecules and publications with the InterPro structure-to-PTHR33588 chain mappings on 2026-12-28. 9FGP is an isolated crystal structure. Its UniProt cross-reference maps to residues 92–229.

https://www.ebi.ac.uk/interpro/api/structure/pdb/entry/panther/PTHR33588/

PDBe endpoints: https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/8j07 and https://www.ebi.ac.uk/pdbe/api/pdb/entry/publications/8j07 (substitute the entry identifier for each structure).

```text
8GLV | 83 | GK | Cilia- and flagella-associated protein 299 | Chlamydomonas reinhardtii | A0A2K3D8T3 | 37258679
8J07 | 79 | i3 | Cilia- and flagella-associated protein 299 | Homo sapiens | Q6V702 | 37258679
9E5C | 16 | 0z | Cilia- and flagella-associated protein 299 | Trypanosoma brucei brucei TREU927 | Q382P6 | 40080582
9FGP | 1 | A | Cilia- and flagella-associated protein 299 | Homo sapiens | Q6V702 | no primary PMID listed
9FQR | 121 | Kr | Cilia- and flagella-associated protein 299 | Bos taurus | Q2YDG2 | 39743588
```

RCSB identifies Q6V702 and author chain i3 in [8J07 entity 79](https://data.rcsb.org/rest/v1/core/polymer_entity/8J07/79). Its [entry record](https://www.rcsb.org/structure/8J07) links the model to PMID:37258679.

## Location mapping and mouse donor

UniProt subcellular vocabulary mapping (2026-08-03 release): https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/uniprotkb_sl2go

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634
```

Reviewed mouse UniProt entry https://rest.uniprot.org/uniprotkb/Q810M1.txt

```text
CC   -!- SUBCELLULAR LOCATION: Cytoplasm {ECO:0000269|PubMed:30820741}. Nucleus
CC       {ECO:0000269|PubMed:30820741}. Note=Mainly cytoplasmic.
CC       {ECO:0000269|PubMed:30820741}.
DR   STRING; 10090.ENSMUSP00000079208; -.
```

## NRF2 interaction records

IntAct MITAB fields 1, 2, 7, 9, 12 and 14 identify both proteins, the assay, publication, interaction type and record ID. These records belong to the same publication. https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q6V702?format=tab25

```text
uniprotkb:Q16236 | uniprotkb:Q6V702 | psi-mi:"MI:0397"(two hybrid array) | pubmed:32911434|imex:IM-27648 | psi-mi:"MI:0915"(physical association) | intact:EBI-25429105|imex:IM-27648-45
uniprotkb:Q16236 | uniprotkb:Q6V702 | psi-mi:"MI:0397"(two hybrid array) | pubmed:32911434|imex:IM-27648 | psi-mi:"MI:0915"(physical association) | intact:EBI-25429116|imex:IM-27648-345
uniprotkb:Q16236 | uniprotkb:Q6V702 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:32911434|imex:IM-27648 | psi-mi:"MI:0915"(physical association) | intact:EBI-25429341|imex:IM-27648-161
```

## Human Protein Atlas

The cell-line study uses HPA043383, graded Approved. Immunofluorescent staining of human cell line A-431 shows localization to plasma membrane and cytosol. https://www.proteinatlas.org/ENSG00000197826.xml

## Family survey

PANTHER 19.0 reference alignment and tree: 47 SF1 sequences in 39 species. The QuickGO experimental descendant query (ECO:0000269) for each accession returned hits for Q6V702, Q810M1, Q9VFY6. A separate search of the family node GAF found no IBD, IRD or IKR assertion. InterPro reports 1,300 protein matches. The five reviewed members in the entries CSV form a smaller set.
