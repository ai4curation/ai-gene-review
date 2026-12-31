# PTHR36879 membership and sequence evidence

PANTHER release 19.0 places all eleven leaves below PTN002199075 in SF1. All eleven are placental mammals. The human sequence covers all 130 residues of Swiss-Prot A6NGS2. The [InterPro match for PF15039](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF15039/protein/uniprot/A6NGS2/) covers residues 1–111 of A6NGS2. The last two columns count exact identities to human in that match and in the remaining 19 positions. Coverage counts residues opposite an occupied human position.

Species | Accession | Subfamily | Tree node | Coverage / 130 | Identities / 111 | Identities / 19
--- | --- | --- | --- | ---: | ---: | ---:
HUMAN | A6NGS2 | PTHR36879:SF1 | PTN002532763 | 130 | 111 | 19
PANTR | A0A2I3TD50 | PTHR36879:SF1 | PTN005106885 | 130 | 110 | 19
GORGO | G3RB86 | PTHR36879:SF1 | PTN002863796 | 130 | 108 | 19
MACMU | A0A5F8A3B5 | PTHR36879:SF1 | PTN002863797 | 130 | 102 | 19
MOUSE | Q3UNU4 | PTHR36879:SF1 | PTN002199092 | 130 | 75 | 9
RAT | P0C7N2 | PTHR36879:SF1 | PTN002443548 | 130 | 78 | 9
BOVIN | G3N1M6 | PTHR36879:SF1 | PTN002199079 | 128 | 85 | 8
PIG | A0A287B8B3 | PTHR36879:SF1 | PTN005106886 | 121 | 72 | 7
HORSE | A0A3Q2GWN7 | PTHR36879:SF1 | PTN008071412 | 130 | 81 | 7
FELCA | A0A2I2U763 | PTHR36879:SF1 | PTN002199085 | 130 | 81 | 8
CANLF | A0A8I3RQH1 | PTHR36879:SF1 | PTN002199086 | 130 | 82 | 7

The family endpoint in InterPro returned HTTP 404 on 2026-12-27. The entries CSV is derived from the [reviewed UniProtKB membership query](https://rest.uniprot.org/uniprotkb/search?query=%28xref%3Apanther-PTHR36879%29%20AND%20%28reviewed%3Atrue%29&format=tsv&fields=accession,gene_primary,protein_name,organism_name,organism_id,length,xref_alphafolddb,xref_panther). All three reviewed accessions also map to SF1 in the release tree. The CSV lengths are the current Swiss-Prot record lengths. The identity counts use release 19.0 alignment sequences.

Run from the repository root against the PANTHER release 19.0 database.

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR36879")
alignment = release.alignment("PTHR36879")
human_node = next(n for n in tree.leaves_below(tree.root) if tree.leaf(n).accession == "A6NGS2")
human = alignment[human_node].upper()
columns = [i for i, aa in enumerate(human) if aa != "-"]
assert len(columns) == 130
for node in tree.leaves_below(tree.root):
    leaf = tree.leaf(node)
    sequence = alignment[node].upper()
    matches = [sum(sequence[i] == human[i] for i in region) for region in (columns[:111], columns[111:])]
    coverage = sum(sequence[i] != "-" for i in columns)
    print(leaf.organism, leaf.accession, tree.subfamily_of[node], tree.ptn_of[node], coverage, *matches, sep=" | ")
```
