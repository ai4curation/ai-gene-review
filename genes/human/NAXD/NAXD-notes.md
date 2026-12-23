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

QuickGO returned the following active term on 2026-12-19. [QuickGO record](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:7770130)

> GO:7770130 — NAD(P)HX repair

> A metabolite repair process in which NADHX and NADPHX, the redox-inactive hydrated derivatives of NADH and NADPH that form spontaneously or by enzymatic side reactions, are converted back to NADH and NADPH. The (R)-epimers are first converted to the (S)-epimers by NAD(P)HX epimerase, and (S)-NAD(P)HX is then dehydrated by an ATP- or ADP-dependent NAD(P)HX dehydratase.

## Human targeting forms

NP_001229811.1 encodes the 329-residue mitochondrial precursor (mNAXD), also represented by the unreviewed UniProtKB accession A0A7P0T9D8. Initiation at the downstream Met3 start yields the 298-residue cytosolic enzyme (cNAXD), corresponding to residues 32–329 of NP_001229811.1. The supplement to Van Bergen et al. distinguishes this internal translation start from alternative first exons. The 347-residue spNAXD precursor with a signal peptide is NP_001229810.1 (Q8IW45-1). NP_060680.2 (Q8IW45-2) shares the signal-peptide sequence but differs at its C terminus. The targeting experiment on spCARKD does not establish the localization of this extended human product. [Van Bergen et al., supplementary material, pp. 48–49](https://orbilu.uni.lu/bitstream/10993/37920/1/VanBergen%20et%20al%20-%202018%20-%20NAXD%20deficiency_authors%20post-print.pdf#page=48)

The HAP1 study used the same human cDNA (NM_001242882.1) for both rescue constructs. The four named products in reviewed Q8IW45 have lengths 347, 390, 126 and 237 residues. None is the 298-residue cytosolic product. The review assigns cytosol to the functional class and leaves the UniProt isoform accession unassigned. [Human rescue study](https://pubmed.ncbi.nlm.nih.gov/39789421/) · [UniProtKB record and sequences](https://www.uniprot.org/uniprotkb/Q8IW45/entry)

UniProt assigns ATP-contact sites at residues 246–250 and 265–274 by HAMAP. The human activity assay establishes the use of ATP as a phosphoryl donor. These predicted contacts provide no independent evidence for a separate ATP-binding function.

## Interaction evidence

The gene-local interaction table extracts MITAB columns 1, 2, 9 and 14 from the IntAct Q8IW45 query. Each line is one representative interaction record for an exact NAXD–partner–publication combination, retaining partner isoform identifiers. For two GOA rows, the retrieved IntAct data identify the pair in other studies but do not establish that pair in the row's own publication. [IntAct MITAB query](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q8IW45?format=tab25)

## Family scope

The PANTHER 19.0 tree contains 156 proteins. Matching every persistent node against the complete 2026-08-28 PAINT IBD.gaf recovers four gains at three nodes. The domain table matches the 34 descendants of PTN000287613 by leaf ID, organism code and UniProt accession. Of the 31 bacterial proteins, 24 carry both PF01256 and PF03853 and seven carry only PF01256. All three eukaryotic descendants carry both domains. The paths to Leishmania major Q4QFL5 and Monosiga brevicollis A9V2V7 cross the transfer node PTN008540263. The path to Trypanosoma brucei Q57WJ2 crosses PTN008341492. QuickGO records an IBA for GO:0052855 from PTN000287613 on each of these three accessions. The ADP donor assignment is a phylogenetic inference for them. The assays establishing ADP use tested E. coli Nnr and B. subtilis YxkO. [E. coli domain biochemistry](https://pubmed.ncbi.nlm.nih.gov/21994945/) · [Bacillus enzyme and Thermotoga fusion](https://pubmed.ncbi.nlm.nih.gov/22940582/)

In PANTHER 19.0, PTN001758654 is the common ancestor of Q8DQD2 on daughter PTN001758655 and P94368, Q2G2P8 and Q8Y6R2 on daughter PTN001758656. These are its only four leaves.

The family release and the reviewed UniProt records were consulted directly because the InterPro PANTHER entry endpoint returned 404. Manual literature review used primary papers after the configured research provider was unavailable.
