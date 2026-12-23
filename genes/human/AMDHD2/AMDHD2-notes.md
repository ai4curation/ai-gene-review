# Human AMDHD2

## Substrate identity and reaction direction

Bergfeld et al. report that Neu5Gc degradation proceeds through GlcNGc-6-P, releasing glycolate and glucosamine 6-phosphate. They tested recombinant human enzymes and traced radiolabeled pathway intermediates in cultured human cells. The abstract does not distinguish the individual enzyme assays or quantify flux from Neu5Ac. UniProt attributes the N-acetyl-specific EC 3.5.1.25 reaction to this publication, and Kroef et al. independently establish that reaction for human AMDHD2. [Bergfeld et al., abstract](https://pubmed.ncbi.nlm.nih.gov/22692205/) · [Kroef et al.](https://elifesciences.org/articles/69223)

Kroef et al. identified the catalytic zinc and a dimeric human active site. Their substrate panel tested GlcNAc-6-P against its C4 epimer and its 6-sulfated analogue. Re-expression of wild-type human protein lowered UDP-GlcNAc in knockout mouse embryonic stem cells. The D294A control failed to do so. These results distinguish the negative regulatory branch from the four forward reactions that synthesize UDP-GlcNAc. [Kroef et al., Figures 2 and 3](https://elifesciences.org/articles/69223)

## Compartment and family evidence

The Reactome ContentService record R-HSA-6803789 names its catalyst “N-acetylglucosamine-6-phosphate deacetylase activity of AMDHD2 [cytosol]”. The separate human sperm-nucleus study describes the purified nuclear fraction in its abstract. Confirming AMDHD2 in the peptide list requires gene-specific identification. [Reactome reaction](https://reactome.org/content/detail/R-HSA-6803789) · [Human sperm proteomics](https://pubmed.ncbi.nlm.nih.gov/21630459/)

The reviewed InterPro member file and UniProt query returned one human member, Q9Y303, in SF14. The family includes bacterial sugar deacetylases and adenine deaminases. A family-wide metal-dependent hydrolase fold therefore does not determine which substrate is recognized. The local production GO-CAM index has no Q9Y303 entry. The existing hexosamine biosynthesis module describes the forward reactions and now includes the optional AMDHD2 branch.

Manual literature searches covered AMDHD2, NagA, GFPT2, GlcNAc-6-P, Neu5Gc and human sperm proteomics. The automated research provider was unavailable.

## Subfamily and residue comparison

Column 290 of the PANTHER 19.0 alignment contains human Asp294, E. coli NagA Asp273, and E. coli adenine deaminase Asp284. Ninety-five of the 96 leaves have aspartate at this column. The exception is a tyrosine in SF14. The residue is shared across enzymes that act on different substrates, so its presence cannot identify the substrate. Positions were mapped by embedding the release alignment rows into their full sequences with the repository's PantherRelease, FamilyAlignment and column_of_position functions. The human D294A complementation result and the experimentally annotated NagA Asp273 provide independent functional anchors. [Human enzyme](https://elifesciences.org/articles/69223) · [E. coli NagA](https://www.uniprot.org/uniprotkb/P0AF18/entry)

Purified AgaAII from Shewanella sp. ANA-3 showed activities of 7.98 and 0.76 μmol mg⁻¹ min⁻¹ on GalNAc-6-P and GlcNAc-6-P, respectively. Leyn et al. assign it to the GalNAc pathway. InterPro classifies A0KYQ5 in SF14, but this accession is absent from the release 19.0 tree. The SF2 representative E. coli Ade hydrolyses adenine to hypoxanthine. [AgaAII specificity](https://pubmed.ncbi.nlm.nih.gov/22711537/) · [Adenine deaminase](https://pubmed.ncbi.nlm.nih.gov/11440125/)

The structured output “CCA [cytosol]” of R-HSA-6803789 points to R-ALL-193473, whose reference entity is cholate (CHEBI:29747). The reaction summary and Bergfeld et al. identify glycolate (CHEBI:29805). The correction applies to this reaction’s output. [Reactome output](https://reactome.org/content/detail/R-ALL-193473) · [Glycolate](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:29805) · [Bergfeld et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3436522/)

## Catalytic zinc, assembly and the downstream enzyme

The anomalous signal at the zinc K edge identifies one zinc ion in the human AMDHD2 active site. UniProt’s divalent-metal sites at 143, 211 and 232 are assigned by similarity to bacterial NagA. The structural result supports a new zinc ion binding annotation on the human protein. Size-exclusion chromatography and loss of activity in monomeric interface variants also show that the homodimer is the catalytic assembly. This review records dimerization as a requirement for deacetylation in the core function; the experiment did not identify a separate role for dimer formation. [Kroef et al., Figure 3](https://elifesciences.org/articles/69223)

The AMDHD2 GOA file contains 23 rows and lacks GO:0008270 or a descendant. An exact-term comparison against the human CA2 and CPE GOA files found an IDA annotation for CA2 (PMID:3151020) and an IEA annotation for CPE (GO_REF:0000002). These zinc-dependent enzymes illustrate that cofactor binding can be annotated alongside catalytic activity. GO classifies zinc ion binding under transition metal ion binding and metal ion binding. The production GO-CAM index contains no AMDHD2 entry.

Reactome lists R-HSA-446210 as the immediate parent of R-HSA-6803789. The modeled GlcNGc-6-P reaction supplies GlcN6P from the Neu5Gc pathway. In the N-acetyl reaction, AMDHD2 consumes GlcNAc-6-P. The negative regulatory sign comes from rescue in GFPT2-expressing cells. [Reactome event ancestry](https://reactome.org/ContentService/data/event/R-HSA-6803789/ancestors) · [Kroef et al., Figures 2 and 5](https://elifesciences.org/articles/69223)

Four generic protein-binding rows record GNPDA2 as the partner in two-hybrid and affinity-purification studies. UniProt records seven experiments for the canonical pair and three for Q9Y303-2 with Q8TDQ7-2. GNPDA2 can deaminate GlcN6P to fructose 6-phosphate and ammonium. The repeated association and consecutive reactions motivate the channeling question. Neither physical interaction nor a specific isoform pair demonstrates metabolite transfer or isoform preference. [AMDHD2 interaction record](https://www.uniprot.org/uniprotkb/Q9Y303/entry) · [Human GNPDA2](https://www.uniprot.org/uniprotkb/Q8TDQ7/entry)
