# DCN literature notes

## Cartilage compression, 2026-12-30

Decorin strengthens adhesion between aggrecan molecules and between aggrecan and type II collagen. In mouse cartilage, decorin loss reduced aggrecan content and the micromodulus of the pericellular matrix. The two experiments connect a molecular interaction to a local mechanical phenotype. [source: PMID:31550133 "At the molecular level, we demonstrated that decorin significantly increases the adhesion between aggrecan and aggrecan molecules and between aggrecan molecules and collagen II fibrils."] and [source: PMID:33246102 "As a result, decorin-null pericellular matrix showed a significant reduction in micromodulus, which became progressively more pronounced with maturation."]

Bovine decorin increased the indentation modulus of glycosaminoglycan-depleted wild-type mouse cartilage. The authors detected no increase in untreated wild-type cartilage or in decorin-null explants. A different knockout study found increased local stiffness accompanied by increased glycosaminoglycan sulfation. These results support a secondary contribution to compression resistance that depends on the matrix and how it is measured. The human proteomic records establish where decorin was detected and leave its mechanical contribution in those tissues open. [source: PMID:42263900 "Notably, infiltration of decorin significantly increased the modulus of GAG-depleted cartilage to 0.25 ± 0.07 MPa (p < 0.05, n = 8)."] and [source: PMID:27377816 "AFM analysis revealed a strikingly higher compressive stiffness in Dcn-/- than in WT cartilage."]

GO:0030020 describes resistance to longitudinal stress. The cartilage experiment measured indentation. Decorin-null mice had fragile skin with reduced tensile strength. [source: PMID:9024701 "We report that mice harboring a targeted disruption of the decorin gene are viable but have fragile skin with markedly reduced tensile strength."] Conditional loss of decorin in mature mouse patellar tendon delayed fiber realignment and preserved maximum stress. [source: PMID:35171523 "In the midsubstance and insertion, I-Dcn−/− realignment was delayed, while I-Bgn−/− realignment occurred over a larger range of strains (Fig. 6A)."] [source: PMID:35171523 "Quasistatic mechanics analysis revealed decreased maximum stress in the I-Bgn−/− group vs WT, while no changes were seen in I-Dcn−/− (Fig. 3A)."] These tissue measurements support a role in collagen fibril organization and leave open whether decorin itself bears longitudinal load.

## QuickGO tissue extensions, 2026-12-30

Exact-term queries for human decorin (UniProtKB:P07585) returned seven compression-resistance records and seven extracellular-matrix records. Each row below gives the returned tissue IDs in source order. Separate lines in a cell correspond to separate annotation records. AND joins fillers in one group and OR separates alternative groups on one record. [Compression-resistance query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AP07585&goId=GO%3A0030021&goUsage=exact&limit=100) and [extracellular-matrix query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AP07585&goId=GO%3A0031012&goUsage=exact&limit=100)

| Source | GO:0030021 (`occurs_in`) | GO:0031012 (`part_of`) |
| --- | --- | --- |
| PMID:28327460 | `CL:0002540` | `CL:0002540` |
| PMID:28675934 | `UBERON:0003688` OR `UBERON:0001911` | `UBERON:0003688` OR `UBERON:0001911` |
| PMID:20551380 | `UBERON:0001496` | `UBERON:0001496` |
| PMID:25037231 | `UBERON:0001155`<br>`UBERON:0002107` | `UBERON:0001155`<br>`UBERON:0002107` |
| PMID:27559042 | `UBERON:0006618` AND `UBERON:0002302` | `UBERON:0006618` AND `UBERON:0002302` |
| GO_REF:0000024 (function), PMID:22261194 (location) | `UBERON:0002084` | `UBERON:0002084` |

For PMID:28675934, each review entry stores omentum as the first source group and names mammary gland as the alternative in its summary. The ventricular ISS record has one group, `occurs_in(UBERON:0002084)` (heart left ventricle), with pig decorin `UniProtKB:Q9XSD9` in WITH/FROM. The BHF-UCL queries on the compression rows ask a common question: what supports the activity in the stated tissue beyond detection of decorin? The record and filler identify the tissue assignment under review.

## Mechanobiology Batch E pass - 2026-11-29

DCN fits Batch E as an extracellular-matrix mechanics modifier, not as a direct
sensor of stretch, shear, membrane tension, or substrate stiffness. Its direct
mechanism is binding to collagen fibrils through the decorin core protein,
thereby constraining lateral fibril fusion, fibril diameter, and fibril spacing
in load-bearing matrices.

The Dcn knockout skin and tendon phenotype ties that molecular role to tissue
mechanics: the primary mouse knockout paper reports [source: PMID:9024701 "Decorin is a member of the expanding group of widely distributed small leucine-rich proteoglycans that are expected to play important functions in tissue assembly."] (ABSTRACT) The same abstract reports [source: PMID:9024701 "mice harboring a targeted disruption of the decorin gene are viable but have fragile skin with markedly reduced tensile strength."] (ABSTRACT) Ultrastructurally, loss of
decorin caused coarse, irregular collagen fibrils, and the authors concluded
[source: PMID:9024701 "The data indicate uncontrolled lateral fusion of collagen fibrils in the decorindeficient mice and provide an explanation for the reduced tensile strength of the skin."] (ABSTRACT)

That evidence supports the existing `GO:0030199` collagen fibril organization
proposal and the collagen-binding core. It does not support adding `response to
mechanical stimulus`, because the paper tests the mechanical consequence of a
changed matrix architecture rather than DCN detecting a mechanical input and
initiating a sensory response.

DCN also fits the TGF-beta / SMAD fibrotic-remodeling axis in the project plan by
binding TGF-beta isoforms in the extracellular matrix. The human-core-protein
binding paper reports [source: PMID:8093006 "The proteoglycan core proteins, expressed from human cDNAs as fusion proteins with Escherichia coli maltose-binding protein, each bound TGF-beta 1."] (ABSTRACT) Its abstract also places that
biochemistry upstream of receptor competition and ECM sequestration: [source: PMID:8093006 "They may regulate TGF-beta activities by sequestering TGF-beta into extracellular matrix."] (ABSTRACT) That supports the existing TGF-beta binding and negative
regulation rows, again as matrix growth-factor buffering rather than as a primary
mechanical sensor.

The local Batch E chain is altered DCN abundance or loss -> altered collagen
fibril architecture and TGF-beta availability in the ECM -> changed matrix
tensile properties plus fibrotic signaling tone -> tissue fragility or
fibrosis-linked remodeling phenotypes.

## Fibril architecture and loading in mature tendon

Beach et al. induced knockdown after tendon maturation. At 30 days, median fibril diameter in mouse patellar tendon was 108.4 nm after Dcn knockdown and 99.4 nm in wild type [source: PMID:35171523 "Median collagen fibril diameter was increased in I-Dcn−/− and I-Bgn−/− versus WT (108.4 nm, 106.0 nm, and 99.4 nm, respectively)."]. Fibril density fell [source: PMID:35171523 "Collagen fibril density was also decreased in I-Dcn−/− and I-Bgn−/− compared to WT (Fig. 8D)."]. Collagen fibers at the midsubstance and insertion realigned later during loading [source: PMID:35171523 "In the midsubstance and insertion, I-Dcn−/− realignment was delayed, while I-Bgn−/− realignment occurred over a larger range of strains (Fig. 6A)."].

Compared with wild type, Dcn knockdown produced no detectable difference in maximum stress, insertion or midsubstance modulus, dynamic modulus, or stress relaxation. Figures 3–5 distinguish these bulk measurements from the delayed realignment. Only Bgn knockdown reduced maximum stress [source: PMID:35171523 "Quasistatic mechanics analysis revealed decreased maximum stress in the I-Bgn−/− group vs WT, while no changes were seen in I-Dcn−/− (Fig. 3A)."] and insertion modulus [source: PMID:35171523 "Insertion modulus showed a decrease in I-Bgn−/− compared to WT and I-Dcn−/− (Fig. 3B), while there were no differences between any groups in the midsubstance modulus (Fig. 3C)."]. Dynamic modulus was unchanged after Dcn knockdown [source: PMID:35171523 "No changes to dynamic modulus were found in the absence of decorin, and no changes in phase shift were found between groups at any strain (not shown)."]. These findings establish a role in mature tendon fibril organization. The authors caution that protein deposited before knockdown could remain [source: PMID:35171523 "Our use of an inducible knockout model combined with the 30-day timeline does not ensure total knockout and clearance of the decorin and biglycan proteins."].
