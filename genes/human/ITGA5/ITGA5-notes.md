# ITGA5 mechanobiology review notes

## Research setup

- `just fetch-gene human ITGA5` seeded the GOA review and fetched the missing cached publications available from the seed.
- `just deep-research-falcon human ITGA5 --fallback perplexity-lite` was attempted for an external narrative review, but neither the Falcon nor Perplexity provider was available in this runtime. I therefore reviewed the seeded cached publications and the existing human `ITGB1` review manually.

## Main curation decisions

- Treat ITGA5 as the alpha subunit of the alpha5-beta1 fibronectin receptor. Its core GO surface is `GO:0004895` cell adhesion receptor activity, `GO:0001968` fibronectin binding, `GO:0007160` cell-matrix adhesion, `GO:0007229` integrin-mediated signaling pathway, `GO:0034674` integrin alpha5-beta1 complex, and focal-adhesion/plasma-membrane localization.
- Keep angiogenesis, definitive endoderm differentiation, CD40L signaling, P-selectin binding, ruffle/ruffle-membrane localization, anoikis, and wound-spreading outcomes as non-core: these are real ligand- or tissue-specific readouts of alpha5beta1 receptor function rather than the receptor's primary molecular role.
- Remove or refine the many `GO:0005515` protein binding rows. Alpha5-beta1 pairing belongs on `GO:0034674`, fibronectin/fibrillin/COMP rows are extracellular-matrix ligand binding rows, and protease/cytokine/cell-adhesion-molecule ligands get their specific binding term when the row's own paper supports one.
- Rows derived from `PMID:10022831`, `PMID:19141530`, and the receptor-crosstalk subset of `PMID:19267251` are alphaV-beta3 rows that landed on ITGA5. These were removed with `source_defects` for the upstream assigned-by groups.

## Mechanosensation scope

Alpha5-beta1 is a force-bearing extracellular-matrix receptor at focal adhesions, not a direct mechanosensitive ion channel. The reviewed evidence supports alpha5beta1 as a matrix-binding receptor and integrin signaling initiator upstream of focal-adhesion force coupling; it does not support `GO:0008381` mechanosensitive ion channel activity or direct sensory `detection of mechanical stimulus` BP terms.

## Force across the α5β1–fibronectin bond

Kong et al. clamped individual receptor–ligand bonds with an atomic force
microscope. Increasing load prolonged their lifetimes in the 10–30 pN range.
Both the recombinant receptor and membrane-derived α5β1 in supported bilayers
showed this behavior. This measures the lifetime of an existing bond under a
defined load. [Kong et al., PMID:19564406](https://pubmed.ncbi.nlm.nih.gov/19564406/)

Friedland et al. linked myosin-II tension to engagement of the fibronectin
synergy site and FAK phosphorylation. Seong et al. measured FAK activity in
adherent cells and found that the ligand determined the tension requirement.
FAK activation during α5β1 adhesion to fibronectin depended on tension, while
collagen I engagement by α2β1 could activate FAK without it. The module uses these cell experiments
for the kinase step and the force-clamp data for the physical bond.
[Friedland et al., PMID:19179533](https://pubmed.ncbi.nlm.nih.gov/19179533/) · [Seong et al., PMID:24222685](https://pubmed.ncbi.nlm.nih.gov/24222685/) · [Integrin–FAK/SRC module](../../../modules/integrin_fak_src_signaling.yaml)

## Endothelial response to oscillatory flow, 2026-12-30

Figure 1 of PMID:30629551 identifies the human cells and compares oscillatory shear with a static control. “To investigate the effects of OSS on the pattern of YAP nuclear localization, human umbilical vein ECs (HUVECs) were subjected to OSS (0.5 ± 4 dyn/cm 2 , 1 Hz) for different durations.” The peptide experiment tests α5β1 function in those cells. “HUVECs were exposed to OSS or ST for 6 hours with or without pretreatment with ATN161 (10 μmol/l).” “Pretreatment with ATN161 did not alter the YAP subcellular localization in HUVECs under static conditions, but completely blocked the OSS-induced YAP nuclear translocation ( Figure 1, I and J ).” The separate mouse genetic comparison supports an α5 contribution. “Moreover, in vivo evidence was obtained by examining the subcellular distribution of YAP in aortas of WT and Itga5 heterozygous knockout (α5 +/– ) mice.” “The flow pattern–dependent difference of YAP cellular distribution was abated in α5 +/– mice ( Figure 1K ).”

The biochemical response includes an increase in active α5 in lipid rafts [source: PMID:26733684 "In addition, OS increased the level of activated integrin α5 in lipid rafts through the regulation of membrane cholesterol and fluidity."]. The surrounding matrix can also affect α5 engagement [source: PMID:33068727 "Mechanistically, co-immunoprecipitation, mammalian two-hybrid and FRET assay results suggest that COMP bound directly to integrin α5 via its C-terminus."]. The YAP result is insufficient to assign every inflammatory response to α5β1. A study of different endpoints reports, “We now show that inhibiting αvβ3 integrins (S247, siRNA), but not α5β1 or αvβ5, blunts shear stress-induced proinflammatory signaling (NF-κB, p21-activated kinase) and gene expression (ICAM1, VCAM1).” [PMID:26212910]. The human peptide assay identifies a receptor-dependent response to applied flow. It does not establish the identity of the first sensor.

QuickGO exact-term check, 2026-12-30. Human α5 (P08648), β1 (P05556), αV (P06756) and β3 (P05106) returned zero hits for GO:0097706. The human exact-term query returned five TAS annotations, including ABL1 and PTK2. The term specifies both a vascular endothelial cell and an oscillatory flow stimulus. The retained adhesion and integrin-signaling rows specify neither. The GO-CAM index has no P08648 activity. The integrin–FAK/SRC module covers fibronectin force transmission and the PIEZO1 endothelial shear module covers calcium entry and alignment. Neither models the nuclear YAP readout.

## Subunit specificity and scope of the shear response

Sun et al. identified the cells used for raft proteomics in the Results [source: PMID:26733684 "We isolated total proteins from human umbilical vein ECs (HUVECs) that had been exposed to OS (0.5 ± 4 dyn/cm 2) or PS (12 ± 4 dyn/cm 2) for 2 h."]. The raft and inflammasome assays supply evidence about alpha5 itself [source: PMID:26733684 "Among 396 proteins redistributed in lipid rafts, integrin α5 was the most significantly elevated in lipid rafts under OS."] [source: PMID:26733684 "Indeed, the OS-induced cleavage of procaspase1 and pro-IL-1β, hallmarks of NLRP3 inflammasome induction, was reduced by α5 neutralizing antibody in a dose-dependent manner (Fig. 4 A)."]. The carotid knockdown measured inflammatory adhesion molecules in mice [source: PMID:26733684 "We used adenovirus (Ad)-mediated integrin α5 shRNA to infect partially ligated carotid arteries in Ldlr −/− mice and confirmed the knockdown of integrin α5 (Fig. 5 C, first four panels)."] [source: PMID:26733684 "Compared with control experiments (using Ad-GFP), Ad-integrin α5 shRNA decreased the OS-induced expressions of VCAM-1 and ICAM-1 (Fig. 5 C, fifth and sixth panels)."]. The evidence for nuclear YAP in human cells comes from the ATN161 experiment described above. The peptide has more than one integrin target [source: PMID:16985061 "In this study, we evaluated the ability of ATN-161 (Ac-PHSCN-NH2), a 5-mer capped peptide derived from the synergy region of fibronectin that binds to alpha5beta1 and alphavbeta3 in vitro, to block breast cancer growth and metastasis."].

All five human exact-term annotations for GO:0097706 cite Reactome R-HSA-9860927. That pathway explicitly places ITGA5:ITGB1 with ANXA2 in endothelial membrane lipid rafts and cites Li et al. for the YAP pathway. The lack of an ITGB1 annotation therefore reflects the coverage of the exported rows. The proposed ITGA5 row describes a vascular response to a particular flow pattern. The conserved core functions remain extracellular ligand binding, cell-matrix adhesion and integrin signaling.

## Which β subunit pairs with α5 to bind soluble CD40 ligand?

Takada et al. identify α5β1 and αvβ3 as distinct CD40L receptors. CD40L mutants that retained CD40 binding impaired B-cell activation. The mutations affected both integrins, so the B-cell readout cannot identify a requirement for α5β1 alone. UniProt P08648 assigns β3 to α5 in the FUNCTION sentence citing this study (entry version 253). The receptor in that sentence should be α5β1. [PMID:31331973]

Léveillé et al. measured soluble CD40L binding to purified α5β1. In human U937 cells, the α5β1 antibody P1D6 inhibited ligand binding. Soluble CD40L also induced α5β1 redistribution and ERK1/2 activation in these cells. In α5β1-negative BJAB cells, CD40 ligation still activated ERK1/2. These results support cytokine binding and a cell-dependent signaling role for α5β1. Both papers describe these experiments in their abstracts. [PMID:17182621]
