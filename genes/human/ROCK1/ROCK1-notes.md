# ROCK1 notes

Per-provider deep research was attempted with `perplexity`, but the local deep-research client reported that only the unavailable `claude_code` provider was installed. This review therefore uses the fetched UniProt, GOA, Reactome, PAINT and PMID caches as the evidence base.

ROCK1 is the first human ROCK isoform in the PTHR22988 AGC kinase family slice. Manual review should prioritize its core RhoA-regulated serine/threonine kinase activity, contractile actin cytoskeleton outputs, and the many high-throughput protein-binding and localization rows that need to stay distinct by evidence row and WITH/FROM where present.

## Curation summary

The completed review keeps ROCK1's Rho-dependent serine/threonine kinase activity, direct actin/actomyosin/stress-fiber outputs, and experimentally supported Golgi, ruffle, bleb, plasma-membrane and cytoskeletal pools. Generic protein-binding rows were removed unless the row named RHOA and could be refined to small GTPase binding. Reactome cytosol rows and phenotype-specific rows whose cached summaries did not directly support the exact ROCK1 assertion were left `UNDECIDED` rather than promoted from incomplete evidence.

## Matrix stiffness and ROCK1

Htwe et al. compared soft and stiff gelatin methacryloyl hydrogels. On soft matrix, depletion of either isoform reduced αSMA expression. On stiff matrix, single depletion, particularly of ROCK2, increased expression and produced thick fibers. Complete loss of fibers required double depletion. [source: PMID:28225294 "Paradoxically, on stiff matrix, the absence of one isoform (particularly ROCK2) exaggerated αSMA expression and led to thick fiber assembly."] [source: PMID:28225294 "Moreover, complete loss of αSMA fiber assembly was seen only in the absence of both ROCK isoforms, suggesting that both isoforms are implicated in this process."]

In SCC-61 carcinoma cells, Jerrell and Parekh varied gel stiffness and measured two phosphorylation readouts (Figure 3) [source: PMID:26826790 "both pMLC and pLIMK levels increased with matrix rigidity"]. ROCK1 depletion reduced traction on soft gel (Figure 1) and myosin light chain phosphorylation on glass (Figure 4B) [source: PMID:26826790 "pMLC average intensity levels were significantly decreased with ROCK1 but not ROCK2 KD in SCC-61 cells"]. The kinase-depletion assays used fixed substrates, so they leave open how the size of the ROCK1 effect changes across stiffnesses.

Peng et al. extended the isoform comparison to human MDA-MB-231 cells on a stiff substrate.
ROCK1 depletion reduced regulatory myosin light-chain phosphorylation. ROCK2 depletion reduced
cofilin phosphorylation. The knockdowns in Figure 7A–C were compared at one stiffness.
[source: PMID:30771534 "Notably, knockdown of ROCK1, but not ROCK2, specifically reduced MRLC phosphorylation, whereas the silencing of ROCK2 resulted in decreased p-cofilin."]

QuickGO's exact GO:0071260 query on 2026-12-31 identified human GAB1 (Q13480, TAS)
and PTPN11 (Q06124, IMP). These are positive precedents for downstream signaling
components in a mechanical response. In human umbilical vein endothelial cells
exposed to shear, depletion of the phosphatase SHP2 impaired phosphorylation of
the adaptor Gab1. [source: PMID:26706435 "HUVECs were treated with siGenome™ human PECAM1 and SHP2 siRNA duplex obtained from Dharmacon (Pittsburg, PA)."] [source: PMID:26706435 "As shown in Figure 3A–3D, SHP2 siRNA almost abrogated both flow- and HGF-induced Gab1 Y627 phosphorylation."]

Human ROCK2 (O75116) and ERK2 (P28482) had no exact hit. The ERK1 (P27361) IEP
cites a prostate cancer study that used total ERK as a loading control.
[source: PMID:19593445 "Expression of total ERK was used as loading control."]
For ROCK1, the double-knockdown result across matrix conditions supports the IGI
row. Peng compared isoform-specific knockdowns at one stiffness in Figure 7A–C.
That experiment identifies the contractile signaling branch but leaves the effect
of varying stiffness after ROCK1 knockdown open, so it contributes supporting
evidence to the IGI row.

## Cytoplasm and signaling rows

PAINT node PTN002743840 supports a cytoplasmic pool. The Golgi membrane rows
establish localization, while the cytoplasm IBA asserts a site of activity. Its
qualifier needs checking. The two cytoplasm rows with the localization qualifier
are covered by Golgi membrane.

GO:0035556 intracellular signal transduction directly entails GO:0007165 by is_a.
Both generic signaling rows are therefore TOO_GENERAL. The Maekawa paper already
has a separate accepted GO:0030036 row for the actin output.
[source: PMID:10436159 "These results indicate that phosphorylation of LIM-kinase by ROCK and consequently increased phosphorylation of cofilin by LIM-kinase contribute to Rho-induced reorganization of the actin cytoskeleton."]

## Angiotensin II and cardiac fibroblasts

Shimizu et al. used the amino-terminal domain of human ROCK1 in the fibroblast gain-of-function experiment. The paired conditional deletion targeted mouse Rock2. The transgene increased hypertrophy and interstitial collagen deposition during angiotensin II infusion. The p38 and ERK measurements in Supplemental Figure 4 came from heart tissue. These comparisons establish what increased fibroblast ROCK activity can drive. The endogenous isoforms can be distinguished for some readouts. In neonatal rat cardiac fibroblasts, depletion of either isoform reduced TGF-β1-induced α-SMA expression.
[source: PMID:28679962 "The caROCK construct containing the amino-terminal kinase domain of human ROCK1 under the control of ubiquitin-C (UbiC) promoter, which was deactivated by loxP-Stop-loxP cassettes, was inserted into the murine ubiquitous Rosa-26 locus (47)."]
[source: PMID:28679962 "Overexpression of the ROCK1 kinase domain would be expected to activate downstream effects of both ROCK1 and ROCK2, thus termed caROCK."]
[source: PMID:28679962 "Furthermore, increase in heart weight, cardiomyocyte hypertrophy, and interstitial fibrosis were greater in caROCKPostn–/– compared with caROCKflox/flox mice following Ang II infusion (Figure 3, A–G)."]
[source: PMID:28679962 "To confirm the role of ROCKs in CFs, we also examined rat neonatal cardiac fibroblasts (RNCFs) treated with Y27632 and those transfected with ROCK1 or ROCK2 siRNA, showing efficient knockdown of ROCK1 or ROCK2 (Supplemental Figure 5, A–C, and Figure 8, G–I)."]
[source: PMID:28679962 "Transfection with either ROCK1 or ROCK2 siRNA also markedly reduced TGF-β1–induced increase in α-SMA expression in RNCFs, similar to those treated with Y27632 (Figure 8, C, F, K, and N)."]

Rikitake et al. found less fibrosis around vessels in Rock1-haploinsufficient mice even after myocardial infarction. This supports a role in fibrosis after injury. Measuring collagen around vessels does not identify how much lost myocardium was replaced by scar. In contrast, the hypertrophy comparison found similar cardiomyocyte enlargement in the two genotypes.
[source: PMID:16260635 "In addition, perivascular fibrosis induced by transaortic constriction or myocardial infarction was decreased in ROCK1(+/-) mice compared with WT littermates."]

Figure 7F plots Acta2 mRNA after 24 hours in mouse embryonic fibroblasts. Squares denote angiotensin II and circles denote vehicle. The treated wild-type group lies above the vehicle wild-type group. The treated Rock1-null group lies below the treated wild-type group, and the Rock1-null baseline is also lower. The figure marks comparisons with wild type under the same stimulus. It does not report a genotype-by-treatment interaction. The Results sentence cites both the protein analysis in Figure 6 and the RNA analysis in Figure 7. Figure 8 separately measures α-SMA protein after siRNA depletion in neonatal rat cardiac fibroblasts.
[source: PMID:28679962 "(D–F) Quantitative PCR analysis of Fgf2, Ctgf, and Acta2 mRNA expression stimulated by 1 μM Ang II or 10 ng/ml TGF-β1 for 24 hours in MEFs isolated from WT, global Rock1-KO (ROCK1–/–), and global Rock2-KO (ROCK2–/–) mice (n = 3–4 each)."] [source: PMID:28679962 "α-SMA expression was reduced to a similar extent in ROCK1–/– and ROCK2–/–MEFs compared with WT MEFs"]

Hu et al. measured Beclin1 protein abundance and co-immunoprecipitation in a human cell model. These results leave the rate of Beclin1 production unresolved.
[source: PMID:27853422 "When ROCK1 was depleted, the expression of Beclin1 was decreased, and when ROCK1 CA was over-expressed by plasmid transfection, the level of Beclin1 was also increased."]

The outstanding ontology question is how to represent positive regulation of reactive cardiac fibrosis. The histology distinguishes perivascular and interstitial deposition. It does not establish replacement of lost myocardium. GO:1904598 concerns inflammatory wound healing, and the broader GO:1903055 does not specify excess deposition.
