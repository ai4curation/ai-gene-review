# Phenylalanine in the Sal-1 cytosolic PheRS assembly

The four phenylalanine-bound structures place the amino acid in contact with the alpha subunit. Across the four biological assemblies, the shortest heavy-atom distance from each modeled phenylalanine to alpha ranges from 2.62 to 2.97 Å and the shortest distance to beta ranges from 6.89 to 11.10 Å. The deposited DBREF records map alpha to A5K9S0 (PVX_081300) and beta to A5K464 (PVX_090880). The structures contain recombinant *P. vivax* protein expressed in *E. coli*. The deposited alpha sequences start at residue 266 (9UIV and 9UIX), 268 (9UIW) or 267 (9UIY) and extend to 569. The beta sequences map to residues 2–617 of A5K464. None contains tRNA, so these observations localize the amino acid substrate but leave transfer to tRNA and editing unmeasured. [9UIV](https://www.rcsb.org/structure/9UIV) · [9UIW](https://www.rcsb.org/structure/9UIW) · [9UIX](https://www.rcsb.org/structure/9UIX) · [9UIY](https://www.rcsb.org/structure/9UIY)

| Entry | Space group | Resolution (Å) | Nearest alpha (Å) | Nearest beta (Å) |
|---|---|---:|---:|---:|
| 9UIV | P 21 21 2 | 2.19 | 2.71 | 10.66 |
| 9UIW | P 21 21 2 | 2.60 | 2.62 | 6.89 |
| 9UIX | P 21 21 21 | 3.26 | 2.88, 2.97 | 10.96, 11.10 |
| 9UIY | P 43 21 2 | 3.25 | 2.75 | 10.71 |

Distances are per ligand to any copy of the indicated subunit in biological assembly 1. In 9UIX the two phenylalanines have distinct coordinates (chains A and C, respectively). In the other entries the second ligand is a symmetry copy of the first and gives the same pair of distances. The four depositions span three space groups. They are structural observations from the same series. [Distances for every ligand](sal1-phe-distances.tsv)

To reproduce the table, run these commands from this directory. The script reads each chain-to-UniProt assignment from the entry and measures every positive-occupancy non-hydrogen ligand atom against the mapped protein atoms, including modified residues and symmetry-related subunits in the assembly file. All four inputs are version 1.0 of the X-ray entries, released on 2026-11-04. The adenylate-analogue deposition 9UIZ has a different ligand and is outside this comparison. [9UIZ](https://www.rcsb.org/structure/9UIZ)

```sh
inputs=$(mktemp -d)
for entry in 9UIV 9UIW 9UIX 9UIY; do
    for ext in pdb pdb1.gz; do
        curl -fsSL "https://files.rcsb.org/download/$entry.$ext" -o "$inputs/$entry.$ext"
    done
done
python3 measure_assembly_contacts.py PHE "$inputs" 9UIV 9UIW 9UIX 9UIY > "$inputs/distances.tsv"
diff -u sal1-phe-distances.tsv "$inputs/distances.tsv"
```
