# ELAC1 evidence notes

## Human enzyme and substrate

Takaku et al. tested recombinant human ELAC1 as well as the long enzyme ELAC2. The ELAC1 assay establishes precursor-trailer cleavage in vitro. Yip et al. compared the substrates side by side. ELAC1 activity declined sharply between two- and five-nucleotide trailers, whereas human ELAC2 cleaved longer extensions. In the cellular experiment, wild-type ELAC1 restored recycling of tRNAs damaged during ribosome stalling. The H64A variant failed to restore it. [Takaku et al., 2003](https://pubmed.ncbi.nlm.nih.gov/12711671/) · [Yip et al., 2020, Figures 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7067598/)

The relevant substrate is a previously mature tRNA cleaved by ANKZF1. ELAC1 removes the entire terminal cyclic phosphate and TRNT1 then adds CCA. This chemistry matches GO:0160272. GO:0008664 would leave a 2′ phosphate. GO:0042780 specifies a precursor, and GO:0072344 specifies release of the stalled ribosome. The direct process for the ELAC1 step is RNA repair (GO:0042245). [Yip et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32075755/) · [GO:0160272](https://www.ebi.ac.uk/QuickGO/term/GO:0160272)

## Localization and source records

The human Protein Atlas entry ENSG00000141642 reports “Mainly localized to the nucleoplasm. In addition localized to the cytosol.” Both locations are supported calls. The relative distribution differs from Rossmanith’s tagged short isoform, which showed predominantly cytosolic localization and weak nuclear signal in some cells. The two experiments support a nuclear pool. The repair assay used cytosolic lysates. The Brzezniak et al. abstract primarily describes ELAC2. Its full text was unavailable during this review, so the ELAC1 localization rows also cite independent ELAC1 microscopy. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000141642-ELAC1/subcellular) · [Rossmanith, 2011, Figure 1D](https://pmc.ncbi.nlm.nih.gov/articles/PMC3084753/) · [Brzezniak et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21593607/)

InterPro IPR013471 describes the RNase Z/BN group. “They are ribonucleases that have functions in tRNA-3' processing.” The shared signature and mammalian short-trailer assays establish nuclease capacity. The specificity measurements determine how to interpret that activity in human cells. [InterPro IPR013471](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR013471/) · [Yip et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32075755/)

## Family scope

Human ELAC1, Bacillus subtilis RNase Z and Escherichia coli RNase BN seed the root enzymatic assertion in PANTHER release 19.0. The bacterial enzymes cleave precursor tRNAs. In humans, short-trailer cleavage remains measurable, but ELAC2 normally processes precursors. The eukaryotic nuclear gain has direct human support. Short Arabidopsis enzymes have cytosolic and chloroplast locations, illustrating the limits of transferring human targeting to other eukaryotes. Arabidopsis itself is absent from the release 19.0 tree for this family. [Bacillus assays](https://pubmed.ncbi.nlm.nih.gov/12941704/) · [E. coli assays](https://pubmed.ncbi.nlm.nih.gov/20489203/) · [Arabidopsis isoforms](https://pubmed.ncbi.nlm.nih.gov/19411372/)

The production GO-CAM places ELAC1 between ANKZF1 and TRNT1 and labels its activity GO:0004549. Its review correctly distinguishes complete dephosphorylation from a reaction that leaves a 2′ phosphate. The measured product warrants GO:0160272 on the existing IDA row. [GO-CAM 63f809ec00000701](https://amigo.geneontology.org/amigo/model/63f809ec00000701)

The 15 QuickGO source annotations were retained separately. Falcon and Perplexity Lite were unavailable. These notes record the primary-literature review.
