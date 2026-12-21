# MRPL18 annotation decisions

## Physiological RNA ligands

In 7QI4, human uL18m chain P makes 32 residue–nucleotide contacts within 4 Å of structural mitochondrial tRNA-Val and eight with 16S rRNA. Thr86 OG1 lies 2.55 Å from the G24 phosphate oxygen OP1 of tRNA-Val. Arg173 NH2 lies 2.52 Å from the ribose O4′ of 16S U2882. Both protein positions match the deposited sequence and canonical Q9H0U6. [Source](https://www.rcsb.org/structure/7QI4)

In human 6ZM5 the same Thr86 oxygen contacts the structural tRNA phosphate at 2.51 Å. Glu180 OE2 lies 2.57 Å from 16S A2875 O2′. The 39S subunit in 3J7Y independently contains uL18m next to both RNAs. None of these assignments requires a 5S RNA in the mature central protuberance. [Source](https://www.rcsb.org/structure/6ZM5)

Smirnov and colleagues measured binding of human MRPL18 to native 5S rRNA in Table 1 and reported intracellular association in Figure 5. This establishes a biochemical ligand for MRPL18. The location of that interaction and the identity of the architectural RNA in the mature mitochondrion are separate questions. [Source](https://pubmed.ncbi.nlm.nih.gov/21685364/)

Smirnov and colleagues reported MRPL18-dependent import and ribosome association of nuclear 5S rRNA. Later CoLoC-seq and microscopy of nuclease-treated human mitoplasts found 5S almost exclusively outside the mitoplasts. A very small or condition-specific intramitochondrial pool remains possible. The combined results argue against abundant delivery to the normal mitoribosome. [Source](https://pubmed.ncbi.nlm.nih.gov/36537202/)

## Compartment-specific observations

Zhang and colleagues traced a shorter MRPL18 product to a downstream in-frame CUG start. In heat-stressed HeLa cells endogenous MRPL18 associated with cytosolic ribosomes, and the phosphorylated species was recovered with the 80S particle. Loss of MRPL18 impaired Hsp70 induction. The study did not find evidence that MRPL18 displaced cytosolic RPL5. [Source](https://pubmed.ncbi.nlm.nih.gov/25866880/)

Böhm and colleagues list RM18_HUMAN, human MRPL18, in Table II of their pooled tear-fluid protein identifications. The table reports material in lacrimal secretion. It does not measure active secretion by a cell or an extracellular activity of MRPL18. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3583517/#T2)

MitoCarta3.0 lists Q9H0U6 in the mitochondrial matrix with matrix-directed APEX labeling. In the OXA1L-bound 6ZM5 structure the protein belongs to the matrix-facing 39S subunit and its closest heavy atom is 96.46 Å from OXA1L. [Source](https://sites.broadinstitute.org/mitocarta/human-mitocarta30)

## GOA source extension

The QuickGO JSON and full TSV for the extracellular HDA row specify part_of UBERON:0001827 (secretion of lacrimal gland). The fetch-gene stub omitted this extension. The reviewed row restores it. [Source](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9H0U6)

RefSeq NM_014161.5 places the downstream CUG at transcript bases 191–193, coding bases 70–72. It corresponds to Leu24 in the full-length NP_054880.2 sequence. Zhang et al. used separate start-site constructs in Figure 1b to distinguish mitochondrial expression from a form that also localized to the cytosol and nucleus. The two mature products have similar mobility on routine immunoblots. Figure 4 identifies a phosphorylated cytosolic species in the 80S fraction. The study leaves the atomic position of that species in the 80S particle open. [RefSeq NM_014161.5](https://www.ncbi.nlm.nih.gov/nuccore/NM_014161.5) · [Zhang et al., Figures 1 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4424103/)
