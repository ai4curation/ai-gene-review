---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CLCA1
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: A8K7I4
self_evaluation_pairwise: win
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CLCA1 (human)

## Current model (mechanistic narrative)

CLCA1 is a secreted, self-cleaving metalloprotease that potentiates Ca2+-activated chloride conductance and shapes mucosal mucin architecture in epithelial tissues [PMID:9828122, PMID:23112050, PMID:bio_10.1101_2025.10.18.683246]. Originally identified as a goblet- and crypt-epithelial protein whose 125-kDa precursor is processed into cell-surface-associated subunits accompanying Ca2+-sensitive Cl- currents [PMID:9828122], CLCA1 was subsequently shown to carry an N-terminal zincin metalloprotease domain that mediates autocatalytic self-cleavage; this cleavage, but not proteolysis of any channel, is required to release an N-terminal fragment that gates Ca2+-activated Cl- channels [PMID:23112050]. Rather than forming a channel itself, the secreted fragment acts in a paracrine manner by binding endogenous TMEM16A/ANO1 at the cell surface, raising its surface levels and thereby augmenting Ca2+-dependent Cl- currents [PMID:25781344]. The interaction is mediated by the fragment's von Willebrand factor type A (VWA) domain, which is necessary and sufficient for TMEM16A engagement and potentiation through a Mg2+-dependent MIDAS, stabilizing TMEM16A by preventing its internalization [PMID:28420732]; structural work resolved the VWA MIDAS in distinct Ca2+/Mg2+-coordinated states and showed CLCA1 assembles into oligomeric complexes with a metallohydrolase domain bearing metzincin hallmarks and a C-terminal inhibitory loop providing pro-domain-like autoinhibition [PMID:31995732, PMID:bio_10.1101_2025.10.18.683246]. Through this CLCA1–TMEM16A axis CLCA1 drives airway mucus production [PMID:34066250] and contributes to disease states including diabetic kidney injury, where the IL-6/STAT3 axis upregulates CLCA1 and TMEM16A to elevate Cl- currents and mTORC1-dependent matrix accumulation [PMID:39782685]. Beyond its channel-modulating role, CLCA1 has context-specific signaling functions, repressing Wnt/β-catenin and EMT in colorectal cancer [PMID:28974231] and engaging TGFB1 to suppress TGFB1/SMAD/VEGF-driven angiogenesis in hepatocellular carcinoma [PMID:37230858], and its levels in goblet cells are controlled by Rab7-dependent lysosomal degradation [PMID:38593125].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0008092 cytoskeletal protein binding, GO:0098772 molecular function regulator activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction, R-HSA-392499 Metabolism of proteins
- **partners:** TMEM16A, KCNMB1, TGFB1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | Human CLCA1 is a 914-amino acid protein expressed in intestinal basal crypt epithelia and goblet cells. When expressed in HEK293 cells, a 125-kDa precursor is processed into two cell-surface-associated subunits (90-kDa and 37–41-kDa). Four transmembrane domains were identified within the 90-kDa subunit. Transfected cells exhibited Ca2+-sensitive Cl- currents (outwardly rectified, inhibited by DIDS, DTT, and niflumic acid) with single-channel slope conductance of 13.4 pS. | PMID:9828122 | Genomics |
| 2002 | Medium | CLCA1 expressed in HEK293 cells stably expressing mCLCA1 produced currents with differences in Ca2+ sensitivity and kinetics from native portal vein ICl(Ca). DTT (a blocker of expressed CLCA1) had no effect on native smooth muscle ICl(Ca), indicating mCLCA1 alone does not constitute the native Ca2+-activated Cl- channel in portal vein smooth muscle. | PMID:11850505 | The Journal of physiology |
| 2002 | Medium | The BK channel beta-subunit KCNMB1 physically interacts with CLCA1 (demonstrated by mammalian two-hybrid assay) and co-expression of KCNMB1 with mCLCA1 in HEK293 cells significantly increases Ca2+-activated Cl- current amplitude and, in some cells, imparts time-dependent activation kinetics to the expressed channel. | PMID:11994272 | The Journal of biological chemistry |
| 2008 | Medium | In cultured rat hippocampal neurons, Clca1 expression is induced by oxygen/glucose deprivation via a signaling pathway activated by extrasynaptic NMDA receptors (not synaptic NMDA receptors), placing Clca1 downstream of extrasynaptic NMDA receptor activation in a putative neuronal death program. | PMID:18616988 | Neuroscience |
| 2009 | Medium | Human CLCA1 (hClCa1) does not form Ca2+-dependent Cl- channels per se but modulates the anionic conductance of endogenous Ca2+-dependent Cl- channels by lowering energy barriers for ion translocation. hClCa1 increases Cl- conductance while decreasing the GSCN-/GCl- conductance ratio from ~2–3 to ~1, modeled as lowering first and second energy barriers in an Eyring rate theory model. | PMID:19307298 | The Journal of physiology |
| 2012 | High | CLCA1 contains a novel zincin metalloprotease domain within its N-terminus that mediates self-cleavage at a consensus proteolytic site. Mutations that inhibit self-cleavage prevent activation of CaCC-mediated chloride transport. The cleaved N-terminal fragment independently gates CaCCs. Gating does not require proteolytic cleavage of the channel itself, as a protease-inactive N-terminal fragment mutant retains the ability to induce comparable currents. | PMID:23112050 | The Journal of biological chemistry |
| 2015 | High | Secreted CLCA1 activates Ca2+-dependent chloride currents in a paracrine fashion by engaging endogenous TMEM16A/Anoctamin1 on the cell surface. Cellular binding experiments indicate CLCA1 binds TMEM16A at the cell surface, increasing TMEM16A surface levels, resulting in increased Ca2+-dependent Cl- currents. | PMID:25781344 | eLife |
| 2017 | High | The von Willebrand factor type A (VWA) domain within the cleaved CLCA1 N-terminal fragment is necessary and sufficient for TMEM16A interaction and potentiation. VWA domain alone increases TMEM16A cell surface levels and activates TMEM16A-like currents. VWA-TMEM16A interaction is Mg2+- and metal ion-dependent adhesion site (MIDAS)-dependent, as mutation of MIDAS residues impairs TMEM16A potentiation. CLCA1 stabilizes TMEM16A at the cell surface by preventing its internalization (consistent with nocodazole experiments). | PMID:28420732 | The Journal of biological chemistry |
| 2017 | Medium | CLCA1 suppresses CRC aggressiveness by repressing Wnt/β-catenin signaling and the epithelial-mesenchymal transition (EMT) process, as shown by CRISPR/Cas9 CLCA1-knockout and CLCA1-overexpressing SW620 colorectal cancer cells with in vitro and in vivo tumor growth and metastasis assays. | PMID:28974231 | Cell communication and signaling : CCS |
| 2018 | Low | Murine alveolar macrophages (but not bone marrow-derived macrophages) increase expression of pro-inflammatory and leukotactic cytokines including BPIFA1 upon stimulation with CLCA1, indicating CLCA1 activates a specific macrophage subtype in a cell-type-dependent manner. | PMID:29610986 | Histochemistry and cell biology |
| 2020 | High | The 2.0-Å crystal structure of the human CLCA1 VWA domain bound to Ca2+ was determined. The MIDAS is in a high-affinity 'open' conformation. The VWA domain contains a unique disulfide bond between α3 and α4 near the MIDAS, invariant in the CLCA family. Biophysical studies show the VWA domain is preferably stabilized by Mg2+ over Ca2+, and α6 atypically extends from the VWA core. Crystal contacts likely mimic TMEM16A engagement. | PMID:31995732 | Cell reports |
| 2021 | Medium | Intratracheal application of secreted N-CLCA1 protein to mice induced intraluminal mucus accumulation, and this effect was augmented in ovalbumin-sensitized mice. In polarized BCi-NS1 human airway epithelial cells, CLCA1-induced mucus production was dependent on TMEM16A expression (shown by TMEM16A knockdown). However, N-CLCA1 did not observably upregulate TMEM16A membrane expression or affect ATP-induced short-circuit currents in vivo. | PMID:34066250 | International journal of molecular sciences |
| 2023 | Medium | CLCA1 co-localizes with and physically interacts with TGFB1 (shown by co-immunoprecipitation and immunofluorescence), suppressing HCC angiogenesis through the TGFB1/SMAD/VEGF signaling cascade in vitro and in vivo. | PMID:37230858 | Digestive and liver disease |
| 2024 | Medium | Rab7 controls CLCA1 levels in goblet cells by regulating lysosomal degradation of CLCA1. Decreased Rab7 in colitis results in increased CLCA1 expression via impaired lysosomal degradation. In vivo Rab7 knockdown mice show altered mucus composition with increased CLCA1 and compromised mucus barrier. | PMID:38593125 | eLife |
| 2024 | Low | CLCA1 exacerbates lung inflammation in ARDS through the p38 MAPK pathway. Administration of recombinant CLCA1 in LPS-induced ARDS mice increased lung injury, neutrophil infiltration, and inflammatory factor secretion, and substantially altered p38 phosphorylation. Repression of CLCA1 or inhibition of p38 both alleviated the ARDS inflammatory response. | PMID:38597420 | Experimental lung research |
| 2025 | Medium | Cryo-EM structure of CLCA1 reveals it forms large oligomeric complexes with a compact domain organization comprising metallohydrolase (MH), VWA, β-sheet-rich (BSR), inhibitory (ID), and fibronectin type III-like (FnIII-l) domains. The MH domain bears metzincin hallmarks but has an atypical active-site zinc-coordination and a second Zn2+ site. A C-terminal inhibitory loop occludes the MH active site, providing autoinhibition (replacing the pro-domain found in classical metzincins). The VWA domain is resolved in a 'closed' state poised for conformational change. Functional assays support CLCA1 cleaving glycosylated substrates, altering mucin architecture. | PMID:bio_10.1101_2025.10.18.683246 | bioRxiv |
| 2025 | Medium | In diabetic kidney disease, high glucose rapidly increases CLCA1 by recruiting the IL-6/STAT3 signaling axis, and augments TMEM16A expression by stimulating mRNA translation. These increases drive elevated Cl- currents in proximal tubular epithelial cells (patch clamp). siRNA knockdown of CLCA1 or TMEM16A abolished high glucose-induced mTORC1 activation and matrix protein increase. H2S (via NaHS) mitigates CLCA1/TMEM16A upregulation and Cl- current increase. | PMID:39782685 | JCI insight |

## Citations

- PMID:11850505
- PMID:11994272
- PMID:18616988
- PMID:19307298
- PMID:23112050
- PMID:25781344
- PMID:28420732
- PMID:28974231
- PMID:29610986
- PMID:31995732
- PMID:34066250
- PMID:37230858
- PMID:38593125
- PMID:38597420
- PMID:39782685
- PMID:9828122
- PMID:bio_10.1101_2025.10.18.683246
