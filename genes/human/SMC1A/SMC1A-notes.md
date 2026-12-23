# SMC1A manual review notes

Perplexity-lite deep research was unavailable in this runtime, including on a 2026-12-03 retry, so this review is based on the seeded UniProt, GOA, PAINT, Reactome and publication caches.

SMC1A is the mitotic SMC1 paralog of cohesin. UniProt summarizes it as a central cohesin subunit required for sister-chromatid cohesion after DNA replication, and its subunit section records the SMC1A-SMC3 hinge heterodimer linked by RAD21 and STAG1/STAG2 in somatic cohesin. Losada et al. 2000 purified two human 14S cohesin complexes that contain SMC1, SMC3, SCC1/RAD21 and either SA1/STAG1 or SA2/STAG2 [PMID:11076961].

Human SMC1A localizes to chromatin, chromosome arms, kinetochores and centromeres in a cell-cycle-dependent way. The Gregson et al. kinetochore paper supports kinetochore and centromere rows from its abstract-only cache [PMID:12199140]. Gregson et al. 2001 supports the spindle-pole and nuclear-matrix rows, but those are not the core cohesin function [PMID:11590136].

The DNA-damage/checkpoint rows rest mostly on Yazdi et al. 2002, which places SMC1 downstream of ATM/NBS1 and BRCA1 after ionizing radiation [PMID:11877377]. That is represented as a secondary SMC1A core function, distinct from its primary ATP-dependent cohesin-ring role.

High-throughput IntAct/BioPlex/OpenCell interaction rows for bare `GO:0005515` were left one-per-GOA-row and removed under the project protein-binding policy. Specific heterodimerization with SMC3 was kept through `GO:0046982`.
