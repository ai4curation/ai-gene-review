# Phenylalanine contacts in 9UIV

Taking the shortest Euclidean distance between the deposited PHE A 601 ligand atoms and protein ATOM records gives 2.71 Å to alpha (chain A) and 10.66 Å to beta (chain B).

The calculation uses all 12 ligand HETATM coordinates and all protein ATOM coordinates in deposited chains A (2485 atoms, A5K9S0) and B (4857 atoms, A5K464). Chain identities come from the DBREF records. Distances use the deposited asymmetric unit without symmetry copies. This measures proximity to phenylalanine. ATP binding requires separate evidence. [RCSB coordinate file](https://files.rcsb.org/download/9UIV.pdb)

Run `python3 measure_9uiv.py > RESULTS.md` from this directory. To reproduce with a saved coordinate file, run `python3 measure_9uiv.py /path/to/9UIV.pdb`. Input SHA-256 was `831abdd3dc3f793d0986492dbc7e0dbadc8139b681342a76c91501f42311ddb6`.
