# eIF5A (cgd7_2300, Q5CYH7)

## Evidence for the parasite protein

The Iowa II protein contains both eIF5A domains and the conserved hypusine-site signature. UniProt marks residue 1 as non-terminal. In a global protein alignment with human eIF5A (P63241), the DAGAS and STSKTGKHGHAK segments align, while the extreme N terminus aligns poorly. The Iowa II model has six residues before Met7. This comparison leaves the native start unresolved, including whether the model extends too far upstream. [Q5CYH7](https://www.uniprot.org/uniprotkb/Q5CYH7/entry) · [Human eIF5A](https://www.uniprot.org/uniprotkb/P63241/entry)

Mittal et al. report that the signal in Figure 3F “confirmed deoxyhypusine formation on human eIF5A by CpDHS”. The enzyme came from the parasite, and the acceptor was human. The modification state of endogenous Q5CYH7 remains unknown. [PMID:24893338, Figure 3F](https://pmc.ncbi.nlm.nih.gov/articles/PMC4176827/#F3)

## What the translation assays establish

Schmidt et al. resolved yeast eIF5A on an 80S ribosome. The hypusine side chain contacts the terminal adenosine of the P-site tRNA. This supports RNA contact as part of ribosome-bound translation. Schuller et al. used yeast ribosome profiling and reconstituted translation to distinguish two activities. During elongation, eIF5A helps ribosomes translate sequences that would otherwise stall. During termination it accelerates eRF1-mediated peptide release. These are comparative grounds for the parasite annotations. The historical name “initiation factor 5A” supplies no separate biochemical evidence for an initiation role. [PMID:26715760, “80S ribosome at 3.9 Å resolution”](https://pubmed.ncbi.nlm.nih.gov/26715760/) · [PMID:28392174, “increases the rate of peptidyl-tRNA hydrolysis more than 17-fold”](https://pubmed.ncbi.nlm.nih.gov/28392174/)

The GOA cytoplasm assignment comes from a UniProt subcellular-location mapping. Shi et al. measured predominant cytoplasmic localization in cultured mammalian cells and detected soluble and membrane-associated pools. The study does not resolve where native Q5CYH7 resides in the parasite. The review retains the broad location as non-core. [PMID:8660923, “primarily localized in the cytoplasm of cells”](https://pubmed.ncbi.nlm.nih.gov/8660923/)

## PAINT and literature coverage

PTHR11673 has ancestral assertions for elongation factor activity (GO:0003746) and translational elongation (GO:0006414) at PTN000186902. In the release 20 tree this is the Archaea–Eukaryota root. The activity seeds are budding yeast and fly. The process seeds also include human and Trypanosoma brucei, extending the evidence beyond opisthokonts. The Iowa II coverage audit found no native PAINT leaf annotations. If coverage expands, assess the parasite ortholog for these two gains. The termination prediction instead comes from UniRule and comparative biochemistry. [PTHR11673 PAINT assertions](../../../interpro/panther/PTHR11673/PTHR11673-paint.tsv) · [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11673) · [Iowa II coverage audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

On December 19, 2026, I searched Europe PMC for “cgd7_2300” or “Q5CYH7” and for “Cryptosporidium parvum” with eIF5A or hypusine in the title or abstract. The locus search returned no hits. The broader query returned the CpDHS paper discussed above. I found no parasite-specific eIF5A translation, modification-state or localization assay in those searches.

The Falcon and Perplexity research providers were unavailable. The literature search and the checks against the primary studies above were completed manually.
