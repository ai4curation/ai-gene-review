---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF6B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q99941
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATF6B (human)

## Current model (mechanistic narrative)

ATF6β (CREB-RP) is an ER-resident transmembrane transcription factor of the unfolded protein response that functions as a tunable modulator of the parallel ATF6α arm, fine-tuning rather than driving ER stress-response gene induction [PMID:14973138, PMID:29522813]. Under ER stress it undergoes regulated intramembrane proteolysis, releasing a nuclear N-terminal bZIP fragment [PMID:33894672]; this fragment is a very weak transcriptional activator of canonical ER stress genes such as GRP78 (~200-fold less potent than ATF6α) and acts as a dominant-negative repressor that dampens ATF6α-mediated induction [PMID:14973138]. Its cleavage, nuclear translocation, and repressor activity depend on N-glycosylation at five conserved sites in the luminal domain [PMID:19693772]. Despite weak global activation, ATF6β selectively binds and induces specific pro-survival targets that ATF6α does not, including Wfs1 in pancreatic β-cells [PMID:25447309] and calreticulin in the CNS, where it maintains ER Ca2+ stores and protects neurons from ER-stress- and excitotoxicity-induced death [PMID:34158584]; it conversely represses placental growth factor in trophoblasts [PMID:26648175]. ATF6α and ATF6β are functionally interdependent and gene-dose-dependently redundant, with combined loss causing mid-embryonic lethality and impaired β-cell insulin output [PMID:38320450], and ATF6β loss modulating disease severity in models of chondrodysplasia and cardiac stress [PMID:29522813, PMID:30765833]. ATF6β is also a node in host defense: the Toxoplasma gondii virulence kinase ROP18 binds ATF6β and drives its proteasomal degradation, and ATF6β-deficient mice are hypersusceptible to infection [PMID:21670204].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-8953897 Cellular responses to stimuli, R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System
- **partners:** ATF6, ROP18, NS4B
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | ATF6β (N-terminal fragment, N-ATF6β) is a very poor transcriptional activator of ER stress-response genes (e.g., GRP78) compared to ATF6α (~200-fold less potency), and acts as a dominant-negative repressor of ATF6α-mediated ERSRG induction when co-expressed. siRNA knockdown confirmed that endogenous ATF6β moderates (dampens) ERSRG induction, while ATF6α is required for maximal induction. | PMID:14973138 | The Journal of biological chemistry |
| 2009 | Medium | N-glycosylation of ATF6β at five conserved N-linked glycosylation sites is essential for its proteolytic cleavage and for its function as a transcriptional repressor of ATF6α. Fully unglycosylated ATF6β cannot be cleaved, cannot translocate to the nucleus after DTT treatment, and loses its ability to repress ATF6α-mediated ER stress-response gene activation. | PMID:19693772 | Journal of cellular biochemistry |
| 2002 | Medium | ATF6β (CREB-RP/ATF6β) physically interacts with the HCV NS4B protein. The interaction involves the N-terminal half of NS4B and the central bZIP domain-containing portion of ATF6β, demonstrated by yeast two-hybrid, co-immunoprecipitation in mammalian cells, and confocal microscopy. | PMID:12445808 | Biochemical and biophysical research communications |
| 2011 | High | The Toxoplasma gondii virulence kinase ROP18 targets ATF6β in host cells: the N-terminal extension of ROP18 interacts with ATF6β and its kinase activity promotes proteasome-dependent degradation of ATF6β. ATF6β-deficient mice exhibit high susceptibility to ROP18-deficient parasites, placing ATF6β in a host immune resistance pathway against Toxoplasma. | PMID:21670204 | The Journal of experimental medicine |
| 2014 | Medium | ATF6β specifically binds the Wfs1 promoter and induces Wfs1 gene and protein expression in pancreatic β-cells, while ATF6α does not. ATF6β knockdown increases susceptibility to ER stress-induced apoptosis, and overexpression of active ATF6βp60 reduces apoptosis, indicating a pro-survival role in β-cells under chronic ER stress that is at least partly mediated through Wfs1. | PMID:25447309 | Experimental cell research |
| 2016 | Medium | Under ER stress, ATF6β (along with ATF4, but not ATF6α) negatively regulates transcription of placental growth factor (PlGF) mRNA. siRNA knockdown of ATF6β (and ATF4) in trophoblast-like cells relieved PlGF repression, while PlGF transcript stability was unchanged, demonstrating transcriptional repression. | PMID:26648175 | The Journal of pathology |
| 2018 | Medium | In vivo, ATF6β ablation decreases disease severity in the collagen X mutant mouse model of metaphyseal chondrodysplasia type Schmid, partly by moderating ATF6α activity, and an ATF6β-specific role in controlling growth plate chondrocyte proliferation was identified. ATF6α handles disease-associated ER stress more efficiently in the absence of ATF6β, and vice versa, demonstrating functional interdependence. | PMID:29522813 | Matrix biology : journal of the International Society for Matrix Biology |
| 2019 | Medium | ATF6β controls overlapping gene expression networks with ATF6α, including ER protein chaperones and ERAD components. Loss of ATF6β reduces the hypertrophic response to short-term pressure overload and exacerbates long-term cardiac decompensation. Cardiac-specific transgenic expression of the transcriptionally active N-terminus of ATF6β recapitulates gene expression changes similar to ATF6α. | PMID:30765833 | Scientific reports |
| 2021 | High | ATF6β specifically regulates expression of calreticulin (CRT) in the CNS. In Atf6b-/- mice, CRT expression is reduced ~50% in the CNS under normal and ER stress conditions. ATF6β deficiency reduces ER Ca2+ stores and enhances ER stress-induced neuronal death; ATF6β and CRT overexpression rescue this death. In vivo, kainate-induced neuronal death is enhanced in Atf6b-/- hippocampi, recoverable by Ca2+-modulating reagents. | PMID:34158584 | Scientific reports |
| 2021 | Medium | A cell-based reporter system established that ATF6β undergoes regulated intramembrane proteolysis (RIP) under ER stress conditions: a chimeric protein containing the transmembrane and C-terminal luminal domain of ATF6β is cleaved to release an N-terminal synthetic transcription factor, confirming ER stress-dependent RIP of ATF6β. | PMID:33894672 | Biochemical and biophysical research communications |
| 2023 | Medium | ATF6β deficiency in mice decreases calreticulin expression and increases GRP78 expression in emotional brain regions. Atf6b-/- mice show anxiety-like behavior and hyperactivity, associated with elevated CRH in prefrontal cortex and hypothalamus and increased circulating corticosterone. CRH receptor 1 antagonism alleviates the anxiety-like behavior, placing ATF6β upstream of a CRH/CRHR1 neuroendocrine stress axis. | PMID:36853481 | Neurochemical research |
| 2023 | Medium | Loss of ATF6α in HCT116 cells is compensated not by ATF6β but by sustained activation of the IRE1 and PERK arms, unlike in mouse embryonic fibroblasts where ATF6β provides compensation. ATF6α-KO, ATF6β-KO, and ATF6α/β-DKO HCT116 cells grew normally in nude mice, indicating neither isoform is required for tumor growth in this colorectal carcinoma model. | PMID:36696173 | Molecular biology of the cell |
| 2023 | Medium | ATF6α and ATF6β show gene-dose-dependent functional redundancy in mice: ATF6α+/-;ATF6β-/- and ATF6α-/-;ATF6β+/- mice die at mid-embryonic stages. In pancreatic β-cells, DKO reduces insulin production and secretion and mildly activates IRE1 and PERK. In embryonic fibroblasts, ATF6α and ATF6β display distinct differences in ability to induce BiP expression. | PMID:38320450 | Cell stress & chaperones |
| 2017 | Medium | ATF6β is a direct target of miR-1287 in CHO cells. Transient depletion of ATF6β enhanced specific antibody productivity comparable to miR-1287-expressing cells, and stable ATF6β knockdown improved antibody titer and viable cell density under fed-batch conditions, accompanied by elevated GRP78, Herpud1, and CHOP expression. | PMID:28165157 | Biotechnology and bioengineering |
| 2025 | Medium | ATF6β is not required for physiological (exercise-induced swim training) cardiac hypertrophy; Atf6b-/- mice develop normal hypertrophy after swim training, while Atf6α-/- mice show attenuated hypertrophy and ventricular dilation. Loss of ATF6α (but not ATF6β) was associated with enhanced ERK1/2 phosphorylation. | PMID:40193383 | PloS one |

## Citations

- PMID:12445808
- PMID:14973138
- PMID:19693772
- PMID:21670204
- PMID:25447309
- PMID:26648175
- PMID:28165157
- PMID:29522813
- PMID:30765833
- PMID:33894672
- PMID:34158584
- PMID:36696173
- PMID:36853481
- PMID:38320450
- PMID:40193383
