---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NACC1
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: Q96RE7
self_evaluation_pairwise: win
faith_pct: 80.0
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

# Affinage mechanistic annotation for NACC1 (human)

## Current model (mechanistic narrative)

NACC1 (NAC-1) is a BTB/POZ-domain transcriptional repressor that homooligomerizes through its BTB/POZ domain to form discrete nuclear bodies, an interaction that is essential for its function: a BTB/POZ-only dominant-negative construct disrupts these bodies, blocks tumor formation, and triggers apoptosis [PMID:9278521, PMID:17130457]. A principal repression target is Gadd45GIP1; NACC1 silences Gadd45GIP1 transcriptionally to sustain cell growth, and disruption of NACC1 homodimerization de-represses the Gadd45 pathway, defining a NACC1→Gadd45GIP1/Gadd45 axis that controls proliferation and paclitaxel sensitivity downstream of HB-EGF signaling [PMID:17804717, PMID:19305429, PMID:31490008]. This pro-survival regulatory activity recurs across malignancies, where NACC1 sustains an ADAM9/PI3K/AKT survival axis in AML and drives an NF-κB–NACC1–RIPK3 axis governing macrophage necroptosis and inflammatory cytokine output under lipotoxic stress [PMID:41564367, PMID:39898241]. In early development NACC1 binds gene-regulatory chromatin and promotes accessibility to induce totipotency genes and totipotency-associated retrotransposons in a feed-forward loop required for embryogenesis [PMID:bio_10.1101_2025.10.14.682353]. In the nervous system NACC1 was first identified as a cocaine-inducible repressor in the nucleus accumbens that regulates postsynaptic dopamine transmission [PMID:10934270, PMID:10400893]; it also interacts with the synaptic proteins SynGAP1 and GluK2A to support glutamatergic neurotransmission [PMID:37533751]. A recurrent de novo heterozygous p.Arg298Trp variant causes a severe neurodevelopmental syndrome (microcephaly, epilepsy, cataracts, profound developmental delay) [PMID:28132692], acting in a dominant-negative manner that impairs SynGAP1/GluK2A binding, drives hyperSUMOylation, and produces seizures and transcriptional dysregulation of synaptic and glial genes in knock-in mice and human isogenic neurons [PMID:37533751, PMID:38388424, PMID:40910719].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-5357801 Programmed Cell Death, R-HSA-112316 Neuronal System
- **partners:** SYNGAP1, GRIK2, GADD45GIP1, IGF2BP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | Medium | NAC-1 mRNA encodes a protein containing a POZ/BTB domain in its first 120 amino acids; this domain mediates protein-protein interactions among transcriptional regulators. NAC-1 mRNA is selectively increased in the nucleus accumbens after chronic cocaine self-administration. | PMID:9278521 | The Journal of neuroscience |
| 2000 | Medium | NAC-1 acts as a transcriptional repressor localized to neuronal nuclei. Transfection of NAC-1 in cell culture repressed transcription of a reporter gene. NAC-1 interacted with other POZ/BTB proteins in mammalian two-hybrid assays via its POZ/BTB domain. Adenoviral overexpression of NAC-1 in the rat nucleus accumbens prevented the development (but not the expression) of cocaine-induced behavioral sensitization. | PMID:10934270 | The Journal of neuroscience |
| 1999 | Medium | Antisense knockdown of NAC-1 in the nucleus accumbens enhanced the motor stimulant response to acute cocaine without increasing dopamine release, but increased behavioral response to intra-accumbens dopamine injection; suggesting NAC-1 induction by cocaine is a compensatory mechanism regulating postsynaptic dopamine transmission. | PMID:10400893 | Synapse |
| 2006 | High | NAC-1 homooligomerizes through its BTB/POZ domain, forming discrete nuclear bodies. Expression of a dominant-negative BTB/POZ-domain-only mutant disrupts these NAC-1 nuclear bodies, prevents tumor formation, and promotes tumor cell apoptosis. Full-length NAC-1 overexpression enhances tumorigenicity, demonstrating that BTB/POZ-mediated homodimerization is essential for oncogenic function. | PMID:17130457 | Proceedings of the National Academy of Sciences of the United States of America |
| 2007 | High | NAC-1 acts as a transcriptional repressor of Gadd45GIP1 (growth arrest and DNA-damage-inducible 45-gamma interacting protein). NAC-1 knockdown in SKOV3 and HeLa cells induced Gadd45GIP1 expression transcriptionally; engineered NAC-1 expression in NAC-1-negative cells suppressed endogenous Gadd45GIP1. Induction of dominant-negative NAC-1 conferred a growth-inhibitory effect partially reversible by Gadd45GIP1 knockdown. Gadd45GIP1 overexpression caused growth arrest in vitro and in vivo. | PMID:17804717 | Cancer research |
| 2009 | High | NAC-1 homodimerization (via BTB/POZ domain) contributes to paclitaxel resistance through negative regulation of the Gadd45 pathway. NAC-1 knockdown or disruption of homodimerization by dominant-negative BTB/POZ induced Gadd45gamma expression, which interacted with Gadd45gip1. Ectopic NAC-1 or Gadd45gip1 knockdown conferred paclitaxel resistance; NAC-1 knockdown or Gadd45gip1 overexpression increased paclitaxel sensitivity. | PMID:19305429 | Oncogene |
| 2017 | Medium | A recurrent de novo heterozygous NACC1 variant c.892C>T (p.Arg298Trp) causes a neurodevelopmental syndrome (microcephaly, epilepsy, cataracts, profound developmental delay). The same variant was identified in 7 independent patients by whole-exome sequencing, establishing NACC1 as a germline disease gene with selective constraint against missense variants. | PMID:28132692 | American journal of human genetics |
| 2023 | High | The disease-associated Nacc1-R284W (murine homolog of human R298W) mutation impairs glutamatergic neurotransmission in a cell-autonomous dominant-negative manner in autaptic neurons. Novel Nacc1 interaction partners identified in the brain include SynGAP1, GluK2A, and several SUMO E3 ligases. The R284W mutant shows reduced binding to SynGAP1 and GluK2A, and greatly increased SUMOylation. Ablating SUMOylation of R284W partially restored SynGAP1 binding but not GluK2A binding. | PMID:37533751 | Frontiers in molecular neuroscience |
| 2024 | High | The Nacc1 R284W knock-in mouse model of the human R298W mutation exhibits epileptiform discharges, behavioral seizures, hindlimb clasping, and altered EEG power spectral distribution. RNA-seq of P14 mutant cortex revealed >1,000 differentially expressed genes: synaptic genes (postsynapse, ion channels) were upregulated and glial/metabolic/mitochondrial genes were downregulated. Synaptic protein levels were altered. NACC1 nuclear immunoreactivity increased in cortical pyramidal neurons and parvalbumin interneurons but not in astrocytes or oligodendroglia. Homozygosity worsened phenotypes. | PMID:38388424 | The Journal of neuroscience |
| 2019 | Medium | CRM197 (HB-EGF inhibitor) reverses paclitaxel resistance in ovarian cancer cells at least in part by downregulating NAC-1 and its downstream Gadd45gip1/Gadd45 pathway, activating the proapoptotic JNK/p38MAPK pathway and enhancing caspase-3 activity. This places NACC-1 downstream of HB-EGF signaling in the paclitaxel resistance pathway. | PMID:31490008 | Cancer medicine |
| 2025 | Medium | NACC1 acts as a key transcriptional regulator of RIPK3 in macrophages through an NF-κB-linked pathway. In PNPLA3-148M macrophages under lipotoxic stress, NF-κB upregulates NACC1, which in turn drives RIPK3 expression and phosphorylation, promoting necroptosis and pro-inflammatory cytokine secretion. Genetic or pharmacological inhibition of NACC1 reduced RIPK3, suppressed necroptosis, and lowered inflammatory cytokines. | PMID:41564367 | Hepatology communications |
| 2025 | Medium | NACC1 directly binds gene-regulatory regions and promotes chromatin accessibility to induce expression of totipotency genes, zygotic genome activation genes, and totipotency-associated retrotransposons in mouse embryonic stem cells. These NACC1-regulated retrotransposons further modulate expression of proximal totipotency genes, forming a coherent feed-forward regulatory mechanism. NACC1 is also required for embryogenesis progression beyond the totipotency stage. | PMID:bio_10.1101_2025.10.14.682353 | bioRxiv (preprint) |
| 2025 | Medium | NACC1 regulates ADAM9 expression, and the NACC1/ADAM9/PI3K/AKT axis sustains AML cell survival. NACC1 knockdown inhibited PI3K/AKT signaling, promoted apoptosis, suppressed proliferation, and caused G0/G1 arrest. ADAM9 was downregulated upon NACC1 knockdown, and AKT activator SC79 restored proliferation inhibited by either NACC1 or ADAM9 knockdown. | PMID:39898241 | International journal of medical sciences |
| 2025 | Medium | circNRIP1 interacts with the KH1/2 domain of IGF2BP1 (an m6A reader), blocking its activity and thereby reducing NACC1 mRNA stability, leading to suppression of colorectal tumorigenesis. This places NACC1 mRNA as a downstream target whose stability is regulated by IGF2BP1-mediated m6A reading. | PMID:40584151 | Gastroenterology report |
| 2025 | Medium | ESC-derived cortical neurons homozygous or heterozygous for the NACC1 R298W mutation express higher NACC1 protein levels and show altered expression of transcripts involved in pre- and postsynaptic signaling, neurotransmission, extracellular matrix, and adhesion. Increased protein levels of presynaptic SNAP25 and VAMP2 and postsynaptic SYNGAP1 were observed. Mutant neural stem cells showed increased adhesion to collagen 1 and 4. Transcriptional profiling indicated a shift in dorsal-ventral patterning toward a ventral signature. | PMID:40910719 | Human molecular genetics |

## Citations

- PMID:10400893
- PMID:10934270
- PMID:17130457
- PMID:17804717
- PMID:19305429
- PMID:28132692
- PMID:31490008
- PMID:37533751
- PMID:38388424
- PMID:39898241
- PMID:40584151
- PMID:40910719
- PMID:41564367
- PMID:9278521
- PMID:bio_10.1101_2025.10.14.682353
