# MAIP1 evidence notes

## Precursor recognition and protease association

The mouse neuronal interactome identified a MAIP1 complex. [PMID:27642048](https://pubmed.ncbi.nlm.nih.gov/27642048/) “We have determined the neuronal interactome of m-AAA proteases in mice and identified a complex with C2ORF47 (termed MAIP1), which counteracts cell death by regulating the assembly of the mitochondrial Ca2+ uniporter MCU.”

The authors distinguish the roles of MAIP1 and the protease. [PMID:27642048](https://pubmed.ncbi.nlm.nih.gov/27642048/) “While MAIP1 assists biogenesis of the MCU subunit EMRE, the m-AAA protease degrades non-assembled EMRE and ensures efficient assembly of gatekeeper subunits with MCU.”

The human UniProt SUBUNIT statement attributes direct recognition of the pre-maturation EMRE targeting region to that study. Reactome event R-HSA-8949661 independently records the same curation of the same paper. The abstract does not identify the EMRE construct or distinguish insertion from protection of an inserted precursor. The two database descriptions share a primary source.

Human proteomics also identified the m-AAA association. [PMID:27499296](https://pubmed.ncbi.nlm.nih.gov/27499296/) “C2orf47 interacts with AFG3L2 and SPG7, the two members of the human m-AAA protease complex that is responsible for the maturation of several membrane-associated proteins and for mitochondrial protein quality processes (Ehses et al., 2009) (Figure S7).”

## Calcium uptake and homeostasis

A later hepatic-cell paper explicitly distinguishes its proposed calcium mechanism from a non-hepatic MAIP1 depletion result. [PMID:37355744](https://pubmed.ncbi.nlm.nih.gov/37355744/) “Although neither decreased Ca2+ influx into mitochondria nor any changes in the cytoplasmic Ca2+ level were detected in the MAIP1-depleted non-hepatic cell line in the previous report62, such changes involving Ca2+ might still occur in hepatic cells.” For the tested non-hepatic conditions this secondary account weighs against both calcium annotations. Removal would follow if the original study confirms the negative results for both annotated endpoints. The original human IMP rows remain open pending a primary excerpt that identifies the perturbation, readout and cell context.

## Localization

HPA064013 stains mitochondria in three human cell lines. MitoCoP identifies Q8WWC4 in the high-confidence mitochondrial inventory (Table S1, protein group 8704, PMID:34800366, “PMID:34800366 Table S1 sheet2 ABCEM 545 8704 1 Q8WWC4;H7C0V0 Q8WWC4 MAIP1”). The HPA cell lines, MitoCoP row and MitoCarta3.0 matrix assignment can be reproduced from the sources in MAIP1-bioinformatics/RESULTS.md.

## Evidence limits

The original primary study is abstract-only in the publication cache. The gene review records focused requests for the precursor constructs, an insertion-specific endpoint and the two calcium measurements. The requested research provider was unavailable; this literature review uses the cached publications and identifies database attributions explicitly.

## EMRE precursor stabilization

Reactome attributes the protective effect to precursor binding. “The binding stabilizes SMDT1 perhaps by preventing backsliding of SMDT1 into the intermembrane space (Konig et al. 2016).” The UniProt FUNCTION record identifies YME1L1 as the protease. Both sources cite the same primary study. The abstract distinguishes precursor biogenesis from turnover of unassembled EMRE. [Reactome R-HSA-8949661](https://reactome.org/content/detail/R-HSA-8949661) · [UniProt Q8WWC4](https://www.uniprot.org/uniprotkb/Q8WWC4/entry) · [PMID:27642048](https://pubmed.ncbi.nlm.nih.gov/27642048/)

Figures 3F–I of König et al. were checked for the pre-review response. Their figure-level results await a verified primary excerpt in the repository. The protein stabilization annotation uses the traceable human Reactome statement. Human m-AAA partner proteomics establishes association. UniProt and MitoCarta place MAIP1 in the matrix. The Reactome participant chain supplies the compartment of the complex, leaving attachment of MAIP1 itself to the inner membrane unproven.
