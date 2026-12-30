# Yeast Nop7 contacts with 25S rRNA in 6ELZ

In yeast 6ELZ model 1, 60 distinct Nop7 residues and 48 distinct 25S rRNA nucleotides have a partner atom within 4.0 Å.

The input is the asymmetric unit of the deposited *Saccharomyces cerevisiae* pre-60S particle. The calculation compares label chain MA (entity 39, pescadillo homolog Nop7) with label chain A (entity 1, 25S rRNA). It uses heavy atoms with positive occupancy and counts each polymer position (`label_seq_id`) once per chain when any of its atoms is at most 4.0 Å from a partner atom. These counts describe proximity in the deposited yeast particle. They do not measure binding affinity or identify a contact site in *Anopheles gambiae*. [RCSB entry 6ELZ](https://www.rcsb.org/structure/6ELZ)

## Reproduction

Run from the repository root with Biopython and SciPy available. The reported counts were obtained with Biopython 1.85 and SciPy 1.16.1. The checksum identifies the compressed input.

```bash
workdir=$(mktemp -d)
curl --fail --location --output "$workdir/6ELZ.cif.gz" https://files.rcsb.org/download/6ELZ.cif.gz
printf '%s  %s\n' 4aa0f49011b7c41e6093f83f1eb4c362b65c3f4b2ee051ce9c505bc39c98c433 "$workdir/6ELZ.cif.gz" | sha256sum --check
python genes/ANOGA/AGAP007112/AGAP007112-bioinformatics/contacts.py "$workdir/6ELZ.cif.gz"
```
