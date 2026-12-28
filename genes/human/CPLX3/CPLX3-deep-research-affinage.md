---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CPLX3
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q8WVH0
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for CPLX3 (human)

## Current model (mechanistic narrative)

CPLX3 (Complexin 3) is a ribbon-synapse-specific SNARE-regulatory protein that controls calcium-dependent neurotransmitter release in the retina [PMID:19386896, PMID:27239031]. Through its SNARE-binding domain it acts as a dual-function regulator: it clamps the SNARE complex to suppress spontaneous synaptic vesicle fusion in the absence of calcium while simultaneously facilitating fast, phasic Ca2+-evoked release at ribbon synapses [PMID:25740533]. Consistent with this clamp activity, CPLX3 directly inhibits membrane fusion mediated by syntaxin3B-containing SNARE complexes in a dose-dependent manner in reconstituted assays [PMID:37892145]. At the circuit level, loss of CPLX3 attenuates fast nanodomain-coupled transmission while enhancing slower global-Ca2+-dependent and asynchronous release, shifting release kinetics and reducing retinal ganglion cell output [PMID:27239031], and combined loss with CPLX4 disorganizes the outer plexiform layer, producing free-floating ribbons, aberrant transmitter release, and impaired vision [PMID:19386896]. CPLX3 expression at cone pedicles is under circadian control, with cone-specific Bmal1 deletion reducing CPLX3 protein and abolishing its day/night oscillation [PMID:32783205].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-9909396 Circadian clock
- **partners:** STX3
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | Cplx3 and Cplx4 are specifically localized to retinal ribbon synapses (as opposed to conventional synapses), and their combined loss leads to disorganized outer plexiform layer with spherical free-floating ribbons, aberrant transmitter release, and perturbed vision, demonstrating they are essential regulators of SNARE-mediated synaptic vesicle fusion at retinal ribbon synapses. | PMID:19386896 | Journal of cell science |
| 2015 | High | The SNARE-binding domain of Cplx3 acts as a brake on the SNARE complex to prevent spontaneous vesicle fusion in the absence of calcium, while simultaneously facilitating evoked release triggered by calcium channel opening at ribbon synapses of ON bipolar neurons. Interfering with the Cplx3–SNARE interaction via an inhibitory peptide increased spontaneous fusion, partially depleted reserve vesicles, and reduced evoked fusion without altering the number of ribbon-associated vesicles. | PMID:25740533 | The Journal of neuroscience |
| 2016 | High | Cplx3 knockout in mouse retina strongly attenuates fast, phasic Ca2+-dependent transmission at rod bipolar→AII amacrine synapses (dependent on Ca2+ nanodomains) while enhancing slower Ca2+-dependent transmission (dependent on global intraterminal Ca2+), and coordinated multivesicular release persists but is slowed. Loss of Cplx3 increases asynchronous release at light offset, suppressing retinal ganglion cell output, demonstrating that Cplx3 modulates the SNARE complex to control release kinetics and circuit gain. | PMID:27239031 | Cell reports |
| 2020 | Medium | CPLX3 expression at cone pedicles is regulated by the cone circadian clock via BMAL1: cone-specific Bmal1 knockout reduces CPLX3 protein twofold and abolishes its day/night oscillation (normally higher during the day, lower at night). In silico analysis identified four potential BMAL1:CLOCK binding sites upstream of Cplx3 exon 1 (none upstream of Cplx4 exon 1), suggesting transcriptional regulation by the clock mechanism. | PMID:32783205 | The Journal of comparative neurology |
| 2023 | High | Retinal-specific complexins Cpx III (Cplx3) and Cpx IV inhibit membrane fusion mediated by syntaxin3B-containing SNARE complexes in a dose-dependent manner, as demonstrated in a well-controlled in vitro fusion assay, establishing direct inhibition of the syntaxin3B SNARE machinery as a mechanistic function of Cplx3. | PMID:37892145 | Biomolecules |
| 2025 | Low | CPLX3, a SNARE regulator, is uniquely expressed in alpha-motor neurons of the spinal cord and is commonly downregulated across all ALS types (C9orf72, SOD1, and sporadic ALS), implicating disrupted SNARE regulation in motor neuron pathology. | PMID:bio_10.1101_2025.08.26.672029 | bioRxiv |

## Citations

- PMID:19386896
- PMID:25740533
- PMID:27239031
- PMID:32783205
- PMID:37892145
- PMID:bio_10.1101_2025.08.26.672029
