# glr-1 (worm, UniProtKB:P34299) — Research & Curation Notes

## Core picture
- GLR-1 is a pore-forming AMPA-type iGluR subunit [PMID:7477293 "glr-1 encodes a potential glutamate receptor in the nematode Caenorhabditis elegans which is most similar to vertebrae AMPA-type ionotropic glutamate receptors."], acting with GLR-2 and auxiliary SOL-1/SOL-2 at postsynaptic membranes [PMID:9753322 "GLR-1 glutamate receptors are localized to postsynaptic elements of central synapses"].
- Direct glutamate-gated currents: [PMID:16418277 "mutant variants of GLR-1 with altered gating partially restore glutamate-gated current"]; [PMID:22958824 "In sol-2 mutants, behaviors dependent on glutamatergic transmission are disrupted, GLR-1-mediated currents are diminished"].
- Trafficking regulation (ubiquitin/USP-46, LIN-10, RAB-10, RAB-6.2/retromer, CNI-1 ER export, hypoxia) explains the many ER/perikaryon/recycling-endosome/dendrite location rows: real pools, kept non-core; core locations are postsynaptic membrane, postsynaptic density membrane and plasma membrane. Root ER rows kept as-is (not MODIFYed) per organelle policy, with perinuclear ER IDA as sub-compartment detail.

## Key curation calls
- IBA node PTN001826301 spans AMPA/kainate/NMDA iGluRs and transfers only general terms (glutamate receptor activity TOO_GENERAL beside AMPA GO:0004971; plasma membrane, PSD membrane, glutamatergic transmission, transmitter-gated channel ACCEPT; modulation of chemical synaptic transmission KEEP_AS_NON_CORE). No AMPA-specific IBA over-transfer; AMPA activity rests on ISS cloning paper corroborated by direct current recordings. No phylo run (no IBA REMOVE/MODIFY; .cache/panther_release absent in this checkout).
- Bare protein binding IPI x2 REMOVE per policy; enzyme binding (USP-46 substrate) KEEP_AS_NON_CORE.
- GO:0050913 sensory perception of bitter taste (IMP PMID:14988722) REMOVE: paper found glr-1 quinine response not significantly different from wild type [PMID:14988722 "the response observed in glr-1 mutants, although slightly reduced, was not significantly different from that of wild type"]; source defect recorded (WORMBASE, PROBABLE, DELETE_ROW).
- GO:0007600 sensory perception (IEA/ARBA) MARK_AS_OVER_ANNOTATED: GLR-1 relays sensory input in interneurons downstream of ASH, it does not perform sensory perception.
- Behavioral rows (learning, habituation, memory, feeding search, locomotion regulation, mechanical/osmotic responses) KEEP_AS_NON_CORE as circuit-level readouts of core synaptic function.
- WormBase description and UniProt record verified accurate.
