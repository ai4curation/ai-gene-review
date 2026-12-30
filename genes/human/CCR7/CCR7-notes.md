# CCR7 (C-C chemokine receptor type 7; EBI1, BLR2, CD197) curation notes

- UniProtKB: P32248 (378 aa; class A GPCR, 7 TM helices; extracellular N-terminus 25-59)
- PANTHER: PTHR10489 (CELL ADHESION MOLECULE) / PTHR10489:SF635 (C-C CHEMOKINE RECEPTOR TYPE 7)
- MF terms (verified in OLS / local GO build): GO:0038117 C-C motif chemokine 19 receptor activity,
  GO:0038121 C-C motif chemokine 21 receptor activity (both children of GO:0016493 C-C chemokine receptor
  activity); ligand binding terms GO:0035757 / GO:0035758.
- Pathway terms: GO:0038119 CCL19-activated and GO:0038120 CCL21-activated CCR7 signaling pathway.
- Campaign: LIGANDS_IN_SIGNALING, receptor side of the CCL19/CCL21-CCR7 module.

## Literature search (manual; no deep-research provider available)

PubMed queries run 2026-11-24/28: "Förster R[Author] CCR7 1999 Cell", "CCR7 crystal structure",
"CCL21 glycosaminoglycan"; plus every GOA-cited PMID and the mouse Ccr7 (P47774) source papers behind
the ISS/IEA rows, found by listing P47774 experimental annotations in QuickGO (PMID:10520991, 15845453,
12609829, 20176793, 17785582, 20638137, 16027136, 21051556).

## Receptor identity and ligands

- Cloned as EBV-induced gene 1, a lymphocyte GPCR [source: PMID:8383238 "EBI 1 is expressed exclusively in B- and T-lymphocyte cell lines and in lymphoid tissues and is highly homologous to the interleukin 8 receptors"].
- CCL19 is a specific ligand [source: PMID:9153236 "ELC-SEAP was found to bind specifically to an orphan receptor EBI1"] [source: PMID:9153236 "We propose EBI1 to be designated as CCR7"]; CCL21 is the second ligand [source: PMID:9507024 "SLC is a high affinity functional ligand for chemokine receptor 7 (CCR7)"].
- Biased signaling: both ligands activate G protein equally, only CCL19 drives GRK phosphorylation,
  beta-arrestin recruitment and desensitization [source: PMID:15054093 "CCL19 and CCL21 place CCR7 in functionally distinct conformations that are independent of their G protein-coupling potency"].
- Structure: crystal structure with an intracellular allosteric antagonist [PMID:31442409] (not cached;
  background only).

## In vivo role

- CCR7-deficient mice: lymphocyte and DC homing to secondary lymphoid organs fails [source: PMID:10520991 "Upon activation, mature skin dendritic cells fail to migrate into the draining lymph nodes"]; delayed
  antibody responses and absent DTH are downstream of the homing defect.
- Review: thymic architecture, HEV homing of naive/regulatory T cells, lymphatic DC migration
  [source: PMID:18379575 "lymph-node homing of naive and regulatory T cells via high endothelial venules"].
- Thymus: Ccr7-/- thymocytes show defective negative selection [PMID:17785582].
- Neutrophil subpopulation expresses CCR7 and migrates to lymph nodes [PMID:21051556].

## Key curation decisions

1. MF core: GO:0038117 and GO:0038121 (IDA PMID:9507024, IBA) accepted; C-C chemokine receptor
   activity, chemokine receptor activity and GPCR activity rows accepted as correct at the level their
   evidence supports (ruling: GPCR activity is respectably specific, not TOO_GENERAL). CCL19/CCL21
   binding rows (IBA, IPI) accepted as the ligand-binding facet of the receptor's core activity.
2. BP core: GO:0038119 and GO:0038120 accepted; lymphocyte migration into lymph node (TAS,
   PMID:18379575) and dendritic cell chemotaxis accepted. NEW T cell chemotaxis (IDA, PMID:12729902):
   CCR7 is the receptor that performs the chemotactic signaling, and the gene had no lymphocyte
   chemotaxis row. Generic GPCR signaling TAS (PMID:16621978, a CCR7 review) MODIFY to both
   ligand-specific pathways.
3. REMOVE: bare protein binding (RAMP1, multiplexed GPCR-RAMP screen).
4. MARK_AS_OVER_ANNOTATED: mouse KO-derived organism-level outcomes (hypersensitivity, humoral immune
   response, IFN-gamma/IL-1 beta regulation and negative regulation of IL-12 in Pseudomonas infection,
   TCR signaling, LPS response), indirect T-cell outcomes of DC maturation (immunological synapse,
   T cell costimulation), receptor-mediated endocytosis, response to nitric oxide and to PGE2 (DC
   responses that license CCR7 signaling), cellular response to cytokine stimulus is MODIFY to
   cellular response to chemokine.
5. Root organelle policy: mitochondrion (HPA IDA) kept as non-core (direct evidence that cannot be
   overruled from here), flagged as implausible for a plasma-membrane GPCR in notes and reason.
6. Membrane (InterPro IEA) TOO_GENERAL: plasma membrane is asserted on several rows.

## 2026-12-12 small-GTPase BP cleanup

- Proposed `GO:0045807 positive regulation of endocytosis` for the propagated `GO:0032489` /
  `GO:0035022` rows from PMID:12609829: the source names Cdc42 and Rac activation as the intermediate
  by which CCL19/CCR7 ligands induce rapid FITC-dextran uptake in mature dendritic cells, without
  resolving a narrower pinocytosis or macropinocytosis route.
