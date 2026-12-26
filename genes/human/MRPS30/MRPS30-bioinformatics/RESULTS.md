# Human mL65 in the mitochondrial large subunit

PDBe assigns Q9NP92 to author chain s in the human 39S large subunit (3J7Y) and in the intact particles 3J9M and 7QI4. In 3J7Y and 7QI4 the protein contacts 16S rRNA and mL37. The models contain 83 and 85 distinct mL65 residue–16S nucleotide pairs within 4 Å, respectively. [Chain mappings and publication identifiers](chains.tsv) · [Coordinate results](structure.txt)

Reactome includes the Q9NP92 entity R-HSA-5368258 in the 33-component mitochondrial 28S small subunit. Its 54-component 39S large subunit excludes this entity. Both subunits occur in the 55S record. [Reactome component lookups](subunits.tsv)

Castello et al. Table S1 identifies MRPS30 (NP_057724) in the crosslinked human HeLa mRNA interactome. The control column records “not identified.” The second extracted row establishes that MRPS30 was detected in whole-cell lysate. [PMID:22658674 Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1) [Extracted rows](capture.tsv)

## Reproduction

Run these commands from the repository root in the project environment. Chain assignments come from PDBe and the publication mapping from RCSB. The coordinate script reads the primary conformation of model 1, excludes hydrogen atoms and uses author numbering for contacts. It prints the SHA-256 digest of the uncompressed mmCIF input for each model.

```sh
b=genes/human/MRPS30/MRPS30-bioinformatics
curl -fL 'https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1' -o castello-table-s1.xls
python "$b/capture.py" castello-table-s1.xls > capture.tsv  # requires xlrd
python "$b/chains.py" > chains.tsv
python "$b/structure.py" > structure.txt
python "$b/subunits.py" > subunits.tsv
```
