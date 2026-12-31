# oprB-I evidence notes

## 2026-12-14

The full-length alignment to A5VZA8 and the experimental channel support the inferred pore mechanism. The donor strain is reported as F1 in the paper, while the 4GEY header also contains BIRD-1 identifiers. [Alignment and structural provenance](../oprB-I/oprB-I-bioinformatics/RESULTS.md) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/23066028/)

Del Castillo and colleagues identify PP_1019 as one of two glucose-responsive outer-membrane porins in KT2440. Table 5 reports an expression ratio of 4.23 for PP1019 on glucose relative to citrate. Its gene is co-transcribed with the four genes of the glucose importer gtsABCD. Expression and family membership support involvement in uptake. The contribution to glucose flux through this individual pore was not measured in that study. [Del Castillo et al., 2007, results and Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1951859/#t5)

InterPro IPR007049 describes a carbohydrate-selective OprB channel and explicitly places sugar passage at the outer membrane. The uptake endpoint for the porin is the periplasm. Crossing the inner membrane requires a separate transporter. [InterPro IPR007049](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007049/)

For the sequence comparison, I used the KT2440 precursor from the local UniProt record and the full-length UniProt sequence of the SIFTS-mapped homolog. Biopython PairwiseAligner used a global BLOSUM62 alignment with gap-open score −10 and gap-extension score −0.5. The counts above specify exact matches and positions occupied in both proteins.

Periplasmic glucose can enter the [2-ketogluconate loop](../../../modules/pseudomonad_2_ketogluconate_loop.yaml) or reach glucokinase through GtsABCD. The loop starts with periplasm-facing glucose dehydrogenase and places porin-mediated glucose entry outside its boundary.

Automated deep research was unavailable in this runtime. I checked the primary literature and sequence records directly. The FEBA lookup returned no accessible data source.

Del Castillo et al., Table 5, lists “PP1019 oprB-1 Porin B 4.23” under the induction column for growth on glucose versus citrate. The study identifies this locus as an outer-membrane porin. Glucose binding by the structural homolog can be compared at individual positions: Q88P34 retains Arg109, Glu132 and Arg136, aligned to 4GEY chain A Arg83, Glu106 and Arg110. [Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1951859/#t5) · [Residue mapping](../oprB-I/oprB-I-bioinformatics/RESULTS.md)

The 2007 RT-PCR Results place PP1015–PP1019 in a common transcript. The four ABC system genes are PP1015–PP1018. The 2008 study also specifies the five-gene transcription unit in its discussion of Figure 2A. [2007 operon mapping](https://pmc.ncbi.nlm.nih.gov/articles/PMC1951859/) · [2008 Figure 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC2293218/)

On December 16 the configured Perplexity provider was unavailable. A fresh FEBA lookup for this porin returned no usable data. Its individual contribution to glucose flux remains unresolved.
