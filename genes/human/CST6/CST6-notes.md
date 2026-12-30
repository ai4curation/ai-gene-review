# CST6 evidence notes

## Human inhibitor and epidermal localization

The CST6 precursor has a secretory signal peptide (residues 1–28). The papain assay in PMID:8995380 established inhibitory activity for the cloned human protein. Kinetic analysis in PMID:16565075 identified cathepsins V and L as high-affinity targets. The two mutant specificities separate the cathepsin-binding surface (W135) from the legumain-binding surface (N64). Positions refer to the full Q15828 precursor. Immunoelectron microscopy in normal human epidermis resolves transport in lamellar granules and an extracellular pool at corneodesmosomes [PMID:16874311]. Transport in the same class of granule does not imply that the inhibitor and CTSV are packaged together.

The Ensembl Compara envelope row supplies Q9D1B1 and ENSMUSP00000025764. Q9D1B1 is mouse Cst6, MGI:1920970. The MGI GAF assigns GO:0001533 to Cst6 by IDA from PMID:12393798. That abstract identifies the granular layer and the follicular infundibulum. In human, cross-linking of recombinant CST6 to extracted stratum corneum proteins [PMID:11348457] does not establish incorporation into the native insoluble envelope. Extracellular corneodesmosomal staining is also anatomically distinct from incorporation into the envelope.

PMID:23533145 assayed exosomes isolated from two human EPS-urine pools. In BioStudies S-EPMC3773505, Supplemental Table 2 (NIHMS502285-supplement-Supplemental_Table_2.xlsx, sheet “SI Table 2”, row 103, columns A–H) identifies Q15828, Cystatin-M, CST6. The row reports one protein and 6, 5, 6 and 7 unique peptides across PCa_1, PCa_2, NC_1 and NC_2, respectively. This supports detection in the isolated fraction. The study did not measure CST6 activity there.

## Epidermal process and substrate specificity

CST6 depletion impairs stratification of reconstructed human skin [PMID:23163660]. Human p.Gln121* segregates with hypotrichosis and impairs inhibition of all three proteases. The authors could not assign a single enzyme to the hair phenotype [PMID:30425301, Results and Discussion]. The p.Gly84Asp family had skin abnormalities without hypotrichosis [PMID:36371786]. These results support a role in skin morphogenesis without establishing failure of initial follicle formation in every affected person. The original morphogenesis TAS [PMID:9099741] discusses expression during fetal development. It did not use the human skin-equivalent assay. The production GO-CAM index has no activity for Q15828.

Human CTSL can process and activate TGM3 [PMID:16565075]. TGM3 cross-links epidermal proteins after proteolytic activation [PMID:11980702]. Their colocalization in the human hair bulb and nail matrix [PMID:19005484] supports a shared tissue context. Mouse Cst6-null epidermis showed increased processed TGM3 [PMID:15044380]. Later double-knockout experiments found that loss of cathepsin L restored viability, whereas loss of TGM3 or legumain did not [PMID:20495178]. The biochemical module therefore models one route to transglutaminase activation. It does not assign the lethal mouse phenotype to TGM3.

## PANTHER and annotation checks

Release 19 has 17 leaves in 15 species. All belong to SF1. The separate InterPro reviewed-member inventory has 18 proteins with Q15828 as its only human member. Human has no GOA IBA rows. The release GAF contains three ancestral assertions on two of the 33 family nodes. The amniote activity has a human seed. The two mammalian assertions have one mouse seed. Neither the two opossum nor the two anole leaves is a second human paralog.

The Q15828 sequence-version-1 precursor was embedded into the release-19 alignment using panther_release.embed_row. N64 and W135 map to one-based columns 64 and 135. Across the 17 aligned leaves the residue pairs are N/W (12), D/W (2), S/W (1) and N/gap (2). Mouse Q9D1B1 has D/W. Both anole proteins retain W, and they differ at the legumain-contact column (S and N). A gap in a release alignment is not evidence of protein inactivity. Tests of the human sites assign target specificity; they do not make either site individually essential for all cysteine endopeptidase inhibition.

QuickGO exact-term queries found neither GO:0048730 nor GO:0097209 on human CST6 or mouse Q9D1B1. The MGI mouse process row is GO:0008544. Human FLG2 and KLK14 carry GO:0048730; human KLK7 and SPINK5 carry GO:0097209. GO:0048730 descends from GO:0009653. Search and source checks were performed on 2026-12-21. Falcon research was unavailable; these notes record manual literature and database review.

The second MGI epidermis-development IMP, PMID:12823437, mapped the ichq locus and tested several candidate genes. The causal Cst6 nonsense allele and its histological phenotype come from PMID:12393798. For human GO:0048730 the specific contribution is local inhibition of proteolysis during stratification. CST6-deficient human epidermal equivalents had increased free legumain activity (PMID:30425301, Fig. 5c). The experiment did not establish which protease must be inhibited for formation of multiple layers.

## PANTHER 19.0 inhibitor contacts

The release alignment and tree were read with PantherRelease.alignment and PantherRelease.tree for PTHR47033. Embedding the human Q15828 version 1 precursor in its alignment row gives one-based columns 36 and 80–84 for the UniProt reactive site and secondary contact loop. Columns 64 and 135 give the two target-specific contacts. Each row below is one release-tree leaf. A gap denotes a missing aligned residue.

| Release leaf | Species code | UniProt | Clade | G36 | 80–84 | N64 | W135 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PTN004257339 | CITSI | A0A067DF04 | outside Amniota | P | EVIED | N | gap |
| PTN002478780 | HUMAN | Q15828 | Mammalia | G | QLVAG | N | W |
| PTN000151503 | PANTR | H2Q454 | Mammalia | G | QLVAG | N | W |
| PTN002931554 | GORGO | G3R611 | Mammalia | G | QLVAG | N | W |
| PTN000151504 | MACMU | A0A5F8AIP9 | Mammalia | G | QLVAG | N | W |
| PTN000151506 | MOUSE | Q9D1B1 | Mammalia | G | QLVAG | D | W |
| PTN000151507 | RAT | Q8VHC1 | Mammalia | G | QLVAG | N | W |
| PTN000892625 | BOVIN | Q5DPW9 | Mammalia | G | QLVAG | N | W |
| PTN001349576 | PIG | F1RU34 | Mammalia | G | QLVAG | N | W |
| PTN001349577 | HORSE | A0A9L0R179 | Mammalia | G | QLVAG | N | W |
| PTN001686276 | FELCA | M3WIK5 | Mammalia | G | QLVAG | N | W |
| PTN000151510 | CANLF | A0A8I3NVE8 | Mammalia | G | QLVAG | N | W |
| PTN000151511 | MONDO | F7FUX4 | Mammalia | gap | QIMAS | D | W |
| PTN001349579 | MONDO | K7E4J7 | Mammalia | G | QLVTG | N | W |
| PTN008472509 | ORNAN | A0A6I8NT39 | Mammalia | G | QLVAG | N | gap |
| PTN001686280 | ANOCA | R4GCH1 | other Amniota | gap | QAVEG | S | W |
| PTN001349582 | ANOCA | A0A803T1Z6 | other Amniota | G | QVVAG | N | W |

At the amniote node, 14 of 16 leaves retain G36 and 15 of 16 retain QxVxG. Fourteen retain both. Opossum F7FUX4 has a gap at G36, QIMAS at 80–84, D at 64 and W at 135. Its sister copy K7E4J7 has G, QLVTG, N and W at these positions. Anole R4GCH1 retains the QAVEG loop and W135 with a gap at G36. The other anole copy retains both canonical features. Platypus A0A6I8NT39 retains G36 and QLVAG despite a gap at the W135 column. The sole leaf outside Amniota, Citrus sinensis A0A067DF04, has P at 36, EVIED at 80–84, N at 64 and a gap at 135.

Human p.Gly84Asp impaired cathepsin inhibition in the biochemical assays (PMID:36371786). This gives the terminal loop Gly functional weight. It does not establish the effect of the Ser in opossum F7FUX4. The opossum copy retains W135, but its combination of changes leaves inhibition of either target class uncertain.

In mouse, increased tissue legumain activity after Cst6 loss (PMID:15044380) supports regulation in the skin. Van den Bogaard et al. report that mouse cystatin M/E is inactive against legumain (PMID:30425301, Discussion). The precursor alignment resolves the residue identities as human N64 and mouse D at the corresponding column. The cathepsin L knockout rescue supports preservation of the broader inhibitor function in mouse (PMID:20495178).
