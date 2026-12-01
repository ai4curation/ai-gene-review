# Curation Notes: Human `CTNND2` (`UniProtKB:Q9UQB3`, `PANTHER:PTHR10372:SF9`)

## 1. Identity, Domain Architecture & Verified Sequence Coordinates
- **Protein**: Catenin delta-2 (also known as Neural plakophilin-related armadillo repeat protein, NPRAP, or Neurojungin), `UniProtKB:Q9UQB3` (`sv: 3`, 1225 aa; chromosomal locus 5p15.2, Cri-du-chat critical region, `PMID:25807484`).
- **Clade**: Member of the vertebrate **p120-catenin / delta-catenin adherens-junction and synaptic clade** of `PANTHER:PTHR10372` (`SF9` `CTNND2`), closely paralogous to `ARVCF` (`SF5`) and `PKP4`/`p0071` (`SF8`), with which it shares both the continuous nine-armadillo-repeat classical-cadherin JMD-binding superhelix and an extreme C-terminal class I PDZ-binding motif (`1222-DSWV-1225`).
- **Verified Canonical Coordinates (`Q9UQB3` `sv: 3`, 1225 aa)**:
  - **Asn569** (`566-VQSNAAA-572`): ARM1 polar JMD-cap residue homologous to `CTNND1` (`O60716`) Asn385 (`PANTHER:PTHR10372#arm1_classical_jmd_cap_n385`).
  - **Lys585** (`582-NKIKAEI-588`): ARM1 H3 electrostatic JMD-groove residue homologous to `CTNND1` (`O60716`) Lys401 (`PANTHER:PTHR10372#arm1_jmd_salt_bridge_k401`, `PMID:20371349`).
  - **Asn663** (`660-VLWNLSS-666`): ARM3 H3 turn-cradle asparagine homologous to `CTNND1` (`O60716`) Asn478 (`PANTHER:PTHR10372#arm3_jmd_turn_cradle_n478`, `PMID:20371349`).
  - **Glu1044** (`1041-STIERDR-1047`): Conserved C-terminal acidic residue mutated to lysine (`p.Glu1044Lys`) in familial cortical myoclonic tremor with epilepsy type 3 (FCMTE3, `PMID:29127138`).
  - **Thr1056** (`1053-SSRTPSI-1059`): Canonical human GSK-3alpha/GSK-3beta phosphorylation site regulating ubiquitin-proteasome turnover of delta-catenin (corresponds to mouse `O35927` Thr1078 assayed in Oh et al. 2009 `PMID:19706605`).
  - **1222-DSWV-1225** (`Trp1224` within `1221-PDSWV-1225`): Extreme C-terminal class I PDZ-binding motif (`PANTHER:PTHR10372#cterm_class1_pdz_motif_trp`) that directly binds PDZ-domain scaffolds including Erbin (`ERBIN`, `PMID:11821434`), FRMPD2 (`PMID:19706687`), PSD-95 (`DLG4`, `PMID:24550280`, `PMID:30126976`), SAP97 (`DLG1`, `PMID:24550280`), Chapsyn-110 (`DLG2`, `PMID:30126976`), and Magi/Shank/Scribble/SNX27 PDZ domains (`PMID:24550280`, `PMID:36115835`).

## 2. Core Biological Functions & Synaptic / Disease Literature
1. **Classical-Cadherin Juxtamembrane-Domain Binding at Neural Adherens & Synaptic Junctions**:
   - Originally identified as a presenilin-1 interacting neural catenin (`PMID:9223106`, `PMID:9342840`), `CTNND2` binds the cytoplasmic juxtamembrane domain of classical cadherins (especially N-cadherin `CDH2` and E-cadherin `CDH1`) at neural adherens junctions and dendritic spines (`PMID:10413599`, `PMID:11821434`, `PMID:20371349`, `PMID:25807484`).
2. **Postsynaptic PDZ-Domain Scaffolding & Dendritic Spine Morphogenesis**:
   - Through its extreme C-terminal `1222-DSWV-1225` class I PDZ ligand, `CTNND2` couples the cadherin-catenin adhesion complex to postsynaptic density PDZ scaffolds (`DLG4`/PSD-95, `DLG1`, `DLG2`, `ERBIN`, `SHANK1`, `SCRIB`, `FRMPD2`; `PMID:11821434`, `PMID:19706687`, `PMID:24550280`, `PMID:30126976`, `PMID:36115835`).
   - Turner et al. 2015 (`PMID:25807484`) identified deleterious missense and copy-number variants in `CTNND2` in female-enriched severe autism and Cri-du-chat syndrome, demonstrating that loss of `CTNND2` reduces hippocampal dendritic spine density and disrupts excitatory synapse organization (`GO:0060997`, `GO:0050808`), corroborated in mouse cortex by `PMID:39352808`.
3. **Peripheral / Non-Core Signaling Roles**:
   - Phosphorylated by `GSK3A`/`GSK3B` at Thr1056 (mouse Thr1078) to promote proteasomal turnover and modulate beta-catenin/LEF1 canonical Wnt transcriptional activity (`PMID:19706605`, `PMID:20623542`, `PMID:25807484`).
   - Interacts in neuronal soma (`GO:0043204` `perikaryon`) with dynamin-2 (`DNM2`, `PMID:22022388`) and in non-neuronal assays with `CCDC85B`/DIPA (`PMID:25009281`) and `HTRA1` (`PMID:21622153`).

## 3. Audit of `CTNND2-deep-research-affinage.md`
- **Metadata**: `provider: affinage`, `source_url: https://affinage.wi.mit.edu/api/gene/CTNND2`, `faith_pct: 100.0`, `n_discoveries: 15`, `citation_count: 14`.
- **Strengths**: Accurately captures neural enrichment, N-cadherin / beta-catenin junctional interactions (`PMID:10413599`, `PMID:20623542`), GSK-3beta phosphorylation (`PMID:19706605`), FCMTE3 `p.Glu1044Lys` (`PMID:29127138`), and glutamatergic dendritic-spine regulation (`PMID:39352808`).
- **Defects & Limitations Recorded in `references[].reference_review`**:
  1. **Uncited Preprint Row (`source_defects`: `WRONG_STATEMENT` / `CHECK`)**: Includes a 2025 `bioRxiv (preprint)` table row (`G34S` missense / haploinsufficiency) with `PMIDs: —` (no PMID or DOI), rendering that claim unverifiable.
  2. **Coarse `goslim_generic` Grounding (noted in `review_notes`)**: Because Affinage restricts GO grounding to `goslim_generic` by design, its `localization` lists only `GO:0005886 plasma membrane, GO:0005634 nucleus, GO:0005829 cytosol` rather than specific terms (`GO:0014069` `postsynaptic density`, `GO:0030425` `dendrite`, `GO:0005912` `adherens junction`, `GO:0045296` `cadherin binding`, `GO:0030165` `PDZ domain binding`).
  3. **Literature Retrieval Gaps & Unflagged Cross-Species Mixing (noted in `review_notes`)**: Omits Turner et al. 2015 *Nature* (`PMID:25807484`, severe autism / Cri-du-chat dendritic spine study) and Laura et al. 2002 (`PMID:11821434`, discovery of the `-DSWV` Erbin PDZ interaction), and blends mouse, rat, and zebrafish experiments into human narrative without organism tags.
