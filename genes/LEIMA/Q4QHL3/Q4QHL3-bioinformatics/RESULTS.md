# eL33 contacts in the parental L. major ribosome

Rajan et al. describe the two preparations. “To understand the structural implication of Ψ512 on the ribosome, we studied the 3D structure of L. major ribosomes using cryo-EM. Intact vacant 80S ribosomes were purified from cells expressing Cas9 (PS), and from LM32Cs3H1 sKO cells and subjected to cryo-EM data collection.” [PMID:38722744, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11156624/)

The deposited parental model is [PDB 8OVJ](https://www.rcsb.org/structure/8OVJ). Its eL33 polymer (entity 75, author chain g, label chain WB) matches Q4QHL3 over all 144 residues. The two Friedlin genome translations, CAJ02338.1 and CAJ07960.1, have the same sequence. The structure identifies the gene product but cannot distinguish the two loci. [Polymer identity and sequence mapping](https://data.rcsb.org/rest/v1/core/polymer_entity/8OVJ/75)

## Ribosomal RNA contacts

In 8OVJ, eL33 Lys83 NZ is 2.35 Å from C475 OP1 of LSUα rRNA (author chain 1). Arg96 NH2 is 2.44 Å from C67 OP1 of SR6 (chain 6), and Arg133 NH2 is 2.75 Å from G1442 O6 of LSUβ rRNA (chain 2). These are distances between modeled heavy atoms, which establish contact with the RNA in the assembled particle. They do not measure binding affinity or the effects of individual residues.

I selected model 1 and atoms of positive occupancy from the deposited mmCIF, excluded hydrogen and deuterium, and found the shortest Euclidean distance from eL33 to each large-subunit RNA polymer. The three RNA chains above had a minimum below 4 Å. Atom and residue names use author numbering. The RNA names follow this deposition.

To reproduce the measurement, download [8OVJ.cif.gz](https://files.rcsb.org/download/8OVJ.cif.gz) and run `python contacts.py 8OVJ.cif.gz` with SciPy installed. The compressed file used here has SHA-256 `d05a3417d11f36b10849cfff18aa143303ef966410693fb9ae251ba07bccb3a6`.
