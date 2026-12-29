# HCN2 curation notes

Deep research via Falcon with a Perplexity-lite fallback was attempted on 2026-11-29 in the HCN family batch and failed because those providers were unavailable in this runtime. This review is based on the cached UniProt record, GOA-seeded primary publications, Reactome summaries, and the PTHR45689 PAINT slice.

## Core function

HCN2 is a plasma-membrane pore-forming HCN subunit that conducts sodium and potassium as a hyperpolarization-activated cation channel and is strongly potentiated by cAMP. Ludwig et al. cloned human HCN2 from a human heart cDNA library; when expressed in HEK293 cells, HCN2 generated hyperpolarization-activated cation currents with the hallmark features of native If [PMID:10228147]. The C-terminal domain tetramerization study explains that cAMP shifts activation of HCN2 and HCN4 much more strongly than HCN1 and that ligand-induced cyclic-nucleotide-binding-domain tetramerization relieves tonic pore inhibition [PMID:22006928].

The UniProt record records HCN2 as a homotetramer that can also heterotetramerize with HCN1 and form a 4:4 complex with the accessory protein PEX5L by similarity. Human interaction datasets identify many PDZ-domain proteins as HCN2 interactors, consistent with a regulatory and scaffolding role for the cytosolic C terminus, but those interactions should not be collapsed into generic protein binding as a retained GO function.

## Family and propagation

PTHR45689 PAINT places the shared channel molecular functions and ion-transport processes at PTN002904362 and places axon/dendrite localization at PTN001613019. No PAINT loss lies on the human HCN2 lineage. The PAINT activity assertions are well matched to HCN2, but kidney ammonium transport, hormone/aldosterone responses, and precise neuronal compartment annotations require more target-specific evidence than was available in the cached HCN2 publications.

## Curation decisions

- Sodium-channel and potassium-channel activities are kept because HCN2 conducts both Na+ and K+ through a voltage-dependent gate; the GO channel terms do not imply ion selectivity.
- `GO:0005222` intracellularly cAMP-activated cation channel activity is kept for HCN2 and HCN4, and also for weakly cAMP-modulated HCN1, but is not propagated to HCN3.
- `GO:0072488` ammonium transmembrane transport is left non-core: UniProt treats the HCN2 ammonium conductance as a by-similarity secondary permeability, not as the defining current.
- Bare `GO:0005515` rows are removed; HCN2 scaffold interactions should be represented by specific terms, not by generic protein binding.
