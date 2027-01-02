---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AXIN2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9Y2T1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 26
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AXIN2 (human)

## Current model (mechanistic narrative)

AXIN2 (conductin/Axil) is a scaffold protein that operates as the central node of a negative feedback loop in Wnt/β-catenin signaling: it is itself a direct transcriptional target of β-catenin-TCF/LEF, induced through TCF/LEF sites in its promoter and first intron, and the resulting protein joins the β-catenin destruction complex to drive β-catenin N-terminal phosphorylation (Ser33/37, Thr41) and degradation, thereby limiting Wnt signal duration [PMID:11809808, PMID:11940574, PMID:20300119]. AXIN2 and AXIN1 are functionally interchangeable proteins whose distinct biology derives from differing expression rather than intrinsic function [PMID:15899843], yet AXIN2 has non-redundant, context-specific roles — it is selectively required for degradasome formation upon tankyrase inhibition [PMID:28107521] and cooperates with AXIN1 to restrain β-catenin in stem cell pools [PMID:25866367]; its inhibitory activity depends on the C-terminal DIX domain [PMID:17373666]. AXIN2 activity is tightly tuned at multiple post-transcriptional levels: a polymerization-inhibiting aggregon in its RGS domain limits its assembly and β-catenin-degrading capacity, a constraint relieved by Gαi2-induced condensation [PMID:31534175, PMID:35115535]; its protein level oscillates across the cell cycle through APC/C-CDC20-mediated degradation at the G2/M-to-G1 transition [PMID:22322943]; and its stability and mRNA abundance are controlled by tankyrase, alternative 5'UTRs, and TGF-β-driven mRNA decay and m6A-dependent turnover [PMID:21555575, PMID:15611123, PMID:29409120, PMID:37169182]. Through this circuitry AXIN2 governs skeletal development and bone remodeling — its loss causes craniosynostosis and increased bone mass via β-catenin-BMP2/4-Osterix signaling and a Rap1b-integrated BMP/FGF axis — and is itself transcriptionally controlled by Runx2 and CDX2 [PMID:15790973, PMID:19737815, PMID:28520221, PMID:23300083, PMID:30631044]. Beyond canonical Wnt regulation, AXIN2 localizes to centrosomes via C-Nap1 to maintain centrosome cohesion [PMID:20300119], suppresses p53 signaling post-transcriptionally to sustain neural progenitor fitness during cell competition [PMID:37054704], and interacts with the glycolytic enzyme ENO1 to modulate glycolysis/oxidative phosphorylation balance [PMID:37078424]. In cancer it shows context-dependent roles, acting as a tumor suppressor whose enforced polymerization restrains colorectal cancer growth [PMID:31534175, PMID:35115535] yet, in other contexts, promoting EMT and metastasis by upregulating Snail1 [PMID:22745173].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005815 microtubule organizing center, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1640170 Cell Cycle, R-HSA-8953854 Metabolism of RNA, R-HSA-1643685 Disease
- **partners:** CTNNB1, C-NAP1 (CEP250), CDC20, GNAI2, ENO1, APC, GSK3B
- **complexes:** β-catenin destruction complex / degradasome

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | Axin2 is a direct transcriptional target of the Wnt/β-catenin pathway, activated through TCF/LEF binding sites in its promoter and first intron. Mutation or deletion of TCF/LEF sites greatly diminished induction by β-catenin, and mutation of site T2 abolished protein binding in an EMSA. This establishes Axin2 as part of a negative feedback loop that limits Wnt signal duration/intensity. | PMID:11809808, PMID:11940574 | Molecular and cellular biology |
| 2002 | High | AXIN2 expression is strongly induced by activated β-catenin-TCF signaling via TCF binding sites in the AXIN2 promoter; dominant-negative TCF-4 represses AXIN2 expression. Restoration of wild-type APC suppresses AXIN2. This positions AXIN2 in a negative feedback pathway regulating Wnt signaling, distinct from AXIN1 which is not regulated by β-catenin-TCF. | PMID:11940574 | The Journal of biological chemistry |
| 2005 | High | Axin2 and Axin1 proteins are functionally equivalent in vivo. Knockin mice expressing Axin2 cDNA under the Axin1 locus (Axin^Ax2/Ax2) are apparently normal and fertile, demonstrating that the lack of redundancy between the two proteins in wild-type animals is due to their different expression patterns rather than different protein functions. | PMID:15899843 | Molecular and cellular biology |
| 2005 | High | Axin2 is expressed at osteogenic fronts and periosteum of developing sutures; targeted disruption of Axin2 in mice causes craniosynostosis through enhanced β-catenin signaling, increased osteoprogenitor expansion, accelerated ossification, and stimulated osteoblast proliferation and differentiation. The craniofacial anomalies are mediated through activation of β-catenin signaling. | PMID:15790973 | Development (Cambridge, England) |
| 2010 | High | Conductin/Axin2 localizes at centrosomes by binding to the centriole-associated component C-Nap1. Knockout or knockdown of conductin leads to premature centrosome separation (splitting), which is abolished by knockdown of β-catenin. Conductin promotes phosphorylation of N-terminal serine/threonine residues (Ser33/37, Thr41) of centrosome-associated β-catenin; β-catenin mutated at these residues causes centrosomal splitting. Treatment with Wnts and GSK3 inhibition block β-catenin phosphorylation and induce centrosomal splitting. | PMID:20300119 | EMBO reports |
| 2011 | High | Axin2 function is essential for normal kinetics of oligodendrocyte progenitor cell (OLP) differentiation and remyelination after injury. The small molecule tankyrase inhibitor XAV939 stabilizes Axin2 levels in OLPs and accelerates their differentiation and myelination after hypoxic and demyelinating injury. | PMID:21706018 | Nature neuroscience |
| 2012 | High | Conductin/Axin2 levels peak at G2/M and are rapidly degraded during return to G1. Conductin is degraded by the APC/C cofactor CDC20. CDC20 knockdown blocks Wnt signaling through conductin. CDC20-resistant conductin inhibits Wnt signaling and attenuates colony formation. β-catenin phosphorylation oscillates during the cell cycle in a conductin-dependent manner. | PMID:22322943 | EMBO reports |
| 2012 | High | Axin2 promotes colon carcinoma oncogenic activity (rather than acting as a tumor suppressor) by upregulating the transcriptional repressor Snail1, inducing epithelial-mesenchymal transition (EMT) and driving metastatic activity. Silencing Axin2 decreases Snail1 activity, reverses EMT, and inhibits CRC invasive and metastatic activities. | PMID:22745173 | Proceedings of the National Academy of Sciences of the United States of America |
| 2009 | High | Axin2 is a key negative regulator of bone remodeling in adult mice; its loss increases trabecular bone mass and bone formation rates, and increases nuclear β-catenin in BMS cells. Axin2 KO-enhanced osteoblast differentiation is reversed by β-catenin deletion. Axin2 regulates osteoblast differentiation through the β-catenin-BMP2/4-Osterix signaling pathway. | PMID:19737815 | Journal of cell science |
| 2011 | Medium | The Axin2(canp) V26D substitution in an N-terminal sequence motif results in a more stable Axin2 protein. Increased stability of Axin2 generally decreases Wnt signaling in most tissues but paradoxically enhances canonical Wnt activity in the late primitive streak. Treatment of wild-type embryos with a tankyrase inhibitor that stabilizes Axin proteins phenocopies this, confirming that Axin2 stability is a key regulatory mechanism. | PMID:21555575 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | Medium | Axin2 functions upstream of Rap1b in skeletal development: Axin2 regulates Rap1b through modulation of canonical BMP signaling. Rap1b acts as a signaling integrator for FGF and BMP downstream of Axin2; BMP-mediated activation of Rap1b promotes chondrogenic fate and inhibits MAPK/FGF-driven osteoblast differentiation. | PMID:28520221 | Journal of bone and mineral research |
| 2013 | High | Runx2 represses Axin2 transcription via Hdac3, by binding to multiple regions of the Axin2 promoter. Runx2 haploinsufficiency in Axin2-null mice rescues the craniosynostosis phenotype, placing Runx2 upstream of Axin2 in a pathway regulating intramembranous bone development. | PMID:23300083 | The Journal of biological chemistry |
| 2015 | Medium | In satellite cells (muscle stem cells), Axin1 and Axin2 have non-equivalent functions: Axin1 knockdown in Axin2-null cells strongly inhibits proliferation, induces differentiation, causes nuclear β-catenin localization, and activates TCF reporter activity. These effects are rescued by concomitant β-catenin knockdown, demonstrating that Axin1 and Axin2 cooperate to suppress β-catenin signaling and maintain myoblast proliferation. | PMID:25866367 | Cellular signalling |
| 2004 | Medium | Axin2 mRNA contains alternative 5'-untranslated regions (5'UTRs) that differentially regulate translational efficiency via short upstream reading frames and structural motifs. Proportional expression of each 5'UTR variant influences total Axin2 protein levels, establishing a translational control mechanism for Axin2 expression. | PMID:15611123 | The Journal of biological chemistry |
| 2019 | High | An aggregation site (aggregon) in the RGS domain of conductin/Axin2 prevents its polymerization and limits its activity relative to Axin1. Point mutations that neutralize this aggregon enhance conductin polymerization and β-catenin degradation. A short peptide that masks the aggregon induces conductin polymerization, enhances β-catenin degradation, inhibits β-catenin-dependent transcription, and represses colorectal cancer cell growth. | PMID:31534175 | Nature communications |
| 2022 | High | Gαi2 induces conductin/Axin2 condensation by targeting the polymerization-inhibiting aggregon in its RGS domain, thereby promoting conductin-mediated β-catenin degradation and inhibiting Wnt signaling. Transient Gαi2 expression inhibits Wnt signaling, Gαi2 knockdown activates it, and the Gαi2-activating drug guanabenz inhibits Wnt signaling via conductin, reducing colorectal cancer growth in vitro and in mouse models. | PMID:35115535 | Nature communications |
| 2017 | Medium | AXIN2 is required for degradasome formation and β-catenin degradation upon tankyrase inhibition in SW480 cells. AXIN1 is not required for degradasome formation, whereas depletion of AXIN2 considerably impairs both degradasome formation and their capacity to degrade β-catenin. This reveals a differential and non-redundant role for AXIN2 (vs AXIN1) in the β-catenin destruction complex. | PMID:28107521 | PloS one |
| 2007 | Medium | TGF-β suppresses the expression of both Axin1 and Axin2 in chondrocytes through a Smad3-dependent mechanism. In Axin2(-/-) chondrocytes, TGF-β treatment results in a sustained increase in β-catenin levels compared to wild-type. Overexpression of Axin2 enhances TGF-β signaling while overexpression of β-catenin inhibits Smad3-sensitive reporters, demonstrating that Axin2 mediates cross-talk between TGF-β and Wnt/β-catenin signaling pathways. | PMID:18083923 | Annals of the New York Academy of Sciences |
| 2008 | Medium | Epigenetic silencing of AXIN2 through TGF-β-dependent increase in AXIN2 mRNA decay reduces Axin2 protein levels in systemic sclerosis fibroblasts, causing sensitization to canonical Wnt ligands. XAV939-mediated stabilization of Axin2 (via tankyrase inhibition) reverses the increased Wnt response, demonstrating that reduced Axin2 bioavailability is the mechanistic basis for TGF-β-primed Wnt activation. | PMID:29409120 | Arthritis & rheumatology |
| 2023 | High | Axin2 suppresses the p53 signaling pathway at the post-transcriptional level to maintain neural progenitor cell (NPC) fitness. In a mosaic setting, Axin2-deficient NPCs behave as 'losers' and undergo p53-dependent apoptotic elimination via cell competition. Homogeneous Axin2 ablation does not promote cell death. Conditional loss of both Axin2 and Trp53 increases cortical area and thickness. | PMID:37054704 | Developmental cell |
| 2023 | Medium | Axin2 interacts with the glycolytic enzyme enolase 1 (ENO1) in ASD neurons. An Axin2 stabilizer (XAV939) blocked the Axin2/ENO1 interaction, switched glycolysis/oxidative phosphorylation balance, promoted synaptic maturation, and rescued social function in ASD mouse models. | PMID:37078424 | EMBO molecular medicine |
| 2007 | Medium | Overexpression of wild-type AXIN2 inhibits Wnt-3a-stimulated TCF/LEF-dependent transcription in medulloblastoma cells. In contrast, an AXIN2 mutant with a deleted C-terminal DIX domain activates the Wnt signaling pathway, demonstrating that the DIX domain is required for Axin2's inhibitory function on Wnt signaling. | PMID:17373666 | International journal of cancer |
| 2019 | High | ALKBH5, an RNA N6-methyladenosine (m6A) eraser, binds and demethylates AXIN2 mRNA, causing its dissociation from the m6A reader IGF2BP1 and subsequent degradation. Loss of AXIN2 mRNA stability results in hyperactivated Wnt/β-catenin signaling, increased DKK1, and MDSC-driven immunosuppression in colorectal cancer. | PMID:37169182 | Gastroenterology |
| 2019 | Medium | CDX2 transcriptionally activates AXIN2 expression by directly binding to an upstream enhancer of AXIN2, as confirmed by dual-luciferase reporter and quantitative ChIP assays. CDX2 knockdown reduces AXIN2 expression and enhances Wnt/β-catenin signaling, while CDX2 overexpression increases AXIN2 and suppresses Wnt signaling. | PMID:30631044 | Cell death & disease |
| 2013 | Medium | CDX2 activates AXIN2 promoter activity via intestinal cell-specific enhancer elements, as shown by transfection of intestinal and non-intestinal cell lines. Suppressed CDX2 is associated with endogenous downregulation of AXIN2 expression in Caco-2 cells, confirming CDX2 as a transcriptional activator of AXIN2. | PMID:23393221 | Carcinogenesis |
| 2018 | Medium | TGF-β activation decreases Axin2 expression in fibroblasts through a TGF-β-dependent increase in Axin2 mRNA decay, mediated by tristetraprolin 1. This reduction in Axin2 bioavailability is necessary for TGF-β to prime canonical Wnt signaling. In vivo validation in TβRIIΔk-fib transgenic mice confirms decreased Axin2 mRNA and protein in fibroblasts with dysregulated TGF-β signaling. | PMID:29409120 | Arthritis & rheumatology |

## Citations

- PMID:11809808
- PMID:11940574
- PMID:15611123
- PMID:15790973
- PMID:15899843
- PMID:17373666
- PMID:18083923
- PMID:19737815
- PMID:20300119
- PMID:21555575
- PMID:21706018
- PMID:22322943
- PMID:22745173
- PMID:23300083
- PMID:23393221
- PMID:25866367
- PMID:28107521
- PMID:28520221
- PMID:29409120
- PMID:30631044
- PMID:31534175
- PMID:35115535
- PMID:37054704
- PMID:37078424
- PMID:37169182
