# Sbp-I (PP_4305)

InterPro IPR005669 groups Sbp and CysP as periplasmic sulfate/thiosulfate receptors for ABC uptake. The two subfamilies differ in ligand preference. [InterPro family description](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005669/)

Sbp-I shares 173/326 identical aligned residues with Escherichia coli K-12 Sbp (P0AG78) and 157/326 with its thiosulfate-binding paralog CysP (P16700). Both E. coli proteins act in the periplasm. The comparisons use full-length sequences. [E. coli Sbp](https://www.uniprot.org/uniprotkb/P0AG78/entry) · [E. coli CysP](https://www.uniprot.org/uniprotkb/P16700/entry) · [Hryniewicz et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2188959/)

Full-length UniProt sequences were aligned globally with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. Counts are identical residues over positions occupied in both sequences.

Three of the seven sulfate-contact positions in Salmonella 1SBP differ in Sbp-I. Phe213 replaces the pocket tryptophan, eliminating its indole NH donor. The reference sulfate-contact positions are Asp11, Ser45, Ser130, Gly131, Gly132, Ala173 and Trp192. They align to Asp32, Ser66, Ser152, Gly153, Asn154, Gly194 and Phe213. [Sulfate-bound structure](https://www.rcsb.org/structure/1SBP) · [Pflugrath and Quiocho](https://pubmed.ncbi.nlm.nih.gov/3288756/)

For the structural comparison the same aligner used the resolved sequence of 1SBP chain A. I selected residues with a protein N or O atom within 3.5 Å of an oxygen of the bound sulfate in the deposited coordinates. Structure numbering follows the PDB, and KT2440 numbering follows the UniProt precursor.

KEGG assigns PP_4305 to K02048 (CysP). The CysP assignment, the closer full-length match to Sbp and the differences in the sulfate pocket leave the preferred oxyanion unresolved. No KT2440 binding assay for either ligand was identified. [KEGG PP_4305](https://www.kegg.jp/entry/ppu:PP_4305)

O’Connell assigns CysAWU and Sbp-I/II to active sulfate uptake in KT2440. The combined mutant ST7 retained growth on sulfate, with a growth defect at low sulfate. This result constrains the collective uptake capacity. It does not establish the affinity or substrate range of an individual protein. [Thesis, chapter 3, Fig. 2B and Table 2](https://backend.orbit.dtu.dk/ws/files/406857921/PhD_Thesis_-_Garret_William_O_Connell.pdf) The iJN1463 sulfate transport reaction includes either periplasmic binder as a partner. [SULabcpp](https://biggdata.ucsd.edu/models/iJN1463/reactions/SULabcpp)

The [assimilatory sulfate reduction module](../../../modules/aps_dependent_assimilatory_sulfate_reduction.yaml) treats import as an upstream boundary. The reviewed protein acts in substrate acquisition.

Evidence was reviewed manually. The FEBA lookup returned no accessible KT2440 fitness data.

Only Sbp-II has the PROSITE PS00757 and InterPro IPR034408 sulfate/thiosulfate binding-site signatures. CDD cd01005 and NCBIfam NF008106 occur on both proteins. KEGG classifications provide context; the contact alignment supplies the residue-level comparison. [Reproducible analysis](../sbp-II/sbp-II-bioinformatics/RESULTS.md)
