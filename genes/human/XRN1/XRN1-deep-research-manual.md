# XRN1 manual GO-focused research

Automated deep-research providers `falcon` and `perplexity-lite` were unavailable on 2026-11-29, so this note records the manual synthesis used for the review.

## Core molecular role

XRN1 is the conserved cytoplasmic 5'-3' exoribonuclease for RNAs bearing a 5' monophosphate. UniProt summarizes it as the "Major 5'-3' exoribonuclease involved in mRNA decay" and cites direct human histone-mRNA decay evidence plus a 2021 m6A nucleoside catabolism paper. The PTHR12341 PAINT root has one 5'-3' RNA exonuclease IBD row with human XRN1 and XRN2 among its seeds and no IRD/IKR losses on the human XRN1 branch.

XRN1's core process in human cells is cytoplasmic 5'-3' decay of nuclear-transcribed mRNAs after decapping. Chang et al. 2014 show that EDC4 is a scaffold that provides simultaneous binding sites for DCP1, DCP2, and XRN1, coupling DCP2 activation to hand-off of decapped mRNA to XRN1 [PMID:24510189]. XRN1 is therefore downstream of deadenylation and decapping rather than itself the decapping enzyme.

Histone mRNAs are a direct XRN1 substrate class: Mullen and Marzluff 2008 showed that replication-dependent histone mRNAs are oligouridylated and then degraded from both 5' and 3' ends, with RNAi of 5'-3' decay factors contributing to stabilization of degradation intermediates [PMID:18172165].

Fu and Collins 2016 showed that mutant or dyskerin/PARN-deficient human telomerase RNA can be degraded by a cytoplasmic decapping and XRN1 pathway; XRN1 knockdown partially rescued hTR levels in dyskerin-deficient cells and XRN1 is a direct telomerase RNA decay factor in that stress-quality-control context [PMID:26950371].

Slomovic et al. 2010 assayed cytoplasmic polyadenylation-coupled RNA decay intermediates after RNAi of XRN1, the exosome, and DIS3L2. The accessible cache is abstract-only and establishes cytoplasmic human RNA degradation but not the rRNA-specific figure details, so GO rows that rely on this paper should not over-interpret beyond the visible text [PMID:20368444].

## Localization

XRN1 is a cytoplasmic protein and is also recruited to P-bodies/decapping assemblies. UniProt's curated subcellular-location text cites cytoplasm with primary publications, and the HPA GO_REF:0000052 rows call cytosol and plasma membrane. ComplexPortal and PMID:33059440 support XRN1 in the RNA decapping complex/P-bodies through the EDC4-DCP2-NBDY decapping machinery.

The PAINT IBD for `GO:0005634` nucleus is on the PTHR12341 root and is supported by a mixture of XRN2-like nuclear family members and XRN1 seeds from non-mammalian organisms. Human XRN1's curated and direct human localization evidence is cytoplasmic, so root-level nuclear propagation is likely too broad for the human XRN1 branch.

## Peripheral rows

Several XRN1 `GO:0005515` IPI rows are receipts for ARE-mediated decay factors, P-body/decapping adaptors, NMD factors, or high-throughput interactors. The informative mechanism is cytoplasmic RNA 5'-3' exonuclease activity within mRNA decay; no current GO molecular-function term captures the EDC4-mediated hand-off better than the process/complex rows, so most bare protein-binding rows should be removed under the protein-binding policy.

Ensembl Compara transfers from rat Xrn1 add dendrite, neuronal cell body, testosterone, cycloheximide, puromycin, and translational-repression annotations. These are phenotypes or rat-neuron locations rather than the core human catalytic function and should be kept only where direct human evidence supports them.
