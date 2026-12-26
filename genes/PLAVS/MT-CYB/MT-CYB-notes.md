# Sal-1 mitochondrial cytochrome b

## Sequence and function

McIntosh et al. sequenced the mitochondrial genome of *P. vivax*. “The P. vivax mitochondrial genome was found to be 5990 base pairs in length, and displayed a gene organization identical to that of P. falciparum, P. yoelii, and P. gallinaceum.” [PMID:9763290] ENA AF055587.1 identifies Salvador I and the apocytochrome b protein AAD05206.1, which Swiss-Prot links to O63696. This establishes sequence provenance. The functional assignments below use comparative evidence.

Cytochrome b is an electron carrier within the enzyme. “Quinol oxidation at center P of the cytochrome bc(1) complex involves bifurcated electron transfer to the Rieske iron-sulfur protein and cytochrome b.” [PMID:19325183, yeast biochemistry] The Sal-1 UniProt cofactor record specifies two heme b groups by similarity to yeast P00163. In the yeast complex bound to its substrate, “Cytochrome c is bound to subunit cytochrome c1 of the enzyme.” [PMID:11880631] This supports a qualifier correction on GO:0008121. The subunit enables electron transfer and contributes to the overall reductase activity.

The two imported mitochondrial inner membrane rows share the same yeast donor. “These results indicate that the N-terminus of yeast cytochrome b protrudes from the matrix side of the inner membrane consistent with the eight-helix model for the orientation of cytochrome b in the membrane.” [PMID:8031140] PDBe maps P00163 to chains C and N of the 1KYO dimer. The subunit functions within the membrane.

## Complex membership and PAINT

Evers et al. describe the scope of their study. “Here, we apply complexome profiling to map the inventory of protein complexes across the pathogenic asexual blood stages and the transmissible gametocyte stages of Plasmodium falciparum.” [PMID:34155201] In deposited Supplementary Data 1, worksheet “Profiles for analyzed Proteins”, the Q7HP03 row reads “cytB | Cytb | Complex III | 1 | 6” (gene ID, name, complex, protein count, razor plus unique peptides). Supplementary Table 1 identifies NF54 and NF54/iGP2 samples. The 3D7 label identifies the reference protein used to match peptides. The ISO proposal for Sal-1 uses this reference ortholog and is corroborated by independent yeast structural evidence. See MT-CYB-bioinformatics/COMPLEXOME.tsv for the source fields and study locator.

PANTHER 19.0 has no indexed O63696 leaf. TreeGrafter places the protein with 3D7 Q7HP03 (PTN001830004, PTHR19271:SF16). The path includes PTN000444161, which carries IBD gains for the complex, the reductase activity and the mitochondrial electron-transfer step. The Sal-1 export contains electronic transfers and no IBA. If Sal-1 enters the reference set, the candidate PAINT request is to assess those three gains, including the relation for the complex activity. The family membrane gain at PTN000444160 supports only the broad compartment. The reviewed family inventory contains no family review for PTHR19271.

## Reproducing the source checks

Run the scripts in MT-CYB-bioinformatics with the repository environment. trace_placement.py takes the PANTHER 19.0 SQLite release as its only argument. read_complexome.py takes the MOESM4 supplementary workbook and MOESM1 PDF from BioStudies S-EPMC8217502, in that order. It prints only the identifying fields used for the review. MT-CYB-mappings.txt records the ENA, PDBe, UniProt SubCell and QuickGO query URLs. The publication excerpts use the tracked abstracts. The Perplexity provider was unavailable during this review.
