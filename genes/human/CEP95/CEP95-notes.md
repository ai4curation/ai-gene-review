# Human CEP95 (CCDC45, CEP45)

## Localization in human cells

The early study profiled interphase human centrosomes. Its abstract describes the preparation without naming CEP95. The later study identifies CCDC45 in Table 1, with a PCP-SILAC score of 3.9. GFP signal was weak. Antibody staining marked two centrosomal dots and the spindle poles. The study used U-2 OS cells for antibody confirmation and stable tagged constructs.

[PMID:14654843] “We performed a mass-spectrometry-based proteomic analysis of human centrosomes in the interphase of the cell cycle by quantitatively profiling hundreds of proteins across several centrifugation fractions.”

[PMID:21399614] “CCDC45 CEP45 3.9 × × 54 GFP: weak HPA: centrosomal (two dots), spindle poles”

[PMID:21399614] “MS-candidate proteins were also confirmed by immunofluorescence microscopy in U-2 OS cells using HPA antibodies.”

[PMID:21399614] “U-2 OS cells were cultured, transfected with the DNA constructs using calcium phosphate precipitates, and grown in selection medium containing G418 (1600 μg/ml) to establish cell lines stably expressing EGFP-tagged proteins.”

[PMID:21399614] “Sequence analysis of the identified candidates revealed proteins with predicted coiled-coil domains, including the validated proteins CCDC21, CCDC45, and CCDC46.”

The current HPA Approved call for centriolar satellites and cytosol rests on HPA061371. Rh30 staining distinguishes a satellite pattern, while SH-SY5Y and U2OS mainly show cytosol with the same reagent. The paper resolves centrosomes and spindle poles. Neither atlas location has independent support here. See [the HPA record and mappings](CEP95-source-observations.md).

## The 14-3-3 interaction

The human MAPK-network screen found both YWHAG and YWHAE as CEP95 partners. The corresponding IntAct records are EBI-3453617 and EBI-3453044. In OVCAR-3 cells, pan-14-3-3 immunoprecipitation recovered CEP95, and Table 3 lists enrichment under combined treatment and a previously reported penultimate phosphorylation site, S820. This does not measure CEP95 peptide affinity or establish the binding site by mutagenesis.

[PMID:20936779] “Here we applied a systematic experimental and computational approach to map 2,269 interactions between human MAPK-related proteins and other cellular machinery and to assemble these data into functional modules.”

[PMID:37130519] “We further investigated the effect of combined treatments on the 14-3-3 interactome in OVCAR-3 cells.”

[PMID:37130519] “Co-immunoprecipitation was conducted for each treatment with a pan-14-3-3 antibody immobilized on magnetic beads.”

[PMID:37130519] “Centrosomal protein of 95 kDa CEP95 807RLQLASFQYSKSPSL821 S820 yes yes 0.58”

Repeated 14-3-3 associations support a specific binding function. The other binary or co-complex pairs remain identifiable by their publication, partner and assay in [the IntAct records](CEP95-source-observations.md). The [31 reference C termini](CEP95-bioinformatics/RESULTS.md) show which sequences share the human terminal motif.

## Tumor expression

CCDC45 expression and survival were correlated in hepatocellular carcinoma. This is evidence for a biomarker association and does not establish a role in proliferation or immune-cell recruitment.

[PMID:36618966] “The expression of CCDC45 was elevated in HCC tissues compared to adjacent liver tissues, and overexpression of CCDC45 was significantly correlated with tumor stage.”

[PMID:36618966] “Furthermore, HCC patients with CCDC45 overexpression had a shorter overall survival (OS).”

## Follow-up on the localization screen and splice variant

The difopein imaging screen contains 184 entries including controls. None lists CEP95 under its symbol, CCDC45, CEP45 or Q96GE4. The BioID2 dataset has a CEP95 entry. Whether the authors describe an additional localization assay in the main figures remains open. [PMID:36931259, supplementary workbook] “TAB: Imaging screens Difopein-DsRed imaging screen and Difopein-msfGFP validation screen (related to figures 4, S4)”

Joint Tra2 depletion reduces inclusion of a 106-nt CEP95 exon in MDA-MB-231 cells. [PMID:25208576, Figure 2] “Clusters of Tra2β iCLIP tags mapped to alternative exons in the ATRX, GLYR1 and CEP95 genes (Fig. 2a). Single depletion of either Tra2α or Tra2β had only a small effect on the endogenous splicing pattern of these three exons, but joint depletion of both Tra2α and Tra2β substantially decreased their splicing inclusion (Fig. 2b).” Supplementary Data 2 gives the exon coordinate and gene: “chr17:62512841-62512946 CEP95”.

In the hg19 RefSeq models the longer transcript includes this exon. The shorter transcript skips it and has a downstream CDS start, matching the N-terminal deletion in Q96GE4-2 (UniProt feature VSP_056356). This links the RNA event to the annotated isoform models. The splicing assay did not resolve protein localization or 14-3-3 binding by isoform. See the [RefSeq coordinate comparison](CEP95-source-observations.md).
