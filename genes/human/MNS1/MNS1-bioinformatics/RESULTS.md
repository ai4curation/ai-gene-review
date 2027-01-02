# MNS1 in axonemal doublet microtubules

## Structural assignments

The 7UNG human respiratory doublet assigns Q8NEH6 to entity 10, author chains B and C. Human respiratory axoneme 8J07 assigns the same accession to entity 22. In bovine tracheal doublet 7RRO, the protein is Q2KIQ2 (entity 6). These assignments identify the structural component independently of the immunofluorescence signal in nasal cells. The preparations do not resolve the distribution of MNS1 along the length of a human sperm tail.

Two algal models independently map the PTHR19265 leaf A0A2K3CRG7 to a Chlamydomonas reinhardtii flagellar doublet. In 6U42 the deposited protein name is FAP127 (entity 6). In 8GLV the same accession is entity 5. The structure paper reports end-to-end association of FAP127 in the doublet lumen. The models establish flagellar localization on the algal branch. They measure neither dependence of algal cilium assembly on FAP127 nor the extent of compensation after its loss.

Run `python genes/human/MNS1/MNS1-bioinformatics/source_records.py` to retrieve the original deposited entity descriptions from RCSB and the organism, chains and UniProt mappings from PDBe. The assignments are in `structures.json`. The same script extracts the original HPA captions for antibody HPA039975 into `hpa.txt` and selected IntAct PSI-MITAB columns into `interactions.tsv`. The interaction table preserves the original participant and method fields. Multiple assay records can describe one pair.

## Family placement

Human Q8NEH6 and algal A0A2K3CRG7 meet at the Eukaryota root PTN000443873. They share 144 identical residues across 480 paired PANTHER match columns. The Monosiga brevicollis protein A9VCM6 shares 175 of 484 paired residues with human MNS1. Sequence conservation establishes homology but cannot locate the Monosiga protein in a cell. Mammalian and fish experimental proteins belong to the animal branch of the Metazoa–Choanoflagellida node PTN001059821. Human CFAP53 is in a different PANTHER family (PTHR31183), despite its reported functional overlap with MNS1.

Run `python genes/human/MNS1/MNS1-bioinformatics/family.py` from the repository root with the PANTHER 19.0 release database installed. The resulting `family.tsv` reports the MRCA, leaf identifiers, and residue counts for each comparison. Columns carrying a gap in either sequence are omitted from the identity denominator.

All 48 terminal leaves below PTN000443873 in the PANTHER 19.0 PTHR19265 tree carry the subfamily assignment PTHR19265:SF0. The six accessions in family.tsv are the subset used for the alignment comparison. The full count can be reproduced from the release database.

```python
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR19265")
print(tree.ptn_of[tree.root], Counter(tree.subfamily_of[leaf] for leaf in tree.leaves_below(tree.root)))
```
