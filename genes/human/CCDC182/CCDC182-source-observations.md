# CCDC182 source records

Retrieved 2026-12-27.

## Human to mouse Compara orthology

https://rest.ensembl.org/homology/symbol/homo_sapiens/CCDC182?target_species=mus_musculus;type=orthologues

Selected fields from the human to mouse record.

```json
{"type": "ortholog_one2one", "method_link_type": "ENSEMBL_ORTHOLOGUES", "source": {"id": "ENSG00000166329", "protein_id": "ENSP00000299415"}, "target": {"id": "ENSMUSG00000034031", "protein_id": "ENSMUSP00000036503"}}
```

## Mouse protein accession

https://rest.uniprot.org/uniprotkb/Q9D9C6.txt

```text
DR   Ensembl; ENSMUST00000037268.6; ENSMUSP00000036503.5; ENSMUSG00000034031.6.
```

## Electronic projection

https://geneontology.org/GO_REF/0000107.html

GO terms from a source species are projected onto one or more target species based on gene orthology obtained from Ensembl Compara.

## Manual transfer

https://geneontology.org/GO_REF/0000024.html

Annotations are created when a curator judges that the sequence of a protein shows high similarity to another protein that has annotation(s) supported by experimental evidence (and therefore display one of the evidence codes EXP, IDA, IGI, IMP, IPI or IEP).

## Biological process definition

https://www.ebi.ac.uk/QuickGO/term/GO:0008585

The process whose specific outcome is the progression of the female gonad over time, from its formation to the mature structure.

## PANTHER 19.0 reference tree and PAINT

PTHR37364 in the repository PANTHER release. The rows below are reference tree tips, a subset of the InterPro inventory.

Root: PTN002204636 (Theria).

```text
HUMAN|HGNC=49392|UniProtKB=A6NF36	PTHR37364:SF1
PANTR|Ensembl=ENSPTRG00000009439.2|UniProtKB=H2QDI0	PTHR37364:SF1
GORGO|Ensembl=ENSGGOG00000007454.3|UniProtKB=G3QWW9	PTHR37364:SF1
MACMU|Ensembl=ENSMMUG00000041728.2|UniProtKB=G7NHQ8	PTHR37364:SF1
MOUSE|MGI=MGI=1921547|UniProtKB=Q9D9C6	PTHR37364:SF1
RAT|RGD=1586338|UniProtKB=A0A8I6ARU1	PTHR37364:SF1
BOVIN|Ensembl=ENSBTAG00000047272.2|UniProtKB=G3MZI5	PTHR37364:SF1
PIG|Ensembl=ENSSSCG00005015132.1|UniProtKB=A0A4X1SIM1	PTHR37364:SF1
HORSE|Ensembl=ENSECAG00000002945.3|UniProtKB=F7E036	PTHR37364:SF1
FELCA|Ensembl=ENSFCAG00000001699.4|UniProtKB=M3VX42	PTHR37364:SF1
CANLF|Ensembl=ENSCAFG00845016704.1|UniProtKB=A0A8I3P2Q9	PTHR37364:SF1
MONDO|Ensembl=ENSMODG00000024485.2|UniProtKB=F7EKI8	PTHR37364:SF1
```

`just fetch-panther-paint PTHR37364` reported:

```text
PTHR37364: 23 node(s), no node-level annotations
```
