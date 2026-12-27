# B8441 Dfr1 and the crystallized enzyme

NCBI Gene 312328282 identifies the B8441 locus B9J08_02814 as DFR1. UniProt A0A2H1A674 has the same locus tag and a 204-residue sequence. The deposited NADPH holoenzyme, PDB 8A0N polymer entity 1, maps to a different C. auris accession, A0A0L0P1H8. [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/312328282) · [8A0N entity record](https://data.rcsb.org/rest/v1/core/polymer_entity/8A0N/1)

I compared the entity record's canonical sequence to the B8441 UniProt sequence. The structural construct has 213 residues. After its nine-residue N-terminal extension, 201 of 204 residues match B8441. This establishes close correspondence and leaves the B8441 allele's kinetics unmeasured. The comparison uses the deposited polymer sequence, including residues without coordinates. It can be repeated by comparing positions 10–213 of `entity_poly.pdbx_seq_one_letter_code_can` to positions 1–204 of A0A2H1A674.

The seven B8441 GOA rows are electronic. C. auris has no PAINT IBA. The PANTHER identifier in the TreeGrafter rows is a reference-tree graft point. In PANTHER 19, `locate_node("PTN004566906")` gives PTHR48069, AN110. Its three descendant leaves are S. cerevisiae P07807, E. gossypii Q75BZ5 and C. albicans Q5A5E0. The graft descends from PTN000167322 at the root and PTN000556119 in Eukaryota. The root carries DHFR and folate pathway IBDs. The mitochondrial IBD is at PTN000556119 and has mammalian seeds.

Run `python genes/CANAR/DFR1/DFR1-bioinformatics/compare.py` from the repository root to repeat the comparison offline with Biopython. The JSON files retain the sequence, reference accession, entry title and primary citation from RCSB. [8A0N polymer entity 1](https://data.rcsb.org/rest/v1/core/polymer_entity/8A0N/1) · [8A0N entry](https://data.rcsb.org/rest/v1/core/entry/8A0N)

The PANTHER graft can be checked in a local release 19 SQLite database with the following command from the repository root.

```sh
uv run python - .cache/panther_release/PANTHER19.0.sqlite <<'PYTHON'
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
family, node = release.locate_node("PTN004566906")
tree = release.tree(family)
print(family, node, [tree.nodes[n].long_id for n in tree.leaves_below(node)])
print([tree.ptn_of[n] for n in tree.lineage(node)])
PYTHON
```
