# KRAS review notes

Initial review date: 2026-05-02

## Evidence summary

KRAS is a Ras-family small GTPase. UniProt describes human KRAS as binding GDP/GTP
and having intrinsic GTPase activity, with the catalytic reaction GTP + H2O -> GDP
+ phosphate. It cycles between GDP-bound inactive and GTP-bound active states and
is regulated by GEFs and GAPs [source: file:human/KRAS/KRAS-uniprot.txt "Ras proteins bind GDP/GTP and possess intrinsic GTPase activity"] [source: file:human/KRAS/KRAS-uniprot.txt "Alternates between an inactive form bound to GDP and an active form bound to GTP"].

KRAS membrane localization is central to function. UniProt places KRAS at the cell
membrane, cytoplasmic side, endomembrane system, and cytosol [source: file:human/KRAS/KRAS-uniprot.txt "Cell membrane ... Lipid-anchor"] [source: file:human/KRAS/KRAS-uniprot.txt "Endomembrane system"] [source: file:human/KRAS/KRAS-uniprot.txt "Cytoplasm, cytosol"].
PDEdelta regulates correct localization of farnesylated KRAS and supports the cytosolic
trafficking pool [source: PMID:23698361 "Correct localization and signalling by farnesylated KRAS is regulated by the prenyl-binding protein PDEδ"] (Small molecule inhibition of the KRAS-PDEdelta interaction impairs oncogenic KRAS signalling).

KRAS4A and KRAS4B differ in C-terminal targeting mechanisms. K-Ras4A is regulated by
lysine fatty acylation; SIRT2-mediated removal of lysine acylation promotes
endomembrane localization and ARAF interaction [source: PMID:29239724 "SIRT2-mediated lysine defatty-acylation promotes endomembrane localization of K-Ras4a"] (SIRT2 and lysine fatty acylation regulate the transforming activity of K-Ras4a).

KRAS participates directly in the RAF-MEK-ERK MAPK cascade. SOS1 facilitates
GDP-to-GTP exchange on KRAS [source: PMID:38188543 "SOS1 facilitates the exchange of GDP to GTP thereby leading to activation of KRAS"] (Studying early structural changes in SOS1 mediated KRAS activation mechanism). GTP-bound RAS recruits RAF and
promotes RAF activation in the RAF-MEK-ERK cascade [source: Reactome:R-HSA-5673001 "GTP-bound RAS recruits RAF"] (RAF/MAP kinase cascade) [source: PMID:33608534 "Active RAS recruits RAF to the membrane where RAF dimerizes and becomes active"] (KRAS interaction with RAF1 RAS-binding domain and cysteine-rich domain provides insights into RAS-mediated RAF activation).
RAS-PI3Kalpha interaction also supports PI3K-AKT-mTOR signaling [source: PMID:39788953 "activating PI3Kα and amplifying the PI3K-AKT-mTOR pathway"] (Structural insights into isoform-specific RAS-PI3Kalpha interactions and the role of RAS in PI3Kalpha activation).

## Curation decisions

Core annotations are GTPase activity, G protein activity/GTP-GDP switch behavior,
and MAPK cascade activation at membranes. Plasma membrane,
cytoplasmic side of plasma membrane, endomembrane system, cytosol/cytoplasm, Golgi,
ER, and mitochondrial outer membrane annotations were handled according to how directly
they support KRAS signaling versus trafficking or isoform/modification-specific biology.

Generic protein binding annotations were removed. They record real interactions in some
cases, but GO:0005515 does not describe KRAS function and is explicitly discouraged by
the project guidelines.

High-level phenotype/process annotations such as liver development, pregnancy, hormone
responses, response to gravity/isolation stress, and cell-type proliferation were marked
as over-annotated unless they had direct pathway support. Proliferation, TOR signaling,
and senescence were retained as non-core where they reflect plausible downstream outcomes
of KRAS effector signaling.

## Limitations

`just fetch-gene human KRAS` hit NCBI HTTP 429 errors for several PMIDs in the
initial pass. Later cached publication fetches have filled in PMID:35831509; any
remaining missing articles should be refreshed only by targeted publication
fetches.

## 2026-12-07 small-GTPase BP rework

The go-ontology#20864 option-C rollout remapped `GO:0007265` rows to `GO:0000165`
and removed the Ras-family intermediate from the `GO:0046579` replacement list.
KRAS remains curated as a Ras-family GTPase, but BP rows now name RAF/MAPK as the
specific downstream process.

## Falcon deep research backfill

Backfilled `KRAS-deep-research-falcon.md` on 2026-05-13. The Falcon synthesis
corroborates the already-complete review: KRAS core function is the wild-type GDP/GTP
molecular switch with GTP hydrolysis, GEF/GAP-regulated cycling, and GTP-bound effector
engagement [source: file:human/KRAS/KRAS-deep-research-falcon.md "This report summarizes **GO-relevant evidence** for the *wild-type* (WT) KRAS molecular switch function (GDP/GTP cycling, effector engagement) and **isoform-specific membrane targeting** of KRAS4A versus KRAS4B."]. It also reinforces the existing conservative handling of
generic protein binding and broad mutant/cancer outcomes: broad downstream phenotypes
should not be propagated without direct wild-type evidence [source: file:human/KRAS/KRAS-deep-research-falcon.md "It explicitly avoids over-annotation from (i) pathway membership, (ii) overexpression systems, and (iii) oncogenic-mutant phenotypes unless the claim is a direct biochemical consequence of the mutation that is relevant to the core switch mechanism."].

## 2026-09-30 PIP5K1A protein binding backfill

`just fetch-gene human KRAS` added a second `GO:0005515` / `PMID:30194290`
IPI row with `UniProtKB:Q99755` as the supporting entity. I reviewed the full-text
PMID:30194290 cache; Adhikari and Counter report that "PIP5K1A binds to a unique
region in KRAS", supporting the PIP5K1A-KRAS interaction. The row was marked
`REMOVE` for the same reason as the preexisting generic binding row from this
paper: the interaction is credible, but `GO:0005515` is not an informative KRAS
molecular-function term, and the oncogenic-mutant dependency evidence should not
be expanded into a new wild-type KRAS process annotation.

## 2026-11-15 re-review of the PMID:23209302 source defect

The `WRONG_GENE_PRODUCT` defect on the MGI row GO:0044877 protein-containing complex
binding (IDA, PMID:23209302) was withdrawn and the action changed from `REMOVE` to
`UNDECIDED`. QuickGO by reference shows that MGI annotated sixteen human proteins to
this term from the paper on 2018-02-19 (RAP1A, RAP1B, RRAS, NRAS, KRAS, GNB1, GNB2, GNB4,
MB21D2, SLC25A3, KCTD2, KCTD5, PFKP, NDUFA8, NDUFA9, COXFA4), each with an ISO row on the
mouse ortholog. Fig. 3B of the paper (FLAG-Radil pull-downs analysed by LC-MS/MS) shows
RAP1A, RAP1B, GNB1, GNB2, GNB4, RRAS, C3orf59 (MB21D2) and SLC25A3 among others; KRAS is
not in that figure, so it presumably comes from supplementary Table S1 or S2, which were
not retrievable. A batch made from a mass-spectrometry table is deliberate practice, and
the absence of KRAS from the main text is not evidence of a mis-attribution
[source: PMID:23209302 "a list of proteins that we identified in FLAG-Radil complexes using immunoprecipitation and mass spectrometry (Fig. 1 A; Table S1)"].
