# CysW (PP_5169)

CysW (PP_5169) is identical to E. coli K-12 CysW (P0AEB0) at 147 of 284 aligned residue pairs. The reviewed E. coli entry places the permease in the “Cell inner membrane”. [Reviewed CysW](https://www.uniprot.org/uniprotkb/P0AEB0/entry)

Full-length UniProt sequences were aligned globally with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. Counts are identical residues over positions occupied in both sequences.

Sirko and colleagues identified CysT and CysW as the membrane components, CysA as the ATP-binding component, and Sbp and CysP as alternative periplasmic receptors in the E. coli K-12 sulfate/thiosulfate importer. In the double binding-protein mutant neither sulfur source supported growth, whereas either single mutation left uptake sufficient for growth. This is an assay of the E. coli system. [Sirko et al., 1995](https://pubmed.ncbi.nlm.nih.gov/7608089/) · [Sirko et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2188958/)

O’Connell assigns CysAWU and Sbp-I/II to active sulfate uptake in KT2440. The combined mutant ST7 retained growth on sulfate, with a growth defect at low sulfate. This result constrains the collective uptake capacity. It does not establish the affinity or substrate range of an individual protein. [Thesis, chapter 3, Fig. 2B and Table 2](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf)

KT2440 CysA (PP_5168), CysW, CysU and Sbp-II occupy consecutive loci. Sbp-I (PP_4305) is encoded elsewhere. SULabcpp in iJN1463 assigns the same membrane subunits to sulfate uptake with either receptor. Its TSULabcpp assignment is a prediction. [iJN1463 sulfate transport](https://biggdata.ucsd.edu/models/iJN1463/reactions/SULabcpp) · [iJN1463 thiosulfate transport](https://biggdata.ucsd.edu/models/iJN1463/reactions/TSULabcpp)

The [assimilatory sulfate reduction module](../../../modules/aps_dependent_assimilatory_sulfate_reduction.yaml) treats import as an upstream boundary. The reviewed protein acts in substrate acquisition.

Evidence was reviewed manually. The FEBA lookup returned no accessible KT2440 fitness data.
