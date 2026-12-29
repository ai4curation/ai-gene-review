# EEF1AKMT2 (METTL10)

## Which protein did each study assay?

Shimazu et al. used mouse METTL10 cDNA AK008476 for the recombinant enzyme and FLAG-tagged localization experiments. EF1A1 was the human substrate. Figure 3C shows the expressed protein in both the nucleus and the cytoplasm of HeLa cells. In a separate experiment, depletion of endogenous METTL10 in HEK293T cells lowered di- and trimethylation at Lys318 on FLAG-EF1A1. The latter supports the human enzyme assignment. The microscopy alone cannot identify a human isoform or resolve a cytoplasmic subcompartment. [PMID:25144183, Methods and Figs. 3–5](https://doi.org/10.1371/journal.pone.0105394)

Hamey et al. compared purified human eEF1A-KMT2-207 and eEF1A-KMT2-201. Only -207 trimethylated Lys318 on both human eEF1A1 and eEF1A2. These transcript suffixes distinguish splice forms. The displayed UniProt sequence Q5JPI9-2 corresponds to -207. Budding yeast Efm4 methylates the aligned substrate position, Lys316, to the dimethyl state. These lysines occur on the elongation factors. [PMID:38199565, Figs. 5 and 6](https://doi.org/10.1016/j.jbc.2024.105639)

Buie et al. identified the endogenous active form as 236 amino acids long. METTL10 depletion modestly reduced bulk protein synthesis by two incorporation assays. Wild-type enzyme restored synthesis in A549 cells, whereas the inactive enzyme failed to rescue it. Polysome profiles changed little. Figure 3 measures overall protein production and ribosome distribution, leaving the rate of elongation unresolved. [PMID:42869149, Fig. 3](https://doi.org/10.1016/j.jbc.2026.113635)

## Human localization and reaction records

The Human Protein Atlas reports supported ICC/IF staining. Its selected image caption reads “Immunofluorescent staining of human cell line A-431 shows localization to nucleoplasm and cytosol.” The corresponding cellular-component records are GO:0005654 and GO:0005829. A nuclear catalytic substrate or nuclear methylation assay has yet to be identified in these studies. [Human Protein Atlas, EEF1AKMT2](https://www.proteinatlas.org/ENSG00000203791-EEF1AKMT2/subcellular)

Reactome R-HSA-8932413 names its catalyst “protein-lysine N-methyltransferase activity of METTL10 [cytosol]”. The record gives cytosol as the event compartment and cites Shimazu et al. for methylation of EEF1A1. It describes methyl transfer without a kinetic comparison of elongating ribosomes. [Reactome event](https://reactome.org/content/detail/R-HSA-8932413)

## PANTHER 19.0 and PAINT

PTHR12843 has 116 leaves. SF5 contains 105, SF6 contains nine grass proteins, and SF12 contains two nightshade proteins. Human Q5JPI9, mouse Q9D853, budding yeast P40516 and fission yeast Q9P7Z3 are all SF5. The two PAINT gains at Eukaryota (AN3, PTN000303615) cover 113 leaves. Three leaves outside that node share the SF5 label. A subfamily-wide rule cannot reproduce that boundary.

The release alignment spans 214 jointly occupied columns for human AN20 and budding yeast AN73, with 72 identities. For SF6, rice Q5ZEM9 (AN121) matches the human protein at 69 of 205 jointly occupied columns. For SF12, pepper A0A2G2ZMX9 (AN166) and potato M1BE04 (AN167) match at 84 of 210 and 82 of 210 columns, respectively. Counts use the PANTHER 19.0 family alignment, omitting gaps in either sequence and ignoring case. These comparisons support homology. The native substrate, methylation state and compartment of these plant proteins require independent evidence.

The protein-lysine methyltransferase IBD uses human Q5JPI9 and budding yeast Efm4 (SGD:S000001326). SGD assigns Efm4 protein-lysine N-methyltransferase activity by EXP from PMID:38199565. Hamey et al. independently tested both human and yeast enzymes. The cytoplasm IBD uses human Q5JPI9 and fission yeast Efm4 (PomBase:SPBC839.14c). PomBase assigns the latter an experimental located_in cytoplasm annotation from PMID:16823372. Together with the human atlas, this supports cytoplasmic presence in the two lineages. The donor imaging does not directly locate catalysis. [Budding yeast annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P40516) · [Fission yeast annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9P7Z3)

The human leaf in the release has 291 residues, while current UniProt Q5JPI9-2 has 236. The alignment comparisons establish membership and conserved sequence. Human isoform activity comes from the purified-protein comparison and the endogenous-protein study.

Falcon and its Perplexity fallback were unavailable. The literature assessment above draws on the full primary articles.

Rice Q5ZEM9, pepper A0A2G2ZMX9 and potato M1BE04 all carry InterPro IPR026635 (Efm4/METTL10) and Pfam PF13847. Their UniProt cytoplasm calls are inferred from the same rule, MF_03188. The bacterial outgroup Q7NGI5 instead carries IPR041698 and PF13649 alongside the broad SAM-dependent methyltransferase superfamily signature IPR029063. [UniProt protein records](https://www.uniprot.org/uniprotkb?query=accession%3AQ5ZEM9%20OR%20accession%3AA0A2G2ZMX9%20OR%20accession%3AM1BE04%20OR%20accession%3AQ7NGI5)
