---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/HCRT
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: O43612
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for HCRT (human)

## Current model (mechanistic narrative)

HCRT encodes the hypocretin (orexin) neuropeptide, which signals through G-protein-coupled receptors to regulate arousal, locomotor behavior, and related neurobehavioral states [PMID:21525270, PMID:19751316]. Hypocretin receptor-2 (HCRTR2/OX2R) operates within a feedback loop that integrates monoaminergic and cholinergic inputs to control hypocretin peptide release in vivo, since monoaminergic and cholinergic drugs that normally modulate hypocretin levels fail to do so in HCRTR2-mutant animals [PMID:21525270]. Pharmacological dissection of this axis shows that the selective OX2 antagonist EMPA competitively blocks orexin-A/B-evoked inositol phosphate signaling and reverses orexin-driven hyperlocomotion, demonstrating that HCRT peptides act as agonists coupled to phospholipase-C signaling and to control of locomotor activity through OX2 [PMID:19751316]. Beyond canonical hypothalamic signaling, embryonic ethanol exposure induces functional ectopic HCRT neurons outside the hypothalamus whose ablation blocks ethanol-induced anxiety and hyperlocomotion, implicating HCRT signaling in alcohol-related behaviors [PMID:36301208]. Tests of an autoimmune origin for HCRT-related disease have been largely non-supportive: anti-HCRT and anti-receptor autoantibodies do not correlate with narcolepsy phenotypes [PMID:16774153], and HCRT-reactive CD4+ T cells show no cross-reactivity with influenza antigens, arguing against molecular mimicry [PMID:35914171].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System
- **partners:** HCRTR2, HCRTR1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | Medium | Hypocretin receptor-2 (Hcrt-r2) is a vital component of a feedback loop integrating hypocretin (Hcrt), acetylcholine, and norepinephrine function. In Hcrt-r2-mutated narcoleptic dogs, monoaminergic and cholinergic drugs that strongly modulate hypocretin levels in normal dogs failed to alter hypocretin levels, establishing that Hcrt-r2 is required for drug-induced changes in Hcrt peptide levels in vivo. | PMID:21525270 | The Journal of neuroscience : the official journal of the Society for Neuroscience |
| 2006 | Medium | Autoantibodies against the hypocretin (HCRT) peptide itself were detected in 3 of 181 narcolepsy patients using a radioligand binding assay, and autoantibodies against hypocretin receptors (Hcrtrl and Hcrtr2) were detected in small subsets of narcolepsy patients and controls. However, these autoantibodies did not correlate with HLA haplotype, cataplexy, or sleepiness scores, providing no support for autoantibody-mediated dysfunction of the hypocretin system as the primary pathophysiological mechanism of narcolepsy. | PMID:16774153 | Sleep |
| 2022 | Medium | Embryonic ethanol exposure induces ectopic Hcrt (hypocretin/orexin) neurons outside the hypothalamus (in nucleus accumbens core and ventromedial caudate putamen in rats; anterior to hypothalamus in zebrafish). Laser ablation of these ectopic Hcrt neurons blocked ethanol-induced behavioral disturbances (increased anxiety and locomotor activity), establishing that ectopic Hcrt neurons are functional and contribute to alcohol-related behavioral effects. | PMID:36301208 | Addiction biology |
| 2009 | High | EMPA (N-ethyl-2-[(6-methoxy-pyridin-3-yl)-(toluene-2-sulphonyl)-amino]-N-pyridin-3-ylmethyl-acetamide) is a high-affinity, selective, competitive antagonist of the OX2 (HCRT receptor 2) receptor with KD ~1.1 nM at human OX2 receptors. EMPA competitively antagonized orexin-A- and orexin-B-evoked inositol phosphate accumulation at hOX2 receptors (pA2 ~8.6–8.8) and reversed orexin-B agonist-induced hyperlocomotion in mice and reduced spontaneous locomotor activity in rats in vivo. | PMID:19751316 | British journal of pharmacology |
| 2022 | Low | Sequencing of HCRT, HCRTR1, and HCRTR2 exons in 16 ROHHAD (Rapid-onset Obesity with Hypothalamic dysfunction, Hypoventilation, and Autonomic Dysregulation) patients revealed no rare or novel mutations, establishing that ROHHAD is highly unlikely to be caused by coding mutations in the hypocretin signaling genes. | PMID:26555080 | Respiratory physiology & neurobiology |
| 2022 | Medium | CD4+ T cells in narcolepsy type 1 patients show reactivity to DQ0602-presented amidated C-terminal HCRT peptide (HCRTNH2). Testing of 709 TCRs from HCRTNH2-reactive T cells showed that only ~11% were functionally activated by their ligand, compared to ~50% for influenza peptides. TCR CDR3αβ sequence analysis showed clustering by antigen response but no cross-peptide class reactivity between HCRT and influenza peptides, providing evidence against molecular mimicry between HCRT and pandemic H1N1 flu antigens as a mechanism of narcolepsy. | PMID:35914171 | Proceedings of the National Academy of Sciences of the United States of America |

## Citations

- PMID:16774153
- PMID:19751316
- PMID:21525270
- PMID:26555080
- PMID:35914171
- PMID:36301208
