# Q4PLZ3 / Tctp review notes

Automated deep research

- `just deep-research IXOSC Q4PLZ3 --provider perplexity` was attempted on 2026-12-10 but the installed `deep-research-client` listed only `claude_code` as an available provider and exited before writing `Q4PLZ3-deep-research-perplexity.md`.
- `just fetch-gene-pmids IXOSC Q4PLZ3` found no PMIDs in the seeded GOA rows because all six annotations are PAINT or electronic GO_REF rows.

Functional evidence

- Q4PLZ3 is the *I. scapularis* Swiss-Prot TCTP entry and was sequenced from salivary-gland cDNA in PMID:16431279, but that catalog did not assay the protein's calcium binding, localization, autophagy or apoptotic-signaling functions.
- The accepted calcium-binding rows are based on PAINT/TreeGrafter placement in the conserved TCTP family and direct assays of human TPT1 (PMID:15162379, PMID:15958728), rat TCTP (PMID:11156187) and *Plasmodium falciparum* TCTP (PMID:10535309).
- UniProt and TreeGrafter place Q4PLZ3 in `PTHR11991:SF0`, while the nearest human calcium-binding and anti-apoptotic seed P13693 is in `PTHR11991:SF9` in the PANTHER 19.0 tree. That subfamily mismatch was treated as PANTHER release-local bookkeeping rather than contrary biology because both leaves still belong to the conserved TCTP family.
- The UniProt `CC FUNCTION` line predicts both calcium binding and microtubule stabilization from orthology. This review carried only the calcium-binding half into GO curation because no tick paper assays microtubule binding or stabilization, and `just phylo IXOSC Q4PLZ3` found PAINT propagation for calcium, cytosol, autophagy and apoptotic signaling but no tubulin-binding or microtubule-stabilization row.
- The accepted cytosol row is supported by PAINT at the eukaryotic root and by cytosolic yeast Mmi1/TCTP (PMID:31936125); the broader GO:0005737 cytoplasm row was marked `TOO_GENERAL`.
- The negative-regulation rows were kept as non-core propagated regulatory outputs: yeast and *Dictyostelium* support negative regulation of induced autophagy (PMID:31936125, PMID:39753197), while the human TPT1 seed supports negative regulation of p53/Bax and Mcl-1-dependent apoptotic signaling (PMID:21795694, PMID:15798198).
- No direct functional assay of Ixodes scapularis Q4PLZ3/Tctp was found; all accepted or kept rows were treated as conserved TCTP-family inferences from PAINT, UniProt or TreeGrafter.

PAINT

- `just phylo IXOSC Q4PLZ3` placed Q4PLZ3 in the canonical `PTHR11991:SF0` subfamily and resolved all four IBA rows in the PANTHER19 TCTP tree.
- `just paint-losses IXOSC Q4PLZ3` reported no IRD or IKR loss on the Q4PLZ3 lineage.
