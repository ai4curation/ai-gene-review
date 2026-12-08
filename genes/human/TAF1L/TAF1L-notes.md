# TAF1L manual review notes

Deep research through the automated providers was attempted for the TAF family, but the Falcon provider was unavailable and the Perplexity fallback was also unavailable. The review below is therefore a manual synthesis from cached GOA references, the UniProt record, local Reactome caches, and row-specific PANTHER phylogenetic context.

## Core activity

TAF1L is a primate autosomal retroposed paralog of X-linked TAF1. PMID:12217962 reported testis/germ-cell expression, direct TBP binding, and rescue of a hamster TAFII250 temperature-sensitive mutant by human TAF1L. TAF1L is also a very close human paralog of TAF1 in the PANTHER tree, so the root PANTHER nodes for Pol II general transcription initiation factor activity, TFIID complex, and PIC assembly are kept.

The direct PMID:12217962 experiment supports TBP binding and TAF1-like functional substitution. Its male-meiosis proposal was phrased as a hypothesis based on expression during sex-chromosome silencing plus the rescue assay, so the male meiotic nuclear division row is marked over-annotated rather than made a core process.

## Catalytic and chromatin activities

TAF1L has TAF1-family kinase and HAT rows by ISS or InterPro inheritance. The review keeps those molecular-function rows because the protein is a close TAF1 paralog that can substitute for TAF1/TAFII250 in the rescue assay. By contrast, the chromatin-remodeling and chromatin-organization electronic process inferences overshoot the accessible evidence, which only supports HAT and bromodomain histone-peptide binding.

## Reactome nucleoplasm source events

The GOA Reactome rows for TAF1L assert `GO:0005654` nucleoplasm from individual Reactome event stable IDs. On 2026-12-06 I checked the current Reactome ContentService records for these stable IDs and verified that each event reports `GO:0005654` as its compartment and lists UniProt:Q8IZX4 TAF1L among the event participants.

- R-HSA-109636: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Recognition and Binding of Core Promoter Elements by TFIID.
- R-HSA-109637: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Binding of TFIIA and TFIIB to the pol II promoter:TFIID complex.
- R-HSA-109638: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Recruitment of RNA Polymerase II Holoenzyme by TFIIF to the pol II promoter:TFIID:TFIIA:TFIIB complex.
- R-HSA-109639: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Formation of the closed pre-initiation complex.
- R-HSA-6805399: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for TAF1 phosphorylates TP53.
- R-HSA-73946: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Abortive initiation after formation of the first phosphodiester bond.
- R-HSA-75095: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Binding of TFIIE to the growing preinitiation complex.
- R-HSA-75850: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Addition of the third nucleotide on the nascent transcript.
- R-HSA-75856: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Abortive Initiation Before Second Transition.
- R-HSA-75861: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for NTP Binds Active Site of RNA Polymerase II.
- R-HSA-75862: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Fall Back to Closed Pre-initiation Complex.
- R-HSA-75864: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Newly Formed Phosphodiester Bond Stabilized and PPi Released.
- R-HSA-75866: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Nucleophillic Attack by 3'-hydroxyl Oxygen of nascent transcript on the Alpha Phosphate of NTP.
- R-HSA-75869: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Addition of the fourth nucleotide on the Nascent Transcript: Second Transition.
- R-HSA-75873: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Addition of Nucleotides 5 through 9 on the growing Transcript.
- R-HSA-75949: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for RNA Polymerase II Promoter Opening: First Transition.
- R-HSA-9613494: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Unwinding of DNA for the Nascent Transcript: Second Transition.
- R-HSA-9613497: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:Q8IZX4 TAF1L among event participants for Unwinding DNA for the nascent transcript.
