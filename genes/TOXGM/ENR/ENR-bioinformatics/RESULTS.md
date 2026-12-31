# RH ENR and the ME49 reference protein

The comparison uses the RH precursor Q6UCJ9, the local ME49 UniProtKB record A0A125YZR0 (sequence version 1) and the canonical polypeptide sequence of each PDBe entity. Each chain was searched as a contiguous sequence over the entire precursor. The comparison includes deposited residues even when electron density is absent.

RH Q6UCJ9 and ME49 A0A125YZR0: 417 and 417 residues, identical: True.

2O2S chains A,B: 315 residues match ME49 103–417 exactly. Source: Toxoplasma gondii RH. Host: Escherichia coli.

2O50 chains A,B: 315 residues match ME49 103–417 exactly. Source: Toxoplasma gondii RH. Host: Escherichia coli.

The 102 residues preceding the crystallized sequence are present in both strain records. The construct boundary does not establish the native processing site. The apo and ligand-bound deposits have the same protein sequence.

Run `python3 compare_constructs.py` to repeat the comparisons. Sources are [Q6UCJ9](https://www.uniprot.org/uniprotkb/Q6UCJ9/entry), [2O2S](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/2o2s) and [2O50](https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/2o50).
