---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG13
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75143
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 40
citation_count: 41
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG13 (human)

## Current model (mechanistic narrative)

ATG13 is a central scaffold of the autophagy initiation machinery, assembling with ULK1/2 and FIP200 into a constitutive ~3-MDa complex whose activity is gated by nutrient signaling and which is essential for autophagosome formation [PMID:19211835, PMID:19258318]. ATG13 and FIP200 together stimulate ULK1 kinase activity and direct ULK1 to the pre-autophagosomal structure, and ATG13 also serves as the obligate bridge that incorporates ATG101 into the complex and stabilizes it [PMID:19258318, PMID:19597335, PMID:19287211]. Architecturally the protein is bipartite: an N-terminal HORMA domain whose conserved Arg residues recruit the PI3-kinase subunit Atg14 and which directly binds Atg9 vesicles to deliver them to the PAS, and a large C-terminal intrinsically disordered region that engages ULK1, FIP200, Atg17, LC3 via a LIR motif, and acidic phospholipid membranes [PMID:23509291, PMID:24290141, PMID:25737544, PMID:31352862, PMID:40552710]. The ATG13 HORMA domain pairs with ATG101 in a Mad2-like conformational heterodimer that anchors the complex to PI3P-enriched membranes through WIPI3/WIPI2 binding and positions the ULK1 kinase domain for substrate phosphorylation [PMID:26299944, PMID:bio_10.1101_2025.11.07.687251]. ATG13 activity is set by reversible phosphorylation: mTORC1 (Ser-258) and AMPK (Ser-224) phosphorylate ATG13 to inhibit initiation, while dephosphorylation switches autophagy on, with additional kinase inputs from PKA, CDK1/cyclin B during mitosis, and Mec1 coupling autophagy to nutrient and DNA-damage states [PMID:26801615, PMID:19805182, PMID:32516310, PMID:36574691]. Beyond the canonical complex, an ATG13-ATG101 subcomplex regulates ATG9A distribution independently of ULK1, and ATG13 abundance is further controlled post-translationally by linear ubiquitination and proteasomal degradation and post-transcriptionally by mRNA stabilization [PMID:34369648, PMID:32543267, PMID:36148140, PMID:39414370]. ATG13 function is broadly conserved from yeast Atg13 through Drosophila and C. elegans EPG-1 [PMID:15743910, PMID:19225150, PMID:19377305].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0008289 lipid binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-1640170 Cell Cycle, R-HSA-8953897 Cellular responses to stimuli
- **partners:** ULK1, FIP200, ATG101, ATG9A, WIPI3, WIPI2, LC3B, ATG17
- **complexes:** ULK1-ATG13-FIP200 (ULK initiation complex), ATG13-ATG101 HORMA heterodimer, Atg1-Atg13-Atg17 complex (yeast)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | ATG13 forms a stable ~3-MDa complex with ULK1 and FIP200 in mammalian cells; this complex is constitutively assembled regardless of nutrient conditions (unlike the yeast counterpart). mTORC1 is incorporated into the ULK1-ATG13-FIP200 complex through ULK1 in a nutrient-dependent manner and directly phosphorylates both ULK1 and ATG13 to suppress autophagy. ATG13 localizes to the autophagosomal isolation membrane and is essential for autophagosome formation. | PMID:19211835, PMID:19258318 | Molecular biology of the cell |
| 2009 | High | FIP200 and ATG13 each enhance ULK1 kinase activity individually, but both are required for maximal ULK1 kinase activity stimulation, as demonstrated in cellular experiments and a de novo in vitro reconstituted reaction. ATG13 and FIP200 are also critical for correct localization of ULK1 to the pre-autophagosome and for ULK1 protein stability. | PMID:19258318 | The Journal of biological chemistry |
| 2009 | High | ATG101, a novel mammalian protein with no yeast homolog, directly interacts with ATG13 and associates with the ULK-ATG13-FIP200 complex. In ATG13 siRNA-treated cells, ATG101 is present only as a monomer, establishing ATG13 as the scaffold for ATG101 incorporation. ATG101 stabilizes ATG13 and ULK1 basal phosphorylation; its depletion blocks autophagosome formation. | PMID:19597335, PMID:19287211 | Autophagy |
| 2009 | Medium | ATG101 stabilizes ATG13 from proteasomal degradation and interacts with ULK1 in an ATG13-dependent manner, placing ATG13 as the bridge between ATG101 and ULK1 in the initiation complex. | PMID:19287211 | Autophagy |
| 2004 | High | In yeast, the Atg1-Atg13 signaling complex governs retrograde transport of Atg9 and Atg23 from the pre-autophagosomal structure (PAS); Atg1 kinase activity is required specifically for Atg23 retrieval, while Atg9 recycling additionally requires Atg18 and Atg2. | PMID:14723849 | Developmental cell |
| 2005 | High | In yeast, Atg17 physically associates with the Atg1-Atg13 complex; Atg17 binding to Atg1 requires Atg13 as an intermediary (Atg17-Atg1 interaction is lost in atg13Δ cells). A point mutation in Atg17 (C24R) reduces Atg13 affinity, impairs Atg1 kinase activity, and causes autophagy defects, demonstrating that Atg17-Atg13 complex formation is required for normal autophagosome formation and Atg1 activation. | PMID:15743910 | Molecular biology of the cell |
| 2009 | High | In Drosophila, Atg1 and Atg13 form a complex; Atg13 phosphorylation is greatest under autophagic (starvation) conditions rather than being inhibitory as in yeast, and phosphorylation does not prevent Atg1-Atg13 association. Atg13 stimulates Atg1 autophagic activity and Atg1's inhibition of TOR signaling, in part by disrupting normal TOR trafficking. Excess Atg13 paradoxically inhibits autophagosome expansion. | PMID:19225150 | Molecular biology of the cell |
| 2009 | High | In yeast, both the Tor and PKA signaling pathways independently phosphorylate Atg13 to regulate autophagy. PKA directly phosphorylates Atg13 at sites distinct from Tor phosphorylation sites, and these PKA phosphorylation events regulate Atg13 localization to the preautophagosomal structure (PAS). | PMID:19805182 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | In yeast, TORC1 directly phosphorylates Atg13 on at least eight serine residues. Expression of an unphosphorylatable Atg13 mutant (Atg13-8SA) bypasses the TORC1 pathway to induce autophagy in vegetatively growing cells, demonstrating that Atg13 dephosphorylation is a molecular switch for autophagy induction and Atg1 complex formation. | PMID:20383061 | Autophagy |
| 2011 | High | The Hsp90-Cdc37 chaperone complex stabilizes and activates ULK1, which in turn phosphorylates ATG13 causing its release from ULK1 and recruitment to damaged mitochondria. Hsp90-Cdc37, ULK1, and ATG13 phosphorylation are all required for efficient mitochondrial clearance (mitophagy). | PMID:21855797 | Molecular cell |
| 2011 | High | ATG13 function in autophagy strictly depends on FIP200 binding; an ATG13-deficient cell line demonstrates that ATG13 is indispensable for autophagy induction. Furthermore, a short C-terminal peptide motif of ATG13 mediates ULK1/2 binding, but a ULK1/2 binding-deficient ATG13 variant can partially restore autophagic activity, indicating ATG13 has ULK1/2-independent functions mediated through FIP200. | PMID:22024743, PMID:26213203 | Autophagy |
| 2013 | High | The N-terminal domain of Atg13 adopts a HORMA (Hop1, Rev7, Mad2) fold revealed at 2.3-Å resolution by X-ray crystallography. This HORMA domain is required for autophagy and for recruitment of the PI 3-kinase subunit Atg14 to the PAS, but is not required for Atg1 interaction or Atg13 recruitment to the PAS. Two conserved Arg residues in the HORMA domain (putative phosphate sensors) are essential for autophagy and Atg14 recruitment. | PMID:23509291 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | High | ATG13 interacts with all three human LC3 isoforms (LC3A, LC3B, LC3C) via its LIR (LC3-interacting region) motif. Crystal structures of LC3A and LC3C complexed with the ATG13 LIR reveal that the side-chain of Lys49 in LC3 acts as a gatekeeper regulating LIR binding; mutation of Lys49 in LC3A significantly reduces LC3A-positive puncta formation. | PMID:24290141 | Structure |
| 2015 | High | The N-terminal HORMA domain of Atg13 directly binds Atg9 (a multispanning membrane protein on Atg9 vesicles). HORMA domain mutants unable to interact with Atg9 impair PAS localization of Atg9 vesicles and cause severe defects in starvation-induced autophagy. Thus, the Atg13 HORMA domain recruits Atg9 vesicles to the PAS as a mechanistically distinct step from complex scaffold formation by the C-terminal disordered region. | PMID:25737544 | Proceedings of the National Academy of Sciences of the United States of America |
| 2015 | High | The human ATG13 HORMA domain and the full-length HORMA-domain-only protein ATG101 form a heterodimer whose crystal structure reveals an architecture conserved with the Mad2 conformational heterodimer and S. pombe Atg13-Atg101. The WF finger motif essential for ATG101 function is sequestered in a hydrophobic pocket, suggesting regulated exposure. Conserved hydrophobic pockets in the dimer surface are suggestive of additional protein-interaction sites. | PMID:26299944 | Structure |
| 2016 | High | mTOR directly phosphorylates ATG13 on Ser-258, while Ser-224 is modulated by the AMPK pathway. In ATG13-knockout cells reconstituted with unphosphorylatable ATG13, ULK1 kinase activity is more potent and starvation-induced ATG13/ULK1 translocation and autophagy are accelerated. Thus, ATG13 phosphorylation by mTOR and AMPK inhibits autophagy initiation. | PMID:26801615 | The Journal of biological chemistry |
| 2016 | High | Atg13 contains a large intrinsically disordered region (IDR) with two distinct binding sites for Atg17 that mediate intercomplex linkages between Atg17-Atg29-Atg31 subcomplexes, driving supramolecular self-assembly of multiple Atg1 complexes. This assembly promotes Atg1 autophosphorylation, Atg9 vesicle recruitment, and Atg9 phosphorylation by Atg1. | PMID:27404361 | Developmental cell |
| 2016 | Medium | PP2A phosphatases (PP2A-Cdc55 and PP2A-Rts1), activated upon TORC1 inactivation, are required for sufficient Atg13 dephosphorylation and consequent autophagy induction. Overexpression of non-phosphorylatable Atg13 suppresses autophagy defects in PP2A mutants, placing PP2A-mediated Atg13 dephosphorylation upstream of Atg1 kinase activation and PAS formation. | PMID:27973551 | PloS one |
| 2011 | Medium | Atg13 promotes formation of a specific Atg1-Atg1 self-interaction in yeast. This Atg1 homodimerization is correlated with autophagy induction, is required for Atg1 kinase activity, and facilitates autophosphorylation of Thr-226 in the Atg1 activation loop. Disruption of the Atg1-Atg1 complex results in diminished autophagy and Atg1 activity. | PMID:21712380 | The Journal of biological chemistry |
| 2018 | High | The C-terminal intrinsically disordered region (IDR) of yeast Atg13 directly binds phospholipid membranes via electrostatic interactions (positively charged residues) and hydrophobic insertion of a Phe residue. Two sets of IDR residues mediating phospholipid binding overlap with the Vac8-binding domain, making Atg13 binding to phospholipids and Vac8 mutually exclusive; both interactions are required for efficient autophagy. | PMID:31352862 | Autophagy |
| 2018 | High | The dynamic Atg13-free conformation of the Atg1 EAT domain is required for phagophore expansion. Atg1 is present on autophagic puncta at ~twice the stoichiometry of Atg13. An EAT domain mutant (ATG1DD) that selectively disrupts the Atg13-free state shows reduced PAS formation and fails to support phagophore expansion, demonstrating a second EAT domain function independent of Atg13. | PMID:29540529 | Molecular biology of the cell |
| 2020 | Medium | LUBAC (E3 ubiquitin ligase complex, via RNF31/HOIP) mediates linear ubiquitination of ATG13 at the phagophore. OTULIN deubiquitinase counteracts this modification. In OTULIN-knockdown cells, excessively ubiquitinated ATG13 accumulates at the phagophore and blocks autophagosome maturation. LUBAC activity promotes autophagy initiation, while OTULIN is required for maturation. | PMID:32543267 | Autophagy |
| 2020 | High | CDK1/cyclin B phosphorylates both ULK1 and ATG13 during mitosis. CDK1-induced ULK1-ATG13 phosphorylation promotes mitotic autophagy and cell cycle progression. Double knockout of ULK1 and ATG13 blocks cell cycle progression and decreases cancer cell proliferation in cell line and mouse models. | PMID:32516310 | PLoS biology |
| 2021 | High | ATG9A interacts with the ATG13-ATG101 dimer independently of ULK1, as shown by split-mVenus and knockout/reconstitution approaches. Deletion of ATG13 or ATG101 causes aberrant accumulation of ATG9A at stalled p62/ubiquitin clusters, rescuable by a ULK1 binding-deficient ATG13 mutant, establishing a ULK1-independent ATG13-ATG101-ATG9A axis that regulates ATG9A distribution. | PMID:34369648 | EMBO reports |
| 2022 | High | In yeast, Mec1 (DNA damage sensor kinase) directly binds Atg13 through a Mec1-Binding Region (MBR) on Atg13 and an Atg13-Binding Region (ABR) on Mec1. Disruption of MBR or ABR impairs recruitment of both Mec1 and Atg13 to the PAS and blocks glucose starvation-induced autophagy, placing this direct Mec1-Atg13 interaction upstream of PAS assembly. | PMID:36574691 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | Medium | In yeast, autophagy termination during persistent starvation is mediated by re-phosphorylation of Atg13 by the Atg1 protein kinase (also modulated by PP2C phosphatases), leading to PAS dispersal. A vacuolar membrane protein Tag1 is required for this termination; tag1Δ cells show defective Atg13 re-phosphorylation and persistent PAS. | PMID:33536246 | Journal of cell science |
| 2022 | High | Cdc14 phosphatase dephosphorylates Atg13 in a spatiotemporally controlled manner during meiotic anaphase I and II (following Cdc14 relocalization from nucleolus to cytoplasm), stimulating Atg1 kinase activity and autophagy to support meiotic progression and sporulation. | PMID:35238874 | The Journal of cell biology |
| 2022 | High | Comprehensive phospho-mapping identifies 48 in vivo phosphorylation sites on yeast Atg13. Reciprocal phospho-mimetic and phospho-deficient mutants reveal that dynamic phospho-regulation of Atg13 is critical: insufficient or excessive autophagy from disrupted regulation are both detrimental to cell survival. Atg11 is found to contribute to bulk autophagy even during nitrogen starvation by cooperating with Atg1 in driving phase separation of the PAS. | PMID:38233718 | EMBO reports |
| 2023 | Medium | PM2.5-induced downregulation of ALKBH5 promotes m6A methylation of ATG13 mRNA at site 767, enhancing ATG13 expression and ULK complex-regulated autophagy and epithelial inflammation in lung cells. | PMID:37295326 | Journal of hazardous materials |
| 2022 | Medium | LPS induces proteasomal degradation of ATG13 in hepatic stellate cells via p38 MAPK activation. Atg13 knockdown markedly inhibits autophagy and promotes LPS-induced inflammation. Ubiquitination of ATG13 leading to proteasomal degradation is dependent on p38 MAPK, positioning Atg13 as a mediator between autophagy and proteasomal pathways. | PMID:36148140 | Mediators of inflammation |
| 2021 | Medium | ERK1/2 associates with ATG13 and FIP200 upon glucose starvation; ATG13 and FIP200 contain ERK consensus phosphorylation sites. Phospho-defective ATG13 mutants block glucose starvation-induced autophagy and sensitize renal cells to hypoglycemia-induced death, while phospho-mimetic ATG13 mutants induce autophagy and protect cells. | PMID:33682133 | Journal of cellular physiology |
| 2021 | Medium | HSBP1 (a small coiled-coil protein) physically interacts with FIP200 and ATG13 (binding via FIP200). HSBP1 depletion reduces stability of ULK kinase complex subunits and impairs autophagy induction. The FIP200-ATG13 subcomplex negatively regulates HSBP1's pro-picornaviral function during infections. | PMID:34869056 | Frontiers in cellular and infection microbiology |
| 2020 | Medium | Live imaging and mathematical modeling of ATG13 translocation reveal that in nonselective autophagy ATG13 recruitment follows a normal distribution of intensity/duration, while mitophagy involves multiple, oscillatory ATG13 translocations whose number is directly proportional to the diameter of targeted mitochondrial fragments, consistent with successive phagophore nucleation events. | PMID:32320309 | Autophagy |
| 2025 | High | AlphaFold-based structure prediction and in vitro validation establish that the intrinsically disordered region of ATG13 engages the bases of two UBL domains in the FIP200 dimer via two phenylalanines, and also binds the tandem MIT domain of ULK1, yielding a 1:1:2 stoichiometry for the ULK1-ATG13-FIP200 core complex. Each pairwise interaction (ULK1-ATG13, ATG13-FIP200) additively contributes to autophagic flux. | PMID:40552710 | eLife |
| 2024 | Medium | The RNA-binding protein YBX3 interacts with and stabilizes ATG13 mRNA via its 3' UTR, increasing ATG13 protein expression. YBX3 depletion reduces ATG13 mRNA and protein levels in multiple human cell lines, identifying posttranscriptional mRNA stabilization as a regulatory mechanism for ATG13 abundance. | PMID:39414370 | FEBS letters |
| 2025 | High | ATG13:ATG101 HORMA dimer forms a tight complex with WIPI3 (and WIPI2). Bound to WIPIs, ATG13:ATG101 aligns with membranes and inserts the ATG101 WF finger into the membrane. A PVP motif within the ULK1 IDR docks onto the ATG13:ATG101 HORMA surface, bringing the ULK1 kinase domain near the membrane for substrate phosphorylation. WIPI3:ATG13 engagement is required for ATG16L1 phosphorylation by ULK1, ATG13 puncta formation, and bulk autophagic flux. | PMID:bio_10.1101_2025.11.07.687251 | bioRxiv |
| 2025 | Medium | ULK1 phosphorylates ATG101, triggering ATG101 homo-dimerization that dramatically accelerates ATG101 association with ATG13 and ATG9A to form the ATG9A-ATG13-ATG101 initiation complex. ATG101 dimers create a positive autocatalytic feedback propagating activation independently of further ULK1 activity, and this memory of activation persists for hours after dephosphorylation. | PMID:bio_10.1101_2025.06.27.661946 | bioRxiv |
| 2009 | Medium | In C. elegans, the divergent ATG13 homolog EPG-1 (encoded by epg-1) directly interacts with the C. elegans Atg1 homolog UNC-51 and is required for autophagy-regulated processes including degradation of aggregate-prone proteins and survival under starvation. | PMID:19377305 | Autophagy |
| 2012 | Medium | In C. elegans, EPG-9 (ATG101 homolog) directly interacts with EPG-1 (ATG13 homolog) and is essential for autophagic degradation of protein aggregates and animal survival under starvation, establishing a conserved ATG101-ATG13 interaction across metazoans. | PMID:22885670 | Autophagy |
| 2024 | Medium | Transmembrane mitophagy receptors BNIP3 and NIX can initiate autophagosome biogenesis via a WIPI-ATG13 complex independently of the FIP200/ULK1 complex, establishing that ATG13 participates in a ULK1-independent membrane recruitment pathway for selective mitophagy. | PMID:bio_10.1101_2024.08.28.609967 | bioRxiv |

## Citations

- PMID:14723849
- PMID:15743910
- PMID:19211835
- PMID:19225150
- PMID:19258318
- PMID:19287211
- PMID:19377305
- PMID:19597335
- PMID:19805182
- PMID:20383061
- PMID:21712380
- PMID:21855797
- PMID:22024743
- PMID:22885670
- PMID:23509291
- PMID:24290141
- PMID:25737544
- PMID:26213203
- PMID:26299944
- PMID:26801615
- PMID:27404361
- PMID:27973551
- PMID:29540529
- PMID:31352862
- PMID:32320309
- PMID:32516310
- PMID:32543267
- PMID:33536246
- PMID:33682133
- PMID:34369648
- PMID:34869056
- PMID:35238874
- PMID:36148140
- PMID:36574691
- PMID:37295326
- PMID:38233718
- PMID:39414370
- PMID:40552710
- PMID:bio_10.1101_2024.08.28.609967
- PMID:bio_10.1101_2025.06.27.661946
- PMID:bio_10.1101_2025.11.07.687251
