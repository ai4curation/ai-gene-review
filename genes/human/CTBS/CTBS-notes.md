# CTBS — human lysosomal di-N-acetylchitobiase

Fisher and Aronson cloned human placental and rat liver CTBS and recovered active enzyme from each cDNA (PMID:1527079). An early survey missed bovine liver activity (PMID:2751306). The later work detected low expression and residual activity in bovine brain and liver. This is an expression difference, insufficient grounds for placing a loss on the bovine coding sequence.

Park et al. (PMID:16115860, Figs. 7–8) digested Man3GlcNAc2 with recombinant human chitobiase and verified the released GlcNAc and shortened glycan by NMR. The core-specific human alpha1,6-mannosidase processed Man3GlcNAc, while the substrate with two GlcNAc residues resisted it. The reducing-end branch therefore connects AGA, CTBS and MAN2B2. MAN2B1 has distinct branch specificity.

The rat donor underlying three PAINT transfers is RGD:621338 (Q01460). Its IDAs all cite PMID:2751306. That study measured cleavage of reducing-end sugars from short chitin oligomers and glycoprotein-related substrates. In PMID:16794344, Fig. 1 assays chicken enzyme and Figs. 2–3 assay recombinant human enzyme on defined soluble oligomers. The GlcNAc released from these artificial substrates establishes linkage and end specificity. Neither assay measures degradation of intact chitin in a human tissue. UniProt's chitin-degradation pathway is based on the latter biochemical study.

Human CTBS is the only reviewed human protein in PTHR46290. In the release-19 alignment, human sequence-version-1 E143 (Swiss-Prot predicted proton donor) maps to alignment column 138, counting from one. Glutamate occurs in 50 of 55 leaves. SF1 has 42 Glu, one Asp and one Lys; SF4 has Lys, Ala and Tyr; SF5, SF6 and SF7 all retain Glu. Human, rat and bovine CTBS all retain Glu. A matching side chain alone does not establish expression, substrate choice or pathway membership.

QuickGO exact-term queries for lysosomal lumen and glycoprotein catabolic process returned zero for human CTBS, rat Ctbs and mouse Ctbs. Human MAN2B2 (Q9Y2E5), the next enzyme, returned both terms. The production GO-CAM index has no Q01459 entry. The lumen inference combines the human glycosylated secretory-pathway precursor, a signal peptide and enzyme action on free carbohydrate in the lysosome. A colostrum proteomics abstract describes the compartment but has no CTBS-specific identification. The underlying protein table could not be verified.

The current GO vocabulary includes chitinase and exochitinase activities, but neither specifies the one-residue reducing-end cleavage of an asparagine-linked glycan core. RHEA:84983 supplies a defined N-glycan substrate and products. EC 3.2.1.201 releases a chitobiose unit and is a different activity.

Manual literature review used the primary studies above, including the published figures for the NMR and chitooligosaccharide assays. The Falcon research provider was unavailable in the shared runtime.

The active rat enzyme Q01460 (sequence version 1, PMID:2751306) has its predicted proton-donor Glu128 at the same alignment column as human Glu143.

## QuickGO source rows

QuickGO returned 22 source records on 2026-12-21. The deposited QuickGO TSV includes the annotation-extension column and all 22 records. Two pairs of GO:0016798 IDAs can be distinguished only by the extension. Each original row is retained in the review, including its WITH/FROM and any extension. The distinguishing QuickGO records are listed below.

| QuickGO record | Term | Reference | Extension |
| --- | --- | --- | --- |
| UniProtKB:Q01459!237989717 | GO:0016798 | PMID:16115860 | None |
| UniProtKB:Q01459!237989718 | GO:0016798 | PMID:16115860 | part_of(GO:0016052),has_input(CHEBI:53458),has_output(CHEBI:154381) |
| UniProtKB:Q01459!237989719 | GO:0016798 | PMID:16794344 | None |
| UniProtKB:Q01459!237989720 | GO:0016798 | PMID:16794344 | part_of(GO:0006032) |
| UniProtKB:Q01459!237989730 | GO:0005576 | PMID:16502470 | part_of(UBERON:0001914) |

The inspected ARBA00027452 condition set matches Metazoa together with IPR001223 and IPR001579. These GH18 signatures identify a catalytic family. They cannot distinguish turnover of polymeric chitin from turnover of the chitobiose core of an N-glycan.

## Primary assay and module comparators

Aronson and Halloran identify chicken enzyme in Figure 1 and recombinant human enzyme in Figure 2. [Primary figure excerpts](CTBS-PMID_16794344-figures.md)

Release 19.0 places human MAN2B2 (UniProtKB:Q9Y2E5, HGNC:29623) at leaf AN246 of PTHR11607, in subfamily SF28. This independently verifies the next enzyme in the module against the family tree.

## Source-record decisions

In QuickGO record 237989718, the measured N-glycan reaction supports refining the process extension to oligosaccharide catabolism (GO:0009313). Record 237989720 should lose its chitin-process extension because it measures linkage specificity on soluble oligomers. The imported extensions identify the original records. The review records the requested edits separately.

The GO:0016798 and GO:0016052 assay rows support specific descendants. The ARBA rows stop at the broader terms. The same-term validator reports these two differences, so the review remains DRAFT under the pre-review decision.
