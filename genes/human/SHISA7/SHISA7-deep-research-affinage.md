---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SHISA7
affinage_run_date: 2026-06-10T07:46:31
uniprot_accession: A6NL88
self_evaluation_pairwise: win
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SHISA7 (human)

## Current model (mechanistic narrative)

SHISA7 is a single-pass transmembrane auxiliary subunit that regulates both inhibitory and excitatory neurotransmitter receptors at hippocampal synapses, shaping receptor trafficking, channel kinetics, and synaptic plasticity [PMID:31601770, PMID:29199957]. At GABAergic synapses it physically associates with GABAA receptors, controls their synaptic abundance, accelerates channel deactivation, and potentiates the action of benzodiazepines such as diazepam; genetic deletion selectively impairs GABAergic transmission and blunts diazepam effects [PMID:31601770]. Mechanistically, SHISA7 accelerates GABAAR deactivation by reducing the frequency of channel openings and shortening burst duration and intra-burst open probability without altering single-channel conductance, governing the transition kinetics between closed and open states [PMID:36216503]. In parallel, SHISA7 interacts with synaptic AMPA receptors and speeds their deactivation without changing surface AMPAR levels, and its loss reduces LTP induction and maintenance and produces a contextual fear memory deficit [PMID:29199957]. SHISA7 function is gated by PKA-mediated phosphorylation at serine 405, which is required for α5-GABAAR exocytosis driving tonic inhibition, for activity-dependent homeostatic potentiation of tonic inhibition, and for sleep/wake oscillations of tonic inhibition [PMID:33761345]; a phospho-deficient S405 knock-in reduces α1/α2/α5-GABAAR surface expression, abolishes inhibitory LTP, and causes hyperactivity, increased grooming, and impaired sleep homeostasis [PMID:35534528]. SHISA7 is also functionally required in vivo for the behavioral effects of GABAAR-targeting drugs, including ethanol, alprazolam, and pentobarbital, and modulates heroin-seeking behavior through receptor complexes in the orbitofrontal cortex [PMID:39725299, PMID:41242192].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-9609507 Protein localization
- **partners:** GABRA5, GABRA2, GABRA1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | High | Shisa7 (CKAMP59) physically interacts with synaptic AMPARs in mouse hippocampus. Shisa7 gene deletion results in faster AMPAR deactivation kinetics in CA1 synapses without affecting synaptic AMPAR expression levels. Shisa7 KO mice show reduced induction and maintenance of LTP and a specific deficit in contextual fear memory, establishing Shisa7 as a bona fide AMPAR auxiliary protein controlling channel kinetics and synaptic plasticity. | PMID:29199957 | eLife |
| 2019 | High | Shisa7 localizes at GABAergic inhibitory synapses and physically interacts with GABAA receptors (GABAARs). Shisa7 controls GABAAR abundance at synapses, speeds up channel deactivation kinetics, and potently enhances the action of diazepam (a benzodiazepine) on GABAARs. Genetic deletion of Shisa7 in mice selectively impairs GABAergic transmission and diminishes diazepam effects, establishing Shisa7 as a GABAAR auxiliary subunit regulating trafficking, function, and pharmacology. | PMID:31601770 | Science |
| 2021 | High | Shisa7 is critical for α5-GABAAR-mediated tonic inhibition in hippocampal neurons by controlling α5-GABAAR exocytosis. Protein kinase A (PKA) phosphorylates Shisa7 at serine 405 (S405), and this phosphorylation is required for Shisa7's regulation of tonic inhibition. Shisa7 is also required for activity-dependent homeostatic potentiation of tonic inhibition and for sleep/wake cycle oscillations of tonic inhibition in young adult mice. | PMID:33761345 | Cell Reports |
| 2022 | High | Phospho-deficient knock-in (KI) mutation at Shisa7 S405 diminishes α2-GABAAR trafficking in heterologous cells and reduces α1/α2/α5-GABAAR surface expression and GABAergic inhibition in hippocampal neurons. KI mice also show abolished chemically induced inhibitory LTP and display hyperactivity, increased grooming, and impaired sleep homeostasis, linking Shisa7 S405 phosphorylation to GABAAR trafficking, inhibitory synaptic plasticity, and neurodevelopmental behavior. | PMID:35534528 | Neuropsychopharmacology |
| 2022 | High | Shisa7 modulates GABAAR single-channel gating kinetics: it reduces the frequency of receptor openings and decreases burst duration and open probability within bursts without changing channel slope conductance. Kinetic analysis and macroscopic simulations demonstrate that Shisa7 accelerates GABAAR deactivation by governing transition times between closed and open states during gating. | PMID:36216503 | The Journal of Neuroscience |
| 2024 | Medium | In the rat orbitofrontal cortex (OFC), Shisa7 overexpression augments heroin-seeking behavior and impairs behavioral updating. Co-immunoprecipitation/mass spectrometry from rat OFC showed that Shisa7 forms protein complexes with glutamatergic and GABAergic receptor subunits, and heroin exposure influences this Shisa7-receptor binding. | PMID:39725299 | Biological Psychiatry |
| 2025 | Medium | Shisa7 knockdown in rats attenuates the discriminative-stimulus effects of ethanol, alprazolam, and pentobarbital (all positive allosteric modulators of GABAARs) and decreases ethanol's reinforcing effects (reduced intake and dose), demonstrating that Shisa7 is functionally required for GABAAR-mediated drug effects in vivo. | PMID:41242192 | The Journal of Pharmacology and Experimental Therapeutics |

## Citations

- PMID:29199957
- PMID:31601770
- PMID:33761345
- PMID:35534528
- PMID:36216503
- PMID:39725299
- PMID:41242192
