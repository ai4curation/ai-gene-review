# OPALIN ligand-interface alignment

Run `python interpro/panther/PTHR21102/PTHR21102-bioinformatics/interface.py` from the repository root after `just fetch-panther-release`. The script uses the PANTHER 19.0 alignment and counts positions on the ungapped mouse row. Residue numbers K23 and D26 refer to the mouse sequence.

Accession | Mouse K23 column | Mouse D26 column
--- | --- | ---
Q7M750 | K | D
Q96PE5 | K | D
F6T2B6 | I | D

Mouse Q7M750 and human Q96PE5 retain both residues. Monodelphis domestica F6T2B6 has isoleucine at the mouse K23 column. This comparison does not measure binding affinity or membrane residence.
