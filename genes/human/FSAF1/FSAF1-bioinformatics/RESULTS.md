# FSAF1 contacts in two human small-subunit processomes

[Singh et al., PMID:34516797](https://doi.org/10.1126/science.abj5338) deposited the pre-A1 and pre-A1* coordinates as [7MQ8](https://www.rcsb.org/structure/7MQ8) and [7MQ9](https://www.rcsb.org/structure/7MQ9). Author chain NE is human Q8NDD1, L1 is 18S rRNA, L2 is U3 snoRNA and SL is FCF1 (UTP24). The structures resolve these contacts in the context of the assembled precursor.

To reproduce the table, use the deposited mmCIF coordinates of model 1. Select `_atom_site.group_PDB = ATOM` with positive occupancy and omit hydrogen and deuterium. Use `auth_asym_id` to select NE and each partner. For L1 and L2 retain only residues A, C, G and U. For each partner atom, measure the Euclidean distance between its Cartesian coordinates and the nearest NE atom. Report the minimum and the number of distinct partner residues with any atom within 4.0 Å. Residue and atom names below use author numbering. Distances describe fitted coordinates at nominal resolutions of 3.60 and 3.87 Å, respectively. They do not measure affinity.

Run the following from this directory with Python 3.10 or later, Biopython and SciPy. The script prints the Markdown table below.

```sh
curl -fLO https://files.rcsb.org/download/7MQ8.cif.gz
curl -fLO https://files.rcsb.org/download/7MQ9.cif.gz
python contacts.py 7MQ8.cif.gz 7MQ9.cif.gz
```

PDB | Partner chain | FSAF1 atom | Partner atom | Minimum distance (Å) | Partner residues within 4.0 Å
--- | --- | --- | --- | --- | ---
7MQ8 | L1 | LYS272:NZ | C1147:OP1 | 2.55 | 9
7MQ8 | L2 | TYR211:OH | A28:N1 | 2.89 | 7
7MQ8 | SL | ALA256:O | TYR117:OH | 2.62 | 8
7MQ9 | L1 | SER258:OG | G1141:OP1 | 2.36 | 11
7MQ9 | L2 | TYR208:OH | A22:N3 | 2.60 | 5
7MQ9 | SL | SER258:O | LYS81:NZ | 2.66 | 8
