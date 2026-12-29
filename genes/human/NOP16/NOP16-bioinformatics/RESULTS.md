# NOP16 contacts in a human pre-60S particle

PDB 8FKP, model 1. Author chain SZ is human NOP16; L1, L2 and L3 are 5.8S rRNA, ITS2 and 28S rRNA. The script counts each modeled protein heavy atom once per RNA if it has a neighbor closer than 4.0 Å. Distances apply to the deposited structure and do not measure affinity or the sequence requirements for binding. [PDBe entry](https://www.ebi.ac.uk/pdbe/entry/pdb/8fkp) · [Source structure](https://files.rcsb.org/download/8FKP.cif.gz)

```text
8FKP SZ (NOP16) to L1 (5.8S rRNA): minimum 2.82 Å, 8 NOP16 heavy atoms within 4.0 Å.
8FKP SZ (NOP16) to L2 (ITS2): minimum 19.70 Å, 0 NOP16 heavy atoms within 4.0 Å.
8FKP SZ (NOP16) to L3 (28S rRNA): minimum 2.39 Å, 118 NOP16 heavy atoms within 4.0 Å.
```

Run `python measure_contacts.py 8FKP.cif.gz` with Biopython and SciPy. The compressed file used here had SHA-256 `e3ab3025eac160cb9b7735a5910cbc0a48b9d9180a8394ca83819f8a491454d9`.
