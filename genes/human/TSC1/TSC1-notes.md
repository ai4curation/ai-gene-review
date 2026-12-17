# TSC1 manual review notes

Perplexity deep research was unavailable on 2026-12-07, so this family was reviewed from the cached GOA rows, UniProt entry, Reactome records, PANTHER metadata, and primary publication caches.

## Core function

- TSC1 is the non-catalytic scaffold/stabilizing subunit of the TSC-TBC complex with TSC2 and TBC1D7. The human complex has 2:2:1 TSC1:TSC2:TBC1D7 stoichiometry and cradles the catalytic TSC2 GAP domains [PMID:33436626].
- The TSC complex represses canonical mTORC1 signaling by acting as a Rheb GAP through TSC2, converting Rheb-GTP toward inactive Rheb-GDP. TSC1 itself does not supply the GAP domain, so no direct GTPase activator molecular-function row should be added to TSC1 [PMID:12906785, PMID:22795129, PMID:33436626].
- The current spatial model is lysosomal-surface recruitment of the TSC complex when growth signals are low, with insulin/AKT signaling driving dissociation of the complex to the cytosol [PMID:24529379].
- TSC1 is also a direct HSP90 co-chaperone: the TSC1 C-terminal domain binds the HSP90 middle domain, inhibits HSP90 ATPase activity, competes with AHSA1/Aha1, and facilitates HSP90-mediated folding of kinase and non-kinase clients including TSC2 [PMID:29127155].

## Secondary and weak rows

- The older ERM/focal-adhesion paper supports a non-core TSC1 branch in cell-matrix adhesion, focal-adhesion assembly and Rho activation, but the repository cache is abstract-only. The abstract does not verify the exact actin filament, cell cortex and lamellipodium localization rows, so those exact CC rows are left undecided rather than accepted from a mismatched quote [PMID:10806479].
- Hamartin over-expression can stabilize tuberin/TSC2 and inhibit proliferation or G1 progression; these growth and cell-cycle annotations are consequences of the TSC-TBC/mTORC1 axis rather than a second molecular function [PMID:10915759, PMID:11175345].
- The rat ISS rows from ParkinsonsUK-UCL do not carry the source paper in GOA. They are left undecided where the human evidence in hand does not establish the exact term. The negative-regulation-of-macroautophagy row conflicts with the accepted TSC/mTORC1 axis and is removed.
- The Reactome plasma-membrane rows are an older over-specific spatial model. The cached primary literature and UniProt synthesis support a cytosolic pool and lysosomal-membrane recruitment rather than stable plasma-membrane localization.
- All bare `GO:0005515 protein binding` rows were kept one-for-one and marked `REMOVE` under the local protein-binding policy; TSC1's informative interactions are represented by the TSC1-TSC2 complex, HSP90/HSP70 binding, TBC1D7 complex membership, and the HSP90 chaperone complex rather than by bare binding rows.
