# Human PEBP1 protein identifications

The urinary, parotid and prostatic proteomics resources identify PEBP1. SI Table 2 from the prostate survey also contains PEBP4. RBPbase identifies PEBP1 in the human HeLa RNA interactome. Reactome places PEBP1 in the cytosolic RAF1-binding event. The IntAct extract distinguishes the species, interaction method and experimental record for each tested pair.

Run from this directory with Python, requests, Beautiful Soup, xlrd and openpyxl. The supplement script prints the source URLs and SHA-256 digests. [Catalog extracts](catalogs.tsv) · [RBPbase](rbp.tsv) · [Reactome](reactome.tsv) · [IntAct](interactions.tsv)

```sh
python catalogs.py > catalogs.tsv
python rbp.py > rbp.tsv
python reactome.py > reactome.tsv
cd ../../../..
python interpro/panther/PTHR11362/interactions.py PEBP1 > genes/human/PEBP1/PEBP1-bioinformatics/interactions.tsv
```
