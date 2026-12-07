# HCN4 curation notes

Falcon plus Perplexity-lite deep research failed for the HCN batch on 2026-11-29 because only the unavailable `claude_code` provider was configured. This HCN4 review is therefore based on UniProt, GOA-seeded literature, Reactome summaries, and PAINT.

## Core function

HCN4 is the dominant cardiac HCN isoform and a plasma-membrane pore-forming subunit of the hyperpolarization-activated sodium/potassium current that drives sinoatrial pacemaking. Ludwig et al. cloned human HCN4 from a heart cDNA library and showed that the channel generated hyperpolarization-activated cation currents in HEK293 cells [PMID:10228147]. Seifert et al. independently characterized human HCN4 as a slow HCN channel in which cAMP shifted half-maximal activation to more positive voltages [PMID:10430953].

The clinical HCN4 sinus-node papers support the pacemaker role. Schulze-Bahr et al. identified an HCN4 truncation in idiopathic sinus-node dysfunction; the mutant reached the membrane but mediated If-like currents that no longer responded to increased cellular cAMP and had a dominant-negative effect on wild-type subunits [PMID:12750403]. Milanesi et al. found an HCN4 mutation near the cAMP-binding site in familial sinus bradycardia and showed that the mutant channels were activated at more negative voltages than wild type, reducing inward diastolic current [PMID:16407510].

## Family and propagation

PTHR45689 PAINT has no losses on the HCN4 lineage. Its PTN002904362 node captures the shared HCN Na+/K+ channel conductance and HCN channel complex, while PTN001613019 captures broad axon/dendrite localization seeded by vertebrate HCN data. The channel rows are sound for HCN4; several precise process and compartment transfers are reviewed as peripheral or unresolved when the cached paper is a broad review or only records heterologous trafficking of a disease mutant.

## Curation decisions

- The sodium-channel and potassium-channel terms are kept as conductance terms and not as claims of Na+ or K+ selectivity.
- HCN4-specific sinoatrial-node action-potential rows are retained where the evidence addresses the channel's contribution to pacemaker If.
- `GO:0048471` perinuclear region of cytoplasm is marked over-annotated because the cited disease-mutant trafficking assay supports membrane integration of HCN4-573X, not a native core perinuclear function.
- Bare protein-binding rows are removed under the generic protein-binding policy.
