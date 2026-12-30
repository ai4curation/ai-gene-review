# MTRES1 structural contacts and family alignment

In the human 7A5H rescue intermediate, the nearest modeled heavy-atom pairs between MTRES1 and the P-site tRNA, MTRFR and 16S rRNA are 2.35, 2.75 and 2.41 Å apart, respectively. These distances describe proximity in one fitted model. The TSV identifies both atoms in each pair. The measurement uses model 1, author chain and residue numbering, polymer heavy atoms and the primary conformer. Uncompressed coordinate SHA-256 is `0afbf8a4abf7d3e9de54659e1777d67ca91c3497093c8876b4e91e6e2be06465`. [7A5H](https://www.rcsb.org/structure/7A5H) · [Measurements](contacts.tsv)

The family analysis maps five positions in Q9P0P8 to the PANTHER 19.0 family alignment. It counts identities over all leaves below PTN000341770. The tree lookup also reports the pinned placement of P71020 and PTN000216478. [Alignment and placements](family.txt)

The database queries follow MTRES1 through the output or input rescue complex for the two Reactome events and retrieve the mouse mitochondrial annotation from QuickGO. [Database records](records.tsv)

Run from the repository root with the project environment active. The scripts write results to standard output.

```sh
d=genes/human/MTRES1/MTRES1-bioinformatics
python "$d/contacts.py" | diff "$d/contacts.tsv" -
python "$d/family.py" .cache/panther_release/PANTHER19.0.sqlite | diff "$d/family.txt" -
python "$d/records.py" | diff "$d/records.tsv" -
```
