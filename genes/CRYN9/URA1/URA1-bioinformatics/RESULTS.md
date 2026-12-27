# URA1 product identity and PANTHER node placement

## RefSeq product name

The [versioned RefSeq record](https://www.ncbi.nlm.nih.gov/protein/XP_012048139.1) returned the following GenPept header. Only the identifying header was retained.

```text
LOCUS       XP_012048139             536 aa            linear   PLN 04-APR-2018
DEFINITION  dihydroorotate dehydrogenase (fumarate) [Cryptococcus neoformans
            H99].
ACCESSION   XP_012048139
VERSION     XP_012048139.1
```

## PANTHER 19.0

TreeGrafter uses PTN000941237 (CNC04130, UniProtKB Q5KK62) as the reference leaf for H99 J9VIA6. In the local PANTHER 19.0 release this leaf descends from class 2 node PTN000234184 and mitochondrial eukaryotic node PTN000234186. The leaf is the JEC21 reference sequence. H99 carries electronic TreeGrafter rows, with no IBA rows in its GOA file.

Reproduce the ancestry check in the repository environment using the local PANTHER 19.0 SQLite file as the argument. The ancestral GO assertions can be read in `interpro/panther/PTHR48109/PTHR48109-paint.tsv`.

```sh
python - /path/to/PANTHER19.0.sqlite <<'PYTHON'
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
family, leaf = release.locate_node("PTN000941237")
tree = release.tree(family)
print(tree.nodes[leaf].long_id)
print([tree.ptn_of[node] for node in tree.lineage(leaf)])
PYTHON
```
