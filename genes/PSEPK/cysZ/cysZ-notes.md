# CysZ (PP_0785)

KT2440 CysZ shares 192 identical residues across 242 aligned pairs with Pseudomonas fragi CysZ (6D79), 183/240 with Pseudomonas denitrificans CysZ (6D9Z), and 110/236 with Escherichia coli CysZ (P0A6J3). [P. fragi 6D79](https://www.rcsb.org/structure/6D79) · [P. denitrificans 6D9Z](https://www.rcsb.org/structure/6D9Z) · [E. coli CysZ](https://www.uniprot.org/uniprotkb/P0A6J3/entry)

Full-length UniProt sequences were aligned globally with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. Counts are identical residues over positions occupied in both sequences. The PDB-mapped reference sequences were A0A266ZUX4 and A0A9X7N1F6, respectively.

Assur Sanghai et al. measured sulfate flux in reconstituted Pseudomonas CysZ homologs and found that an imposed proton or sodium gradient did not drive sulfate accumulation. The authors report that flux in those homologs is “not thermodynamically coupled to the proton gradient” and describe channel-like transport. These measurements support sulfate transport in KT2440 by homology. They leave both coupling stoichiometry and affinity of the KT2440 protein unmeasured. [Assur Sanghai et al., 2018](https://elifesciences.org/articles/27829)

Zhang et al. observed pH- and uncoupler-sensitive sulfate uptake for E. coli CysZ and interpreted it as proton-gradient-driven transport. This E. coli result underlies the proton-dependent assignment in the CysZ family. [Zhang et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24657232/)

O’Connell identifies PP_0785 as cysZ in the KT2440 sulfur map. Chapter 3 describes a combined transporter phenotype, but its Table 2 omits cysZ from the ST7 genotype. Residual growth above 100 µM sulfate is compatible with uptake through intact CysZ and provides weak indirect support. Other uptake routes remain possible; ST7 does not isolate CysZ activity. [Thesis, chapters 1 and 3](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf)

The [assimilatory sulfate reduction module](../../../modules/aps_dependent_assimilatory_sulfate_reduction.yaml) treats import as an upstream boundary. The reviewed protein acts in substrate acquisition.

Evidence was reviewed manually. The FEBA lookup returned no accessible KT2440 fitness data.
