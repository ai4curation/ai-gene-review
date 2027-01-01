# PRR19 source records

## Protein pairs from the human interactome screen

Selected IntAct MITAB columns identify the two accessions, method, publication and interaction record. [IntAct A6NJB7](https://www.ebi.ac.uk/intact/search?query=A6NJB7)

uniprotkb:Q15323 | uniprotkb:A6NJB7 | psi-mi:"MI:1356"(validated two hybrid) | imex:IM-23318|pubmed:25416956 | intact:EBI-10553126|imex:IM-23318-35547

uniprotkb:A6NJB7 | uniprotkb:P50222 | psi-mi:"MI:1356"(validated two hybrid) | imex:IM-23318|pubmed:25416956 | intact:EBI-10495194|imex:IM-23318-29886

## Subcellular location mapping and mouse donor

These are the crosswalk lines used in the two composite IEA rows. [UniProt subcellular location to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

UniProtKB-SubCell:SL-0468 Chromosome > GO:chromosome ; GO:0005694

UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634

The mouse UniProt entry maps the Ensembl protein in the two composite annotations to the same Prr19 product. [UniProt B2RW88](https://www.uniprot.org/uniprotkb/B2RW88/entry)

DR   Ensembl; ENSMUST00000080288.5; ENSMUSP00000104047.2; ENSMUSG00000058741.5.

## Released PANTHER tree

Release 19.0. Counts include every leaf below the root. The common ancestor is the lowest shared node of the indicated accessions. The PAINT slice lookup returned zero node assertions. [PTHR37346](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR37346)

PTHR37346 | root PTN008445842 (Mammalia) | 25 nodes | 13 leaves in SF1 | 0 duplication nodes

A6NJB7 and B2RW88 | common ancestor PTN002204305 | Euarchontoglires | SPECIATION

HUMAN|HGNC=33728|UniProtKB=A6NJB7 | PTN002532876 | PTHR37346:SF1

MOUSE|MGI=MGI=3648539|UniProtKB=B2RW88 | PTN002204308 | PTHR37346:SF1

BOVIN|Ensembl=ENSBTAG00000013283|UniProtKB=Q0P5M0 | PTN002204299 | PTHR37346:SF1

The following check reads the PANTHER 19.0 reconciled tree from the repository release database. It can be run from the repository root with the project Python environment.

```python
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR37346")
leaves = tree.leaves_below(tree.root)
events = Counter(node.event for node in tree.nodes.values())
print(tree.ptn_of[tree.root], tree.nodes[tree.root].taxon, len(tree.nodes), len(leaves))
print(Counter(tree.subfamily_of[leaf] for leaf in leaves), events["DUPLICATION"])
mouse = tree.find_leaf("UniProtKB:B2RW88")
human = tree.find_leaf("UniProtKB:A6NJB7")
ancestor = tree.mrca(mouse, human)
print(tree.ptn_of[ancestor], tree.nodes[ancestor].taxon, tree.nodes[ancestor].event)
```

```text
PTN008445842 Mammalia 25 13
Counter({'PTHR37346:SF1': 13}) 0
PTN002204305 Euarchontoglires SPECIATION
```
