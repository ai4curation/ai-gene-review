# HCN3 curation notes

Automated deep research was unavailable for the HCN batch on 2026-11-29, so this review was assembled from the cached UniProt record, GOA-seeded HCN3 papers, the 2024 full-text HCN3 structure paper, Reactome summaries, and PTHR45689 PAINT.

## Core function

Human HCN3 is a plasma-membrane hyperpolarization-activated channel that conducts both potassium and sodium. Stieber et al. cloned HCN3 from human brain and showed that overexpressed human HCN3 in HEK293 cells formed a functional channel with slow activation, a reversal potential of -20.5 mV, and a Na+/K+ permeability ratio of 0.3 [PMID:16043489]. They also showed that, unlike HCN1, HCN2, and HCN4, human HCN3 was not modulated by intracellular cAMP, so cAMP-response annotations should not be retained for HCN3 even though the protein retains a cyclic nucleotide-binding domain.

Li et al. purified full-length human HCN3 and solved apo and cAMP-bound cryo-EM structures. HCN3 forms a fourfold symmetric tetramer with the canonical HCN three-layer architecture and a six-transmembrane bundle around the ion selectivity filter [PMID:38636662].

## Family and propagation

PTHR45689 PAINT places HCN channel complex membership and the common Na+/K+ channel conductance at PTN002904362. It places axon and dendrite localization at PTN001613019 based on rodent seeds. No PAINT loss applies to HCN3. The channel and HCN-complex rows are retained; neuronal localization is left at the broad axon/dendrite level from PAINT unless precise human evidence is available.

## Curation decisions

- HCN3 keeps the sodium and potassium channel rows because it conducts both ions.
- The positive ComplexPortal `GO:0071320` cellular response to cAMP row is removed, but the negated
  UniProt `GO:0071320` row is accepted: Stieber et al. established the absence of intracellular
  cAMP modulation in human HCN3.
- The HCN3 `GO:0098855` IPI row is retained on the basis of the 2024 full-length human HCN3 tetramer structure; the older cross-species SHANK3 interaction supports an HCN neuronal scaffold but is not needed to prove HCN3 complex membership.
