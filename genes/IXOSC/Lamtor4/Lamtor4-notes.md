# Ixodes scapularis Lamtor4

UniProtKB A0ACM8EJL6, RefSeq XP_040063525.1, LOC120837942. The tick and human proteins carry IPR034601 and PTHR33967:SF1 and have lengths of 98 and 99 residues. The tick sequence matches the complete PANTHER 19.0 B7PZB0 sequence at AN50 (PTN002143754). Lamtor4-mapping-sources.txt records the leaf, source sequence, stable node identifiers, ancestral IBD records and mapping lines. The tick and human protein identifiers are tabulated in modules/ixodes_ragulator_dimer-source-analysis/identifiers.tsv.

## Literature search

Europe PMC, 2026-12-30. TITLE_ABS:(Ixodes OR "blacklegged tick") AND TITLE_ABS:(Ragulator OR LAMTOR4 OR LAMTOR5 OR C7orf59 OR HBXIP) returned 0 records. TITLE_ABS:(A0ACM8EJL6 OR Q4PM15 OR LOC120837942) returned 0. Substituting TITLE_ABS:(human) for the species clause returned 83 records. Manual primary-paper review followed the unsuccessful Falcon and Perplexity runs.

## Assembly, location and signaling

The human dimer has a solved structure. [source: PMID:31314152 "Here, we present the crystal structure of human HBXIP-C7orf59 dimer (LAMTOR 4/5) at 2.9 Å and identify a phosphorylation site on C7orf59 which modulates its interaction with p18."]

The dimer stabilizes p18. [source: PMID:31314152 "Additionally, we demonstrate the requirement of HBXIP-C7orf59 to stabilize p18 and allow further binding of MP1-p14."]

Tagged human subunits recovered Ragulator partners in HEK-293T cells. [source: PMID:22980980 "When expressed in HEK-293T cells, FLAG-tagged HBXIP or C7orf59, but not Rap2a, co-immunoprecipitated endogenous RagA, which is highly similar but far more abundant than RagB (Figure S1D, S1E), RagC, p18, and MP1 at similar levels as FLAG-p14 (Figures 1A,B)."]

C7orf59 co-localized with p18. [source: PMID:22980980 "When co-expressed along with Ragulator proteins in HEK-293T cells, HBXIP and C7orf59 co-localized with p18 (Figure 1D), consistent with the lysosomal localization of other Ragulator components ( Nada et al., 2009 ; Sancak et al., 2010 ; Wunderlich et al., 2001 )."]

The structural model assigns lysosomal anchoring to p18. [source: PMID:29123114 "p18 is tethered to the lysosome through the N-terminal lipid-modifications, and then anchors the MP1-p14 and C7orf59-HBXIP heterodimers with its C-terminal regions to assemble the Ragulator complex."]

Fly S2 cells support the amino acid-dependent TORC1 response. [source: PMID:22980980 "Finally, consistent with the conserved functions of the Rag and Ragulator proteins in Drosophila ( Kim et al., 2008 ; Sancak et al., 2010 ; Sancak et al., 2008 ), treatment of S2 cells with dsRNAs targeting the HBXIP (CG14812) or C7orf59 (CG14977) fly orthologs strongly inhibited dTORC1 activation by amino acids (Figure 2C)."]

Human HEK-293T cells gave the corresponding response. [source: PMID:22980980 "In HEK-293T cells, RNAi-mediated reductions in HBXIP or C7orf59 expression blunted mTORC1 activation by amino acids, as detected by S6K1 phosphorylation, to similar extents as knockdowns of the established Ragulator proteins p18 and p14 (Figure 2A)."]

Isolated Ragulator subassemblies were tested separately for exchange activity. [source: PMID:22980980 "To determine if the exchange activity of Ragulator depends on a particular subunit, we tested p14-MP1, HBXIP-C7orf59, and p18 separately in the GDP exchange assay. Unlike the pentameric complex, none of these subassemblies increased GDP dissociation from RagB (Figure 5G)."]

The original pentamer assay detected RagA/B exchange. [source: PMID:22980980 "The expanded Ragulator has nucleotide exchange activity toward RagA and RagB and interacts with the Rag heterodimers in an amino acid- and v-ATPase-dependent fashion."]

A recombinant preparation gave a negative result on RagA–RagC. [source: PMID:29123114 "In addition, our biochemical data also show that the recombinant Ragulator complex exhibits no measurable GEF activity towards RagA–RagC (Supplementary Fig. 14)."]

HDX-MS used recombinant human subunits. [source: PMID:29107538 "Full-length human Ragulator subunits Lamtor1-5 (Fig. 1A) were co-expressed in insect cells and purified (Fig. 1B)."]

HDX-MS detected an effect on the conformation of RagA. [source: PMID:29107538 "We found by HDX-MS that Ragulator selectively destabilizes the GDP-specific conformation of RagA, consistent with the expectation for a functional RagA GEF."]

A later assay distinguished nucleotide release from RagC and loading of RagA. [source: PMID:30181260 "Ragulator triggers GTP release from RagC, thus resolving the locked inactivated state of the Rag GTPases. Upon arginine binding, SLC38A9 converts RagA from the GDP- to the GTP-loaded state, and therefore activates the Rag GTPase heterodimer."]

## Mapping and same-role checks

Current target GOA has five electronic annotations. The PTHR33967 root gain has the subunit qualifier for GO:0005085. On 2026-12-30 QuickGO returned contributes_to GO:0005085 for both human LAMTOR4 (Q0VGL1) and its dimer partner LAMTOR5 (O43504) by IDA from PMID:22980980 and PMID:29107538. The same-role comparator for the proposed row is Q0VGL1. The Figure 5 subassembly assay quoted above supplies the biological justification.

For both biological process gains, PAINT names fly FBgn0035469 as well as human Q0VGL1. The fly protein maps to Q9VZL6 in the tree. The human and fly depletion results above identify TORC1 as the branch involved. The two database mappings stop at GO:0032008. The candidate PAINT coverage question concerns the tick leaf and its current accession; no further ancestral gain is needed.

The tick lysosomal assignment refers to assembled Ragulator. The co-expressed human constructs do not establish where the free tick dimer resides. The predicted Lamtor4–LTOR5 pair is modeled in modules/ixodes_ragulator_dimer.yaml.
