# MGME1 evidence notes

## Mitochondrial DNA ends

Human MGME1 acts on single-stranded substrates. The two enzyme assays report different directional preferences. End chemistry and substrate design matter when interpreting the measured polarity. [PMID:23358826](https://pubmed.ncbi.nlm.nih.gov/23358826/) “Ddk1 lacks detectable ribonuclease activity and degrades DNA mainly in a 3′–5′ direction with a strong preference for single-stranded DNA.” [PMID:35934053](https://pubmed.ncbi.nlm.nih.gov/35934053/) “Our results show that MGME1 localizes to a 5′-end under equilibrium binding conditions and prefers to cleave ssDNA in a 5′–3′ direction.” [PMID:38471810](https://pubmed.ncbi.nlm.nih.gov/38471810/) “Curiously, MGME1 exhibits unique bidirectionality in vitro, being capable of degrading DNA from either the 5' or 3' end.”

In deficient cells, the end of 7S DNA identifies the physiologically relevant direction of processing. [PMID:24986917](https://pubmed.ncbi.nlm.nih.gov/24986917/) “Upon loss of MGME1, elongated 7S DNA species accumulate owing to incomplete processing of 5' ends.”

MGME1 processes displaced DNA during replication. Polymerase γ edits the complementary strand to complete nick formation. [PMID:27220468](https://pubmed.ncbi.nlm.nih.gov/27220468/) “MGME1 generates a pool of imprecisely cut products (short flaps, nicks and gaps) that are converted to ligatable nicks by POLγ through extension or excision of the 3'-end strand.”

Patient fibroblasts have a mitochondrial DNA replication defect. [PMID:23313956](https://pubmed.ncbi.nlm.nih.gov/23313956/) “Fibroblasts from affected individuals do not repopulate after chemically induced mtDNA depletion.”

In cells challenged with linear mitochondrial DNA, MGME1 loss compromises clearance. [PMID:29712893](https://pubmed.ncbi.nlm.nih.gov/29712893/) “Therefore, we knocked out the MGME1 gene in mitoEagI-expressing HEK 293 cells using the CRISPR–Cas9 technology and obtained two clones with different frame-shift deletions in exon 2 (Supplementary Fig. 1).” [PMID:29712893](https://pubmed.ncbi.nlm.nih.gov/29712893/) “Comparing the amounts of retained mtDNA in controls and MGME1 knockout cells (represented by sums of total normalized reads) revealed that the latter lost at least 96% of their capacity to rapidly degrade linear mtDNA.”

The proposed long-patch repair role remains distinct from turnover of broken molecules. The authors explicitly presented MGME1 as a candidate. [PMID:23313956](https://pubmed.ncbi.nlm.nih.gov/23313956/) “The requirement of nucleic acid ends with preference for the DNA 5′-end for catalysis, the ability to process DNA flap structures as well as flap structures containing RNA at the 5′-end make MGME1 a good candidate enzyme for the processing of displaced DNA containing Okazaki fragments during RNA-primed DNA synthesis on the lagging strand19 or of DNA flaps during long-patch base excision repair20.” [PMID:31217442](https://pubmed.ncbi.nlm.nih.gov/31217442/) “The resulting mtDNA fragments are normally degraded by a mechanism involving the mitochondrial exonuclease MGME1, and the loss of this enzyme results in accumulation of linear and recombining mtDNA species.”

## Localization and interaction evidence

Tagged human MGME1 imaging and fractionation establish mitochondrial localization. [PMID:23313956](https://pubmed.ncbi.nlm.nih.gov/23313956/) “MGME1 contains a predicted N-terminal mitochondrial targeting signal and immunohistochemical subcellular localization of GFP-tagged MGME1 in human fibroblasts (Fig. 1d) and cell fractionation (Supplementary Fig. 3) revealed that MGME1 in fact localizes to mitochondria.”

MitoCoP Table S1 group 9716 was measured and contains Q9BQP7 and Q5QPE7. The separate MitoCarta matrix assignment includes matrix-directed APEX. HPA040913 stains mitochondria in A-431 and U2OS. The U-251MG entry has no assigned location. Reactome identifies matrix MGME1 as the catalyst in R-HSA-9914870. [Workbook entries](MGME1-bioinformatics/inventories.tsv) · [HPA and Reactome](MGME1-bioinformatics/records.tsv) [PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) “The datasets were analyzed by stringent filtering and complemented by a detailed literature/database curation as well as single-protein studies, leading to the definition of the high-confidence mitochondrial proteome MitoCoP (Figure 1A; Table S1).”

The HuRI interactions with Q9NRD5 and Q9UHG0 each have three positive IntAct records. They establish binary interactions and leave MGME1’s functional role in each pairing open. [Participant and assay records](MGME1-bioinformatics/interactions.tsv) [PMID:32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/) “Here we present a human 'all-by-all' reference interactome map of human binary protein interactions, or 'HuRI'.”

## Mammalian and family evidence

Mouse knockout genetics independently support a role in mitochondrial replication. [PMID:29572490](https://pubmed.ncbi.nlm.nih.gov/29572490/) “The Mgme1−/− mice are viable but exhibit an mtDNA replication stalling phenotype that surprisingly shows a tissue-specific pattern and is associated with decreased mtDNA copy number and an accumulation of mtDNA deletions.”

Mouse embryonic stem cell extract yielded the Q9CXC3/Q3TIC0 group on hydroxymethylcytosine bait. The measured enrichment leaves direct binding and a human epigenetic regulatory role open. [Primary workbook extract](MGME1-bioinformatics/mouse.tsv) [PMID:23434322](https://pubmed.ncbi.nlm.nih.gov/23434322/) “We applied quantitative mass-spectrometry-based proteomics to identify readers for mC and hmC in mouse embryonic stem cells (mESC), neuronal progenitor cells (NPC), and adult mouse brain tissue.”

The PANTHER 19.0 alignment retains D238 and K253 in all 34 leaves. D251 is D in 31 and E in three. The archaeal member lies outside the eukaryotic mitochondrial PAINT gains. [Family measurements](../../../interpro/panther/PTHR31340/family.tsv)

The configured research provider timed out. These notes record manual review of the primary papers and deposited datasets.

The direct cleavage and coupled ligation assays distinguish a longer 5′ flap, a nick and an already ligatable template. [PMID:27220468, Figures 1 and 3B](https://pubmed.ncbi.nlm.nih.gov/27220468/) “Almost no activity was seen on the 1-nt flap or on the nicked substrate, while cleavage was observed on longer flaps.” “When ligase was added to the flap substrate reactions, ligated closed circular products only formed when MGME1 was also present (Figure 3B, compare lane 3 with lane 5).” “In contrast, ligation using a 5′-phosphorylated non-flap control template (Figure 3B, lanes 6–10) was completely independent of MGME1 (compare lanes 8 and 10).”

The imported mitochondrial HTP row for Q9BQP7 and PMID:34800366 has taxon 9606 and lists FlyBase as the assigning group. The measured human MGME1 group in Table S1 supports the location independently of the submitter field. [GOA metadata](MGME1-goa.tsv) · [MitoCoP Table S1, group 9716](MGME1-bioinformatics/inventories.tsv)
