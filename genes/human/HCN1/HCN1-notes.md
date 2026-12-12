# HCN1 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on 2026-11-29 but neither provider was available in this runtime. This review is therefore based on the cached UniProt record, the GOA-seeded primary publications, Reactome summaries, and the PTHR45689 PAINT slice.

## Core function

HCN1 is a plasma-membrane HCN-family pore-forming subunit that assembles as a tetrameric channel and conducts both sodium and potassium in response to membrane hyperpolarization, with a comparatively weak positive modulation by cAMP. Gill et al. heterologously expressed human HCN1 in mammalian cells and recorded slow, noninactivating inward currents activated by membrane hyperpolarization; intracellular cAMP and extracellular potassium enhanced aspects of the current [PMID:15351778]. The 2017 cryo-EM paper solved human HCN1 structures without and with cAMP, observed a fourfold symmetric pore, and explained how the selectivity filter permits both Na+ and K+ [PMID:28086084].

HCN1 contributes to neuronal Ih currents and excitability. Santoro et al. initially cloned BCNG-1/HCN1 from mouse brain with the N-src SH3 domain and localized the protein to dendrites or axon terminals in specific neuron types [PMID:9405696]. Yi et al. showed that SHANK3 loss in engineered human neurons impaired Ih currents and that SHANK3 interacted with HCN proteins, supporting a scaffolded neuronal HCN-channel pool [PMID:26966193].

## Family and propagation

PTHR45689 PAINT asserts the shared HCN channel complex, voltage-gated potassium channel activity, regulation of membrane depolarization, sodium ion transmembrane transport, and potassium ion transmembrane transport at PTN002904362, seeded by the four human HCN channels plus mouse/rat Hcn channels as appropriate. No PAINT IRD or IKR loss lies on the human HCN1 lineage. The PAINT axon and dendrite assertions sit at PTN001613019 and are seeded from rodent HCN1/HCN2/HCN3/HCN4 annotations; they are plausible for neuronal HCN1, but several narrower electronic localization calls to dendrite membrane, dendritic shaft, apical dendrite, postsynaptic membrane, and presynaptic active-zone membrane need primary evidence for the precise structure.

## Curation decisions

- The sodium-channel and potassium-channel activity rows are retained as conductance claims. The HCN pore conducts both ions; the GO channel terms do not require selectivity.
- The potassium ion import rows are modified to direction-neutral potassium ion transmembrane transport. The electrophysiology establishes potassium permeability, while the exact K+ direction depends on the ionic gradient and membrane potential.
- Bare `GO:0005515` protein-binding rows are removed under the project protein-binding policy, even when the physical interaction itself is real.
- Mouse/rat behavioral or stimulus-response transfers such as maternal behavior, response to L-glutamate, and cellular response to interferon-beta were not treated as direct HCN1 participation in those processes.
