# ASRGL1 notes

ASRGL1 is the PTHR10188:SF41 human member. PMID:19839645 expressed human
ASRGL1 and showed that it is an Ntn hydrolase whose Thr168-dependent processing
is coupled to beta-aspartyl-peptidase and L-asparaginase activities
[source: PMID:19839645 "Kinetic analysis revealed that the enzyme displays both l-asparaginase and β-aspartyl peptidase activities"]. The same substrate panel
distinguishes ASRGL1 from the AGA branch because it did not hydrolyze
GlcNAc-L-Asn [source: PMID:19839645 "fails to hydrolyze either l-Gln or GlcNAc-l-Asn"].

The beta-aspartyl-peptidase chemistry is the best-supported core activity. The
enzyme also hydrolyzes L-asparagine, but UniProt curates weaker L-asparagine
kinetics than beta-linked Asp ester/dipeptide kinetics [source: file:human/ASRGL1/ASRGL1-uniprot.txt "KM=3.4 mM for L-asparagine (L-Asn)"], so I kept both L-asparaginase and
L-asparagine catabolism as non-core. Reactome's aspartame event localizes ASRGL1
to the cytosol [source: Reactome:R-HSA-5696365 "ASRGL1, localized to the cytosol"],
which makes the GO:0005737 cytoplasm rows true but too general.

The retinal inner-segment rows transfer a mouse Asrgl1 localization. The cached
PMID:27106100 abstract supports photoreceptor relevance and disease, but not
the exact inner-segment compartment, so those two rows stay UNDECIDED rather
than being removed from an incomplete source. The PMID:21630459 sperm-nucleus
HDA row likewise comes from an abstract-only cache that describes the proteomic
study but does not list ASRGL1.

No multi-part module or production GO-CAM fit was found for ASRGL1: the
available Reactome event is a single aspartame-hydrolysis reaction, and the
endogenous beta-aspartyl peptide substrate set is not defined.
