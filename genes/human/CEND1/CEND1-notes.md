# Human CEND1 (BM88)

The release-19 PANTHER tree places the human and mouse proteins in SF1. Human cerebellar neurons express BM88. The differentiation experiments used vertebrate neural progenitors, and the three cerebellar PAINT terms trace back to a mouse knockout. It alters granule-cell precursor proliferation, delays radial migration and impairs Purkinje differentiation. These outcomes support specific developmental roles alongside the broader transition out of proliferation. The human GOA file has 12 rows, including four separate protein-binding interactions. [Human expression](https://pubmed.ncbi.nlm.nih.gov/11311134/) · [Neural precursor perturbations](https://pubmed.ncbi.nlm.nih.gov/17971443/) · [Mouse cerebellar phenotype](https://pubmed.ncbi.nlm.nih.gov/20153830/)

Figure 6B shows punctate staining of human BM88 expressed in COS7 cells. The authors interpret the pattern as consistent with mitochondrial and vesicular localization. Figure 6 used a BM88 antibody without an independent organelle marker. In rat neuronal tissue immunoelectron microscopy localized the reaction product to organelle limiting membranes. Human BM88 also has a predicted C-terminal membrane anchor. These are separate lines of evidence for an inferred mitochondrial outer membrane location. [Human study, Figure 6](https://doi.org/10.1042/bj3550715) · [Rat ultrastructure](https://pubmed.ncbi.nlm.nih.gov/7616611/) · [Mitochondrial fission and presynaptic localization in mouse](https://pubmed.ncbi.nlm.nih.gov/35732922/)

QuickGO exact GO:0005741 queries returned zero rows for human Q8N111, mouse Q9JKC6 and rat Q5FVI4. The proposed outer membrane location follows from the localization experiments and protein topology. The human colocalizes_with mitochondrion assertion is retained. The GO-CAM index contains no Q8N111 activity.

The Ahi1–Cend1 module records mouse experiments. Cend1 abundance falls in Ahi1-deficient hypothalamus, and restoring Cend1 rescues a neurite-extension defect. The human Swiss-Prot record marks AHI1 binding by similarity. A separate preprint (PMID:41446228) reports a mitochondrial membrane-junction complex linking glucose phosphorylation to ATP transport. The study uses mouse tissues and reconstitution in transfected cells; it does not establish that human CEND1 itself transports ATP or phosphorylates glucose. [Mouse neuronal outgrowth](https://pubmed.ncbi.nlm.nih.gov/23658157/) · [Membrane-junction preprint](https://pubmed.ncbi.nlm.nih.gov/41446228/)

Manual research covered CEND1/BM88, neuronal differentiation, radial migration, organelle membranes, AHI1, DRP1 and mitochondrial membrane junctions. The human cloning/localization report and the donor knockout and perturbation studies were read separately. The biochemical step connecting CEND1 to neuronal cell-cycle exit remains unknown.
The same exact-term QuickGO query returned 236,927 GO:0005741 annotations without a protein filter, confirming the zero results depend on the selected proteins.

The Falcon provider was unavailable for this session. The manual literature review above supplies the evidence used for the assessments.

## Outer-membrane comparators

Three human proteins with C-terminal membrane anchors have experimental located_in annotations to GO:0005741: FIS1 (Q9Y3D6, IDA, PMID:14996942), MFF (Q9GZY8, IDA, PMID:21149567) and SYNJ2BP (P57105, IDA, PMID:32973005). Exact QuickGO rows and reviewed UniProt topology records checked on 2026-12-23. These proteins provide precedents for the location and relation. The evidence for CEND1 itself comes from the localization and topology experiments.

GO:0005741 is part of mitochondrion (GO:0005739). Human CEND1 already has colocalizes_with rows for the organelle; the proposed located_in row specifies the membrane.

## CEND1 in transfected cells and human tissue

Gaitanou et al., *Biochemical Journal* 355 (2001), 715–724. PMID:11311134, PMC1221787. The following observations were checked against the publisher’s PDF.

## Human BM88 expressed in COS7 cells

Figure 6 pairs phase contrast (A) and anti-BM88 fluorescence (B) for the human construct. Panels C–F show the mouse and porcine constructs. The authors describe the pattern across the three constructs in the results on pp. 719–720. The following excerpt starts at the beginning of their sentence.

> A punctate staining was obtained for the recombinant proteins in accordance with the mitochondrial and vesicular localization of the native BM88 protein

The authors refer here to earlier observations of BM88 in nerve cells. Figure 6B shows puncta. Its single antibody stain does not distinguish an outer membrane or identify a vesicle class. [Figure 6 and accompanying results](https://portlandpress.com/biochemj/article-pdf/355/3/715/707047/bj3550715.pdf#page=5)

## Native adult human cerebellum

On p. 720, the authors describe the staining in sections of adult human cerebellum. Panels A and B show BM88 staining in the Purkinje and granule cell layers. Panel C shows the neurofilament comparison. These are tissue-expression observations. The developmental perturbation in the review comes from a separate mouse knockout study. [Figure 8 and accompanying results](https://portlandpress.com/biochemj/article-pdf/355/3/715/707047/bj3550715.pdf#page=6)

## Release-19 subfamily check

PANTHER 19.0 assigns chimpanzee A0A2I3SVY2 (AN6, PTN005101221) and gorilla G3R5C0 (AN7, PTN002863320) to PTHR36683:SF2. Read the named leaves and subfamily assignments from PantherRelease.tree("PTHR36683"). Both descend from PTN005101220 below duplication PTN005101219. The two Sauria leaves descend from PTN002195689 in SF1: chicken A0A8V0ZU72 and green anole G1KQW1. The mouse seed tests Cend1 function. The chicken developmental studies establish the presence of the relevant cell populations and migration program in an avian descendant; they did not perturb CEND1.

## Fission and mitochondrial topology

Exact human GO:0090258 annotations include MFI (Q8NCR3, ISS), PINK1 (Q9BXM7, IMP) and MAPT (P10636, IMP). Exact queries for Q8N111, Q9JKC6 and Q5FVI4 returned zero. MFI is a mechanistic comparator: it restricts fission by limiting Drp1 recruitment through MFF. The CEND1 study instead found accelerated Drp1 turnover. GO:0090258 is the negative child of GO:0090140. A fresh Q8N111 search in the production GO-CAM index returned no activity.

In PMID:35732922, Cend1 loss in mice increased Drp1 and fragmentation. Expressing Cend1 in 5xFAD hippocampus reduced Drp1. In transfected HEK293T cells CEND1 accelerated Drp1 turnover, and MG-132 blocked this effect. The study also found that CDK5/p25 phosphorylation promoted degradation of CEND1 itself. These distinct steps support a regulatory role for the mouse protein and a qualified inference for its human ortholog. Figure 2F used intact mitochondria, trypsin and detergent controls, with MFN2 and COX IV as membrane markers. There was no ER purity control in that panel. Rat tissue ultrastructure and endogenous brown-adipocyte imaging/protease accessibility independently support an outer-membrane pool alongside ER-localized protein.
