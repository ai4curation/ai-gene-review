# Protein identity and TreeGrafter assignment

The archived protein record for CBS 138 is UniSave Q6FPH0 version 128, sequence version 1 (2 September 2026). UniProt marks the live accession deleted from its sequence source. The archived entry identifies CAGL0J03894g, CGD CAL0133636 and the deposited structure 3EEJ. QuickGO still supplies eight annotations under Q6FPH0. [UniSave record](https://rest.uniprot.org/unisave/Q6FPH0?format=txt&versions=128) · [UniProt accession status](https://rest.uniprot.org/uniprotkb/Q6FPH0.json)

I compared the RCSB polymer entity field `entity_poly.pdbx_seq_one_letter_code_can` to the sequence in the archived flat file. The first 217 residues of 3EEJ entity 1 match all 217 residues of Q6FPH0. The ten additional C-terminal residues belong to the deposited construct. This identifies the assayed protein independently of its database display name. [3EEJ entity 1](https://data.rcsb.org/rest/v1/core/polymer_entity/3EEJ/1)

In the repository's PANTHER 19 release, `PantherRelease.locate_node("PTN008732486")` returns PTHR48069, AN111. PTN008732486 is the Saccharomycetaceae speciation node with S. cerevisiae Dfr1 and Eremothecium gossypii DHFR as its two leaves. The leaf identifiers returned by `tree.leaves_below("AN111")` are AN112 (PTN000167372, P07807) and AN113 (PTN000167373, Q75BZ5). The lineage contains the ancestral catalytic and pathway node PTN000167322 and the eukaryotic mitochondrial node PTN000556119. The assigned node is the graft point for the electronic rows. The eight-row GOA snapshot contains no IBA.

The 2008 enzyme-assay paper deposited 3CSE. Its entity 1 also matches Q6FPH0 across the entire native chain. Reproduce both comparisons offline with `python genes/CANGA/CAGL0J03894g/CAGL0J03894g-bioinformatics/compare.py` from the repository root. The two FASTA files are the RCSB polymer-entity downloads. [3CSE entity 1](https://www.rcsb.org/fasta/entity/3CSE_1/display) · [3EEJ entity 1](https://www.rcsb.org/fasta/entity/3EEJ_1/display)

To verify the PANTHER result with a local release 19 SQLite file, run the following from the repository root.

```sh
uv run python - .cache/panther_release/PANTHER19.0.sqlite <<'PYTHON'
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
family, node = release.locate_node("PTN008732486")
tree = release.tree(family)
print(family, node, tree.nodes[node].taxon)
print([tree.nodes[leaf].long_id for leaf in tree.leaves_below(node)])
print([tree.ptn_of[ancestor] for ancestor in tree.lineage(node)])
PYTHON
```

## Microscopy of the budding yeast ortholog

Huh et al. scored YOR236W in their GFP localization survey. The row below gives the systematic name, gene name and localization from their original data table, retrieved on 2026-12-24. It describes the S. cerevisiae ortholog. [Huh et al. (2003)](https://pubmed.ncbi.nlm.nih.gov/14562095/) · [GFP survey data](https://yeastgfp.yeastgenome.org/allOrfData.txt)

```text
YOR236W	DFR1	cytoplasm,mitochondrion
```
