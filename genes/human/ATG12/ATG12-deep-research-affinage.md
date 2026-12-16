---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG12
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O94817
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 36
citation_count: 36
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG12 (human)

## Current model (mechanistic narrative)

ATG12 is a ubiquitin-like modifier central to autophagosome biogenesis that acts primarily through covalent conjugation to ATG5 and, in a distinct reaction, to ATG3 [PMID:20723759, PMID:16963840]. The C-terminal ubiquitin-fold region of ATG12 is necessary and sufficient for ATG5 conjugation and autophagy, with conjugation occurring on a specific ATG5 lysine via the E1 enzyme ATG7, the E2 enzyme ATG10, and ATP, and stimulated in vitro by RNA [PMID:16874032, PMID:16963840, PMID:12482611]. The resulting ATG12~ATG5 conjugate is the catalytic core of an E3-like enzyme: structural and biochemical work shows ATG12 docks onto ATG5 through a continuous conserved surface patch and presents a dedicated hydrophobic pocket (the AIM12 surface, structurally equivalent to the LC3 LIR pocket) that recruits the E2 enzyme ATG3, reorienting ATG3's catalytic cysteine toward a catalytic threonine to stimulate ATG8/LC3-PE lipidation [PMID:17986448, PMID:23202584, PMID:23503366, PMID:24191030, PMID:34193767]. The conjugate associates with ATG16L1 to form a multimeric ATG12-ATG5-ATG16L1 complex that targets the autophagic isolation membrane and elongates it into a complete autophagosome [PMID:11897782, PMID:12665549, PMID:12672448]; ATG16L1 stabilizes ATG5 against proteasomal degradation and is recruited to PtdIns(3)P-rich membranes by the effector WIPI2b [PMID:31636955, PMID:24954904]. On membranes the ternary complex accelerates LC3/GABARAP lipidation and tethers vesicles while suppressing inter-vesicular fusion, acting as a rigid scaffold [PMID:36729310, PMID:23321721]. Beyond canonical autophagy, ATG12 has conjugation-independent and alternative-conjugation roles: free ATG12 directly binds and inactivates the prosurvival proteins BCL-2 and MCL-1 via a BH3-like motif to promote mitochondrial apoptosis [PMID:22152474]; the ATG12~ATG3 conjugate maintains mitochondrial homeostasis and, through interaction with the ESCRT protein Alix, governs basal autophagic flux and late-endosome function [PMID:20723759, PMID:25686249]; the ATG12-ATG5 conjugate suppresses innate antiviral type I IFN signaling by binding the CARD domains of RIG-I and MAVS [PMID:17709747]; and an ATG16L1-independent, TECPR1-containing complex drives unconventional LC3 lipidation and repair at damaged lysosomes [PMID:22342342, PMID:37381828].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0031386 protein tag activity, GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0031410 cytoplasmic vesicle, GO:0005764 lysosome, GO:0005768 endosome, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-5357801 Programmed Cell Death, R-HSA-168256 Immune System, R-HSA-5653656 Vesicle-mediated transport
- **partners:** ATG5, ATG3, ATG16L1, ATG7, ATG10, TECPR1, BCL2, PDCD6IP
- **complexes:** ATG12-ATG5-ATG16L1 complex, ATG12-ATG5-TECPR1 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | The ATG12-ATG5 conjugate, but not unconjugated ATG12 or ATG5, acts as an E3-like enzyme that promotes ATG8-PE (phosphatidylethanolamine) conjugation by stimulating the E2 activity of ATG3; the conjugate interacts with both ATG3 and PE-containing liposomes to facilitate protein-lipid conjugation. | PMID:17986448 | The Journal of biological chemistry |
| 2002 | High | The ATG12-ATG5 conjugate associates with ATG16 (Apg16) to form an ~350 kDa multimeric complex through ATG16 homo-oligomerization; this complex formation is required for autophagy in yeast. | PMID:11897782 | The Journal of biological chemistry |
| 2003 | High | The mouse ATG12-ATG5 conjugate forms an ~800 kDa complex with ATG16L1, a novel WD-repeat protein; ATG16L1 interacts with ATG5 (not requiring ATG12), self-oligomerizes independent of its WD-repeat domain, and the complex localizes to the autophagic isolation membrane during autophagosome formation. Membrane targeting of ATG16L1 requires ATG5 but not ATG12. | PMID:12665549 | Journal of cell science |
| 2012 | High | Crystal structure of the human ATG12~ATG5 conjugate bound to the N-terminal region of ATG16L1 shows ATG12 docking onto ATG5 via conserved residues forming a continuous surface patch; ATG12 provides a distinct surface for high-affinity binding of the E2 enzyme ATG3, and mutagenesis of the ATG12-ATG5 interface and continuous patch impairs E3 activity. | PMID:23202584 | Nature structural & molecular biology |
| 2012 | High | Crystal structure of the yeast ATG12-ATG5 conjugate shows ATG12 fixes its position on ATG5 via isopeptide linkage plus hydrophobic/hydrophilic interactions without inducing conformational change in ATG5; ATG12 functions as a binding module for ATG3 to facilitate ATG8 lipidation. | PMID:23238393 | EMBO reports |
| 2013 | High | The ATG12-ATG5 conjugate enhances ATG3 E2 activity by rearranging ATG3's catalytic cysteine residue toward a catalytic threonine (unusual for E2 enzymes), thereby stimulating ATG8-PE conjugation; ATG12-ATG5 acts as a new type of E3 by inducing this reorientation. | PMID:23503366 | Nature structural & molecular biology |
| 2013 | High | ATG12 recruits the E2 enzyme ATG3 through a specific surface on ATG12 exclusive to this protein; crystal structure of human ATG12 bound to a 13-residue ATG3 fragment (forming a short β-strand then α-helix) identifies four critical ATG3 residues; the ATG12 binding pocket corresponds structurally to the LC3-interacting region (LIR) pocket of LC3. | PMID:24191030 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | ATG12 is covalently conjugated to ATG3 (the E2-like enzyme for LC3 lipidation) on a single lysine; this conjugation requires ATG7 as E1 and ATG3 autocatalytic activity as E2. The ATG12-ATG3 complex does not affect starvation-induced autophagy but is required for mitochondrial homeostasis, and loss of ATG12-ATG3 expands mitochondrial mass and inhibits mitochondria-dependent cell death. | PMID:20723759 | Cell |
| 2015 | High | The ATG12-ATG3 conjugate interacts with the ESCRT-associated protein Alix (PDCD6IP) and controls Alix-dependent processes including late endosome distribution, exosome biogenesis, and viral budding; ATG12-ATG3 and Alix are both required for efficient basal (but not starvation-induced) autophagic flux; cells lacking ATG12-ATG3 accumulate perinuclear late endosomes and have impaired endolysosomal trafficking. | PMID:25686249 | Nature cell biology |
| 2011 | High | Free (unconjugated) ATG12 directly binds and inactivates prosurvival BCL-2 family members BCL-2 and MCL-1 via a unique BH3-like motif, acting as a positive mediator of mitochondrial apoptosis independently of ATG5 or ATG3 conjugation; knockdown of ATG12 inhibited BAX activation and cytochrome c release. | PMID:22152474 | Molecular cell |
| 2012 | High | TECPR1 binds to the ATG12-ATG5 conjugate and PtdIns(3)P to promote autophagosome-lysosome fusion; TECPR1 and ATG16 form mutually exclusive complexes with ATG12-ATG5; TECPR1 binds PtdIns(3)P only upon association with ATG12-ATG5; TECPR1 recruits ATG5 to autolysosome membranes and its loss blocks autophagic degradation. | PMID:22342342 | Molecular cell |
| 2002 | Medium | Mouse ATG10 is the E2-like enzyme for ATG12 conjugation to ATG5; ATG10 mediates the conjugation reaction between mouse ATG12 and ATG5, and interacts with ATG12 in vivo in HeLa cells. | PMID:12482611 | FEBS letters |
| 2012 | High | ATG10 directly recognizes ATG5 (particularly its C-terminal ubiquitin-like domain) through characteristic accessory β-strands; Tyr56 and Asn114 of ATG10 orient the ATG5 lysine for the conjugation reaction; this E2-substrate recognition enables ATG12-ATG5 conjugation without a specific E3 enzyme. | PMID:22682742 | Structure |
| 2005 | High | The C-terminal ubiquitin-fold region of ATG12 is necessary and sufficient for both ATG5 conjugation and autophagy; Y149 is required for conjugation by ATG10, while F154 (hydrophobic residue) is required for ATG8-PE conjugation and autophagosome formation without affecting ATG12-ATG5 conjugate formation; F154 is critical for assembly of the functional ATG12-ATG5·ATG16 complex. | PMID:16874032 | Autophagy |
| 2005 | Medium | The ATG12 conjugation system exists in Arabidopsis and is essential for plant autophagy; the crystal structure of Arabidopsis ATG12 reveals a ubiquitin fold with two types of hydrophobic surface patches—one shared with ATG8 orthologs (proposed for conjugation/ATG7 interaction) and one unique to ATG12 orthologs (proposed for ATG12-specific functions). | PMID:16874047 | Autophagy |
| 2007 | High | The ATG5-ATG12 conjugate negatively regulates innate antiviral type I IFN production by directly associating with RIG-I and IPS-1 (MAVS) through their CARD domains; overexpression of ATG5 or ATG12 (forming the conjugate) suppressed immunostimulatory RNA-mediated IFN-β signaling. | PMID:17709747 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | High | ATG5 directly binds membranes and this binding is negatively regulated by ATG12 conjugation but activated by ATG16; membrane binding by the ATG12-ATG5-ATG16 complex is required for efficient ATG8 lipidation; the complex also tethers vesicles in an ATG8-independent manner; in yeast, ATG5 membrane binding is not required for PAS recruitment but is essential for efficient autophagy prior to ATG8 lipidation. | PMID:23321721 | Autophagy |
| 2007 | High | Mammalian ATG12-ATG5 conjugation can be reconstituted in vitro using purified recombinant proteins; ATG7 (E1), ATG10 (E2), and ATP are essential for the reaction; mutation of the specific ATG5 lysine abrogates conjugation; RNA (ribosomal RNA component) potently stimulates ATG12-ATG5 conjugation in vitro. | PMID:16963840 | Autophagy |
| 2014 | High | WIPI2b directly binds ATG16L1 and functions as a PtdIns(3)P effector upstream of ATG16L1, recruiting the ATG12-5-16L1 complex to autophagosome formation sites; WIPI2b recruitment is required for LC3 conjugation, starvation-induced autophagy, and autophagic clearance of Salmonella. | PMID:24954904 | Molecular cell |
| 2014 | Medium | Free ATG12 (unconjugated) is highly unstable and rapidly degraded by the proteasome via direct ubiquitination; in contrast, the ATG12-ATG5 conjugate is stable; accumulation of free ATG12 upon proteasome inhibition contributes to proteasome inhibitor-mediated apoptosis. | PMID:25629932 | Autophagy |
| 2019 | Medium | ATG16L1 protects free ATG5 from ubiquitin-proteasomal degradation by binding to it, thereby promoting ATG12-ATG5 conjugation over ubiquitination; the resulting ATG12-ATG5 conjugate displays enhanced affinity for ATG16L1, fully stabilizing the ATG12-ATG5-ATG16L1 complex; ATG16L2 acts as a dominant-negative by competing with ATG16L1 for ATG5 binding, enabling ATG12-ATG5 formation but blocking ATG16L1 incorporation and autophagy. | PMID:31636955 | Cell discovery |
| 2019 | High | In apicomplexan parasites (Plasmodium, Toxoplasma) and some yeasts lacking ATG10 and the C-terminal glycine of ATG12, ATG12 forms a non-covalent complex with ATG5 instead of the canonical covalent isopeptide bond; this non-covalent ATG12-ATG5 complex retains the ability to facilitate ATG8-PE conjugation, demonstrating that covalent conjugation can evolve to non-covalent interaction. | PMID:30911187 | Nature structural & molecular biology |
| 2023 | High | Upon lysosomal membrane damage, TECPR1 forms an alternative E3-like complex with ATG12-ATG5 (independent of ATG16L1) to regulate unconventional LC3 lipidation at damaged lysosomes; TECPR1 is recruited to damaged membranes via its N-terminal dysferlin domain interacting with sphingomyelin; this complex promotes lysosomal repair upstream of galectin and lysophagy. | PMID:37381828 | EMBO reports |
| 2003 | Medium | The ATG12-ATG5 conjugate localizes to elongating autophagic isolation membranes; ATG12 conjugation to ATG5 is required for elongation of the isolation membrane to form a complete autophagosome in mammalian cells. | PMID:12672448 | The international journal of biochemistry & cell biology |
| 2012 | High | The ATG5-ATG12/ATG16L1 complex is required for IFNγ-mediated antiviral defense against murine norovirus, acting through a non-degradative, non-autophagic mechanism; IFNγ via ATG5-ATG12/ATG16L1 inhibits formation of the membranous viral replication complex where ATG16L1 localizes; this function does not require ATG8 processing by ATG4B or lysosomal fusion. | PMID:22520467 | Cell host & microbe |
| 2015 | Medium | ATG12 has distinct functions from ATG5 in POMC neurons: mice lacking ATG12 (but not ATG5) in POMC neurons exhibit accelerated weight gain, adiposity, glucose intolerance, hyperphagia, and reduced leptin sensitivity on high-fat diet; both deletions render neurons autophagy-deficient, indicating ATG12 has non-autophagic functions in POMC neurons. | PMID:25585051 | Autophagy |
| 2019 | Medium | ATG12 deficiency in cancer cells causes oncotic cell death associated with diminished mitochondrial biogenesis, reduced β-oxidation, glycolysis, and TCA cycle activity; ATG12 is partially localized to mitochondria in normal cells; loss of ATG12 reduces mitochondrial DNA content and multiple mitochondria-localizing proteins. | PMID:31844253 | Cell death and differentiation |
| 2011 | Medium | Vaccinia virus infection induces direct conjugation of ATG12 to ATG3 (not the canonical ATG5), resulting in massive ATG5/ATG7-independent LC3 lipidation but complete absence of autophagosome formation and autophagic flux; ATG3 is required for vaccinia-induced LC3 lipidation, but neither ATG3 nor LC3 lipidation is required for viral membrane biogenesis or replication. | PMID:22024753 | Autophagy |
| 2014 | Medium | Caveolin-1 (Cav-1) physically interacts with ATG5, ATG12, and the ATG12-ATG5 active complex in lung epithelial cells; Cav-1 competitively suppresses ATG12-ATG5 complex formation and autophagy; mutation of the Cav-1 binding motif on ATG12 disrupts interaction and augments autophagy. | PMID:24727585 | American journal of physiology. Lung cellular and molecular physiology |
| 2017 | Medium | FGFR3 directly interacts with the ATG12-ATG5 conjugate by binding to ATG5 and decreases ATG12-ATG5 conjugate protein levels, thereby inhibiting autophagic activity in chondrocytes; this mechanism contributes to achondroplasia pathogenesis. | PMID:26491898 | Autophagy |
| 2017 | Medium | RAS reduces ATG12 protein levels in colon cancer cells by accelerating its proteasomal degradation via the MEK-ERK1/2 kinase pathway; ATG12 loss promotes survival of oncogenic RAS-carrying malignant cells; the ability of ATG12 to kill these cells does not require covalent binding to ATG5 or other proteins. | PMID:28933585 | Autophagy |
| 2021 | High | ATG12-ATG5-ATG16L1 (E3-like complex) increases and accelerates LC3/GABARAP lipidation and subsequent vesicle tethering in vitro, but hampers LC3/GABARAP capacity to induce inter-vesicular lipid mixing/fusion, presumably by forming a rigid scaffold on the vesicle surface. | PMID:36729310 | Cellular and molecular life sciences : CMLS |
| 2021 | High | The plant ATG12b recognizes an Asp-Met motif (AIM12) in ATG3 via a hydrophobic pocket and basic residue on ATG12; crystal structure of plant ATG12b-ATG3 binding fragment complex confirms this recognition mode is similar to human ATG12-ATG3, defining a conserved ATG12-interacting motif (AIM12) for E2-E3 interaction. | PMID:34193767 | Biological & pharmaceutical bulletin |
| 2019 | Medium | BIRC5/Survivin physically binds the ATG12-ATG5 conjugate and prevents formation of the ATG12-ATG5-ATG16L1 complex; under serum deprivation, BIRC5 dissociates from ATG12-ATG5 allowing autophagy upregulation; BIRC5 also negatively modulates ATG7 protein stability. | PMID:31612776 | Autophagy |
| 2003 | Medium | The C-terminal 17 amino acids of ATG7 (Apg7) are essential for ATG8 lipidation but not for ATG12 conjugation to ATG5; Apg7ΔC17 still interacts with ATG8, ATG12, and ATG3, and dimerizes normally, indicating these residues play a specific role in ATG8 lipidation distinct from ATG12 conjugation. | PMID:12965207 | FEBS letters |
| 2023 | Medium | A small-molecule inhibitor (compound #189) identified by high-throughput PCA screen selectively disrupts the ATG12-ATG3 protein-protein interaction interface, inhibits autophagosome formation (GFP-LC3 puncta, IC50 ~9.3 μM), selectively kills autophagy-addicted tumor cells, and inhibits IL-1β secretion by macrophages. | PMID:37184247 | Autophagy |

## Citations

- PMID:11897782
- PMID:12482611
- PMID:12665549
- PMID:12672448
- PMID:12965207
- PMID:16874032
- PMID:16874047
- PMID:16963840
- PMID:17709747
- PMID:17986448
- PMID:20723759
- PMID:22024753
- PMID:22152474
- PMID:22342342
- PMID:22520467
- PMID:22682742
- PMID:23202584
- PMID:23238393
- PMID:23321721
- PMID:23503366
- PMID:24191030
- PMID:24727585
- PMID:24954904
- PMID:25585051
- PMID:25629932
- PMID:25686249
- PMID:26491898
- PMID:28933585
- PMID:30911187
- PMID:31612776
- PMID:31636955
- PMID:31844253
- PMID:34193767
- PMID:36729310
- PMID:37184247
- PMID:37381828
