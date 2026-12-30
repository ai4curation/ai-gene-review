# MTG1 nucleotide contacts and evidence records

For each of Asp86, Lys156 and Ser157 in human 8PK0 model 1, the coordinate analysis selects the closest pair of heavy atoms between the residue side chain and GNP 401 in author chain z. The distances are 2.46, 2.51 and 2.92 Å, respectively. They describe one modeled nucleotide-bound intermediate. The uncompressed mmCIF SHA-256 is `52f53c67c30953573d12d80cc16c9096bd3db129989d44d78d86effced6347b7`. [Deposited coordinates](https://www.rcsb.org/structure/8PK0) · [Atom pairs](contacts.tsv)

The family calculation maps the same human residues to the PANTHER 19.0 alignment and counts exact residue matches over all 224 leaves. It also tests whether Arabidopsis DGP3 descends from each of the two specified PAINT nodes. [Alignment counts and ancestry](family.txt)

The records script reads the MitoCoP supplement, Human Protein Atlas, QuickGO and IntAct. The four GOA interaction partners each have a validated two-hybrid experiment. The original array and pooled-prey experiments are included with their individual IntAct identifiers. [Source records](records.tsv) · [Interaction experiments](intact.tsv)

Run from the repository root in the project environment.

```sh
d=genes/human/MTG1/MTG1-bioinformatics
python "$d/structure.py" | diff "$d/contacts.tsv" -
python "$d/family.py" .cache/panther_release/PANTHER19.0.sqlite | diff "$d/family.txt" -
python "$d/records.py" records | diff "$d/records.tsv" -
python "$d/records.py" intact | diff "$d/intact.tsv" -
```
