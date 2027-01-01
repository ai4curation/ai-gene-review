# NDUFB5 contacts in human respiratory complex I

Human SGDH (NDUFB5, O43674, author chain a) lies against four membrane-arm subunits in the deposited 5XTD model. As a distance control, NDUFS8 is resolved in the same structure, in the peripheral arm. [5XTD structure and experimental details](https://www.rcsb.org/structure/5XTD)

| Partner | Author chain | Minimum (Å) | Heavy-atom pairs within 4 Å | Distinct residue pairs within 4 Å |
|---|---|---:|---:|---:|
| ND4 (P03905) | r | 2.11 | 63 | 30 |
| ND5 (P03915) | l | 3.26 | 6 | 3 |
| NDUFB10 (O96000) | d | 2.25 | 166 | 46 |
| NDUFB11 (Q9NX14) | e | 2.24 | 80 | 25 |
| NDUFS8 (O00217) | B | 48.14 | 0 | 0 |

At 4 Å, SGDH contacts 30 residue pairs with ND4, 3 with ND5, 46 with NDUFB10 and 25 with NDUFB11. NDUFS8 has no contacts at this cutoff. This supports adjacency and shows that the extent of the modeled interfaces varies. The shortest interchain distance, 2.11 Å to ND4, is unusually short for a nonbonded heavy-atom contact. At 3.70 Å map resolution, atomic positions and counts near the cutoff depend on the fit. These measurements cannot establish a particular bond or its strength.

## Reproduction

Run `just contacts` in this directory and compare stdout with `contacts.tsv`. The recipe uses the locked Python environment, downloads the coordinate deposit and the PDBe SIFTS UniProt mapping, and reports input hashes to stderr. For a saved pair of inputs, `contacts.py` also accepts `--coordinates` and `--sifts`. [Coordinate file](https://files.rcsb.org/download/5XTD.cif.gz) · [SIFTS mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/5xtd)

The script matches the SIFTS label and author chain IDs, restricts each protein to its mapped residue ranges, and uses model 1 of the deposited asymmetric unit. It selects protein ATOM coordinates, removes H and D and uses the unlettered or A alternate position. For each pair of chains it measures the minimum Euclidean distance over all selected atoms. A residue pair counts once when any of its atom pairs lies within the inclusive cutoff.

Inputs retrieved 2027-01-01, SHA-256:

- Decompressed mmCIF: `7bee4569638b05a2b23709f17b51b28ed56c50b0d2df19d86028a490ad29ac32`
- PDBe SIFTS JSON: `9f6da834b12338a95475ed21bab7b1c88583fb9b314c62b639e3e7e5ca9847ae`

- [x] Protein accessions are command-line inputs. Chain IDs and distances come from the source data.
- [x] The five comparisons completed and their machine-readable output is in `contacts.tsv`.
- [x] Running `just reverse` with ND4 as the query and SGDH as partner reproduced 2.11 Å, 63 atom pairs and 30 residue pairs.
