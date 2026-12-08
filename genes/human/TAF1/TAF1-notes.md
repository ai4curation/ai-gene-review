# TAF1 manual review notes

Deep research through the automated providers was attempted for the TAF family, but the Falcon provider was unavailable and the Perplexity fallback was also unavailable. The review below is therefore a manual synthesis from cached GOA references, the UniProt record, local Reactome caches, and row-specific PANTHER phylogenetic context.

## Core activity

TAF1 is the largest TFIID subunit and a scaffold for TBP and the other TAFs. UniProt summarizes it as the largest component and core scaffold of TFIID involved in complex assembly, and the direct TAF1-TAF7 structural paper reported that the human TAF1 winged-helix domain binds promoter DNA and is needed for TFIID promoter binding and ts13 rescue. These sources support the Pol II promoter-recognition/PIC-assembly core function and the accepted PANTHER IBA rows.

## Catalytic and chromatin activities

PMID:8980232 showed that human TAFII250 has histone acetyltransferase activity in vitro; the UniProt catalytic-activity block maps that reaction to protein lysine acetylation. PMID:8625415 showed that purified recombinant TAFII250 is an intrinsic serine kinase that phosphorylates RAP74/GTF2F1 and can autophosphorylate. Those activities are kept as core enzymatic activities in TFIID.

The bromodomain-family screen in PMID:22464331 and UniProt SUBUNIT text support a broad acetylated-histone reader role for TAF1. The H3K27me3 row rests on the conserved TAF1-TAF7 surface pocket in PMID:24927529 and is kept as non-core. The exact H4K16ac row from PMID:17996705 is left UNDECIDED because the cached abstract supports p53 acetyl-lysine binding, not that histone modification specifically.

## Non-core regulatory branches

TAF1 also has several experimentally supported but context-specific branches. PMID:12498690 tied a nucleolar TAF1 pool to UBF and Pol I transcription. PMID:15053879 and PMID:24289924 tied TAF1 kinase activity to p53 Thr55 phosphorylation and late attenuation of p53-dependent transcription after DNA damage. PMID:17237821 tied TAF1 to Mdm2 stabilization and p53 turnover, while PMID:18548200 showed that CK2 associated with TAFII250 is the principal Mdm2 kinase in that immunoprecipitation context. PMID:20181722 showed direct androgen-receptor binding and AR polyubiquitination; those rows are kept as non-core or marked as over-annotated where they overshoot the accessible evidence.

The zebrafish optic-tectum phenotype in PMID:26637982 was useful disease/development evidence, but it reports a developmental consequence of disrupting a core transcription factor rather than a direct midbrain-development activity of human TAF1.

## Reactome nucleoplasm source events

The GOA Reactome rows for TAF1 assert `GO:0005654` nucleoplasm from individual Reactome event stable IDs. On 2026-12-06 I checked the current Reactome ContentService records for these stable IDs and verified that each event reports `GO:0005654` as its compartment and lists UniProt:P21675 TAF1 among the event participants.

- R-HSA-109636: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Recognition and Binding of Core Promoter Elements by TFIID.
- R-HSA-109637: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Binding of TFIIA and TFIIB to the pol II promoter:TFIID complex.
- R-HSA-109638: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Recruitment of RNA Polymerase II Holoenzyme by TFIIF to the pol II promoter:TFIID:TFIIA:TFIIB complex.
- R-HSA-109639: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Formation of the closed pre-initiation complex.
- R-HSA-6805399: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for TAF1 phosphorylates TP53.
- R-HSA-73946: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Abortive initiation after formation of the first phosphodiester bond.
- R-HSA-75095: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Binding of TFIIE to the growing preinitiation complex.
- R-HSA-75850: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Addition of the third nucleotide on the nascent transcript.
- R-HSA-75856: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Abortive Initiation Before Second Transition.
- R-HSA-75861: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for NTP Binds Active Site of RNA Polymerase II.
- R-HSA-75862: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Fall Back to Closed Pre-initiation Complex.
- R-HSA-75864: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Newly Formed Phosphodiester Bond Stabilized and PPi Released.
- R-HSA-75866: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Nucleophillic Attack by 3'-hydroxyl Oxygen of nascent transcript on the Alpha Phosphate of NTP.
- R-HSA-75869: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Addition of the fourth nucleotide on the Nascent Transcript: Second Transition.
- R-HSA-75873: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Addition of Nucleotides 5 through 9 on the growing Transcript.
- R-HSA-75949: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for RNA Polymerase II Promoter Opening: First Transition.
- R-HSA-9613494: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Unwinding of DNA for the Nascent Transcript: Second Transition.
- R-HSA-9613497: Reactome ContentService reports compartment GO:0005654 nucleoplasm and lists UniProt:P21675 TAF1 among event participants for Unwinding DNA for the nascent transcript.
