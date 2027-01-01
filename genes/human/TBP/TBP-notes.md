# TBP manual review notes

## Summary

TBP is the TATA-box-binding subunit shared by three basal transcription-initiation assemblies. In RNA polymerase II transcription it works inside TFIID, where it recognizes core promoter DNA and promotes preinitiation-complex assembly. In RNA polymerase I transcription it is part of SL1/TIF-IB, and in RNA polymerase III transcription it is the TBP subunit of TFIIIB. These are nuclear/nucleoplasmic promoter-bound functions on chromatin.

## Reactome compartment checks

The GOA Reactome rows for TBP all assert `GO:0005654` nucleoplasm. On 2026-12-05 I checked the current Reactome ContentService records for each stable id to verify whether the source event itself was nucleoplasmic.

- R-HSA-109636: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recognition and Binding of Core Promoter Elements by TFIID.
- R-HSA-109637: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Binding of TFIIA and TFIIB to the pol II promoter:TFIID complex.
- R-HSA-109638: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recruitment of RNA Polymerase II Holoenzyme by TFIIF to the pol II promoter:TFIID:TFIIA:TFIIB complex.
- R-HSA-109639: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Formation of the closed pre-initiation complex.
- R-HSA-5250930: Reactome ContentService reports compartment GO:0005654 nucleoplasm for B-WICH recruits histone acetyltransferases.
- R-HSA-5250938: Reactome ContentService reports compartment GO:0005654 nucleoplasm for B-WICH:histone acetyltransferase acetylates histone H3 at lysine-9.
- R-HSA-5250947: Reactome ContentService reports compartment GO:0005654 nucleoplasm for B-WICH complex binds rDNA promoter.
- R-HSA-6805399: Reactome ContentService reports compartment GO:0005654 nucleoplasm for TAF1 phosphorylates TP53.
- R-HSA-6810233: Reactome ContentService reports compartment GO:0005654 nucleoplasm for CDK7 phosphorylates serine-5 and serine-7 of heptad repeats in C-terminal domain of RNA polymerase II at snRNA promoter.
- R-HSA-6810234: Reactome ContentService reports compartment GO:0005654 nucleoplasm for General transcription factors bind SNAPc:POU2F1:ZNF143:snRNA gene.
- R-HSA-6810235: Reactome ContentService reports compartment GO:0005654 nucleoplasm for RPAP2 binds RNA polymerase II phosphorylated at serine-7 residues of heptad repeats in the C-terminal domain.
- R-HSA-6810238: Reactome ContentService reports compartment GO:0005654 nucleoplasm for RNA polymerase II binds initiation factors at promoter of snRNA gene (U1, U2, U4, U4atac, U5, U11, U12).
- R-HSA-6814549: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Pre-snRNA transcript initiation, Integrator binding, LEC binding.
- R-HSA-6814555: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Integrator complex processes the 3' end of snRNA.
- R-HSA-6814559: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Pre-snRNA is elongated and capped with 7-methylguanosine.
- R-HSA-6814885: Reactome ContentService reports compartment GO:0005654 nucleoplasm for CBCAP complex binds 7-methylguanosine cap of snRNA.
- R-HSA-73729: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Formation of SL1.
- R-HSA-73739: Reactome ContentService reports compartment GO:0005730 nucleolus for Recruitment of acetylated SL1 to p-UBTF:45S pre-rRNA gene.
- R-HSA-73758: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recruitment of RNA Polymerase I:RRN3 to the 45S pre-rRNA gene.
- R-HSA-73769: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Loss of RRN3 from RNA Polymerase I promoter escape complex.
- R-HSA-73946: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Abortive initiation after formation of the first phosphodiester bond.
- R-HSA-74986: Reactome ContentService reports compartment GO:0005730 nucleolus for Elongation of pre-rRNA transcript.
- R-HSA-74992: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Dissociation of PTRF:RNA Polymerase I:pre-rRNA complex.
- R-HSA-74993: Reactome ContentService reports compartment GO:0005654 nucleoplasm for PTRF binds the paused RNA Polymerase I complex.
- R-HSA-74994: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Elongating RNA Polymerase I Transcription Complex pauses at the TTF1:Sal Box.
- R-HSA-75095: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Binding of TFIIE to the growing preinitiation complex.
- R-HSA-75850: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Addition of the third nucleotide on the nascent transcript.
- R-HSA-75856: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Abortive Initiation Before Second Transition.
- R-HSA-75861: Reactome ContentService reports compartment GO:0005654 nucleoplasm for NTP Binds Active Site of RNA Polymerase II.
- R-HSA-75862: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Fall Back to Closed Pre-initiation Complex.
- R-HSA-75864: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Newly Formed Phosphodiester Bond Stabilized and PPi Released.
- R-HSA-75866: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Nucleophillic Attack by 3'-hydroxyl Oxygen of nascent transcript on the Alpha Phosphate of NTP.
- R-HSA-75869: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Addition of the fourth nucleotide on the Nascent Transcript: Second Transition.
- R-HSA-75873: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Addition of Nucleotides 5 through 9 on the growing Transcript.
- R-HSA-75949: Reactome ContentService reports compartment GO:0005654 nucleoplasm for RNA Polymerase II Promoter Opening: First Transition.
- R-HSA-76056: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recruitment of  RNA polymerase III to TFIIIB:TFIIIC:TFIIIA:Type 1 Promoter Complex.
- R-HSA-83723: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Binding of TFIIIB to TFIIIC:TFIIIA:Type I Promoter complex.
- R-HSA-83790: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Binding of TFIIIB to TFIIC: Type 2 Promoter Complex.
- R-HSA-83793: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Binding of TFIIIB to SNAPc:Oct-1:Staf:Type 3 Promoter Complex.
- R-HSA-83803: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recruitment of RNA Polymerase III to TFIIIB:SNAPc:Type 3 Promoter Complex.
- R-HSA-83805: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Recruitment of RNA Polymerase III to the TFIIIB:TFIIIC: Type 2 Promoter Complex.
- R-HSA-9009526: Reactome ContentService reports compartment GO:0005654 nucleoplasm for CARM1 binds TBP:TFIIA:DDX5:ESR1:estrogen:TFF1 gene .
- R-HSA-9009533: Reactome ContentService reports compartment GO:0005654 nucleoplasm for TBP and TFIIA bind TATA box on  ESR1:estrogen bound TFF1 gene promoter.
- R-HSA-9023860: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Histone acetyltransferases are recruited to the TFF1 gene.
- R-HSA-9023861: Reactome ContentService reports compartment GO:0005654 nucleoplasm for PRMT1 binds TBP:TFIIA:DDX5:ESR1:estrogen:TFF1 gene.
- R-HSA-9613494: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Unwinding of DNA for the Nascent Transcript: Second Transition.
- R-HSA-9613497: Reactome ContentService reports compartment GO:0005654 nucleoplasm for Unwinding DNA for the nascent transcript.

Two rows, R-HSA-73739 and R-HSA-74986, were seeded as nucleoplasm in GOA even though the current Reactome record has `GO:0005730` nucleolus as its compartment.

Current Reactome records localize two TBP-containing RNA polymerase I rDNA transcription events, R-HSA-73739 and R-HSA-74986, to GO:0005730 nucleolus. A 2026-12-05 QuickGO source check traced the four reproductive/cytoplasmic Compara rows to mouse Tbp MGI rows: QuickGO reports mouse Tbp GO:0001939 female pronucleus and GO:0001940 male pronucleus as MGI IDA rows from PMID:17641088, and GO:0045120 pronucleus as an MGI IDA row from PMID:16822332. QuickGO reports mouse Tbp GO:0005737 cytoplasm as an MGI IDA row from PMID:12665565.
