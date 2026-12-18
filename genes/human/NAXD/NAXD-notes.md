# NAXD evidence notes

Human NAXD restores NADH and NADPH by ATP-dependent removal of water from their (6S)-hydrates. NAXE interconverts hydrate stereoisomers and thereby supplies the S substrate. Patient fibroblasts accumulate damaged cofactors, and expression of wild-type NAXD reverses NADHX accumulation. Recombinant variant kinetics provide evidence for the human dehydratase. The human HAP1 rescue experiments distinguish cytosolic and mitochondrial forms. Cytosolic repair relieves an inhibition of serine synthesis downstream of the damaged cofactor. [Human genetics and biochemistry](https://pubmed.ncbi.nlm.nih.gov/30576410/) · [Compartment-specific rescue](https://pubmed.ncbi.nlm.nih.gov/39789421/)

## Compartments and source records

Reactome event R-HSA-6806967 gives its catalyst activity the following display name. This assigns the human reaction to the matrix by inference from mammalian experiments. The event summary names its mouse evidence. [Reactome event data](https://reactome.org/ContentService/data/query/R-HSA-6806967)

> ATP-dependent NAD(P)H-hydrate dehydratase activity of CARKD [mitochondrial matrix]

Reactome lists R-HSA-6806967 directly under the pathway R-HSA-196807 (Nicotinate metabolism). The event specifies repair of hydrated NAD(P)H. This pathway membership does not establish turnover of free nicotinate by NAXD. [Event hierarchy](https://reactome.org/ContentService/data/event/R-HSA-6806967/ancestors)

The human MitoCarta3.0 inventory includes NAXD/Q8IW45 and assigns the submitochondrial category MIM (inner membrane). MitoCarta describes its subcompartment calls as integrated estimates. This and the Reactome model agree on the organelle. Neither provides a direct measurement that distinguishes matrix-soluble protein from membrane association for human NAXD. Mammalian liver fractionation resolves cytosolic and mitochondrial activity. In transfected CHO cells an additional signal-peptide form localized to the ER and was glycosylated. The relative contribution of each endogenous human form remains unresolved. [MitoCarta3.0 human inventory](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html) · [Mammalian localization experiments](https://pubmed.ncbi.nlm.nih.gov/24611804/)

Morgenstern et al., Table S1A, rows 780–781 (protein groups 7874 and 7875) identify human NAXD in MitoCoP. For group 7874 the authors report 74.36% membrane association after sonication and 14.41% integral membrane fraction after carbonate treatment, classified as Peripheral. Group 7875 has no measured partition. The sheet's matrix column summarizes existing annotations. Membrane partitioning does not establish membrane identity or sidedness. The gene-local TSV reproduces columns A, C, H, Q and BX–BZ from those two rows with the supplied headers. [MitoCoP Table S1, sheet A](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

UniRule UR000375786 (version 16, MF_03157) still includes GO:0046496. QuickGO marks this grouping term obsolete. The rule's functional description specifies repair and the S epimer, supporting refinement to NAD(P)HX repair (GO:7770130). [UniRule record](https://rest.uniprot.org/unirule/UR000375786.json) · [GO term](https://www.ebi.ac.uk/QuickGO/term/GO:0046496)

> Catalyzes the dehydration of the S-form of NAD(P)HX at the expense of ATP, which is converted to ADP. Together with NAD(P)HX epimerase, which catalyzes the epimerization of the S- and R-forms, the enzyme allows the repair of both epimers of NAD(P)HX, a damaged form of NAD(P)H that is a result of enzymatic or heat-dependent hydration

The pinned GO snapshot contains the parent GO:0110051 (metabolite repair). The structured review uses that parent. QuickGO lists GO:7770130 (NAD(P)HX repair) as its child. [Current repair term and definition](https://www.ebi.ac.uk/QuickGO/term/GO:7770130)

## Family scope

The PANTHER 19.0 tree contains 156 proteins. Matching every persistent node against the complete 2026-08-28 PAINT IBD.gaf recovers four gains at three nodes. The family-local bacterial domain table joins all 34 bacterial tree accessions to their UniProt Pfam cross-references. All 34 carry PF01256. Twenty-seven also carry PF03853 (YjeF_N), which supplies the epimerase module in bifunctional proteins. The four Bacilli below PTN001758654 have only PF01256. Three other single-domain proteins lie elsewhere in the bacterial tree. [E. coli domain biochemistry](https://pubmed.ncbi.nlm.nih.gov/21994945/) · [Bacillus enzyme and Thermotoga fusion](https://pubmed.ncbi.nlm.nih.gov/22940582/)

The family release and the reviewed UniProt records were consulted directly because the InterPro PANTHER entry endpoint returned 404. Manual literature review used primary papers after the configured research provider was unavailable.
