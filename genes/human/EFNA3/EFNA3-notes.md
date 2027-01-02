# EFNA3 (Ephrin-A3, P52797) curation notes

## Summary
EFNA3 encodes ephrin-A3 (LERK-3 / EPLG3 / EFL-2 / EHK1-L), a class-A ephrin: a
GPI-anchored, cell-surface ligand for EphA receptor tyrosine kinases. It binds
EphA receptors on neighbouring cells across cell-cell contacts and initiates
bidirectional ephrin/Eph signalling (forward signalling into the Eph-bearing
cell; reverse signalling into the ephrin-A3-bearing cell via GPI-microdomain /
Fyn-type mechanisms shared by class-A ephrins). It contributes to contact-
dependent adhesion/repulsion, neuronal axon guidance, and epithelial/vascular
patterning.

- GPI anchor confirmed: UniProt `LIPID 214 /note="GPI-anchor amidated glycine"`;
  `SUBCELLULAR LOCATION: Cell membrane; Lipid-anchor, GPI-anchor`.
- [PMID:8660976 "LERK-3 (EPLG3, Epl3), and LERK-4 (EPLG4, Epl4) are anchored to the membrane by glycosyl-phosphatidylinositol (GPI) linkage"] — EFNA3 = LERK-3/EPLG3, GPI-anchored, a ligand of the Eph-related kinases.
- UniProt FUNCTION (by similarity): "Cell surface GPI-bound ligand for Eph receptors ... Binds promiscuously Eph receptors residing on adjacent cells, leading to contact-dependent bidirectional signaling into neighboring cells." `SUBUNIT: Interacts with EPHA8; activates EPHA8.`

## Convention followed (campaign standard = genes/human/EFNB1 + modules/ephrin_receptor_signaling.yaml)
- Core MF = **GO:0048018 receptor ligand activity**, directly_involved_in
  **GO:0048013 ephrin receptor signaling pathway**, location **GO:0005886 plasma membrane**.
  (GO:0046658 anchored component of plasma membrane is **obsolete** — verified via OLS — so plasma membrane is used.)
- **GO:0046875 ephrin receptor binding** rows (IBA/PAINT IBD, IEA, and the IPI rows to real EphA receptors) → **MODIFY → GO:0048018** (module/EFNB1 decision 4; the PAINT IBD MF is GO:0046875 while the ligand step uses GO:0048018). MODIFYed IBA needs no phylo.

## Per-annotation reasoning
- **GO:0005005 transmembrane-ephrin receptor activity** (TAS, PMID:8660976): wrong-direction term. OLS def = "Combining with a transmembrane ephrin to initiate a change in cell activity" — i.e. the *receptor* side. EFNA3 is the GPI-anchored *ligand*, not an Eph receptor kinase. The essence (participation in ephrin/Eph signalling as the ligand) is sound → MODIFY → GO:0048018 receptor ligand activity.
- **GO:0005515 protein binding** IPI rows: MEOX2 (P50222), NOTCH2NLA (Q7Z3S9) [PMID:25416956, HI-union Y2H]; KRTAP1-1 (Q07627), LCE2C (Q5TA81) [PMID:32296183, HuRI Y2H]. None are Eph receptors or informative functional partners; bare protein binding with no more informative supported activity → **REMOVE** per the GO:0005515 protein-binding policy (matches EFNB1/ANKRD46). Removal does not assert the interactions are false.
- **GO:0046875 ephrin receptor binding** → MODIFY → GO:0048018 for every row:
  - IBA (PTN000885159); IEA (IPR034252 ephrin-A ectodomain, mouse ortholog O08545, ARBA);
  - IPI EPHA1 (P29320, +mouse Q60750) [PMID:11519828]; IPI EPHA10 (Q5JZY3-2) [PMID:15777695]; IPI EPHA2/EPHA3/EPHA7 (P29317/P29319/P54757, mouse Epha7 Q61772) [PMID:22568954, ephrin-Fc pulldown MS]. All are genuine EphA receptors EFNA3 engages as a ligand.
- **GO:0048013 ephrin receptor signaling pathway**: IBA, IEA (IPR034252), IGI with EPHA4 [PMID:24217950], ISS (mouse O08545) → ACCEPT (EFNA3 supplies the ligand step of the pathway; not circular/receptor-kinase).
- **GO:0005886 plasma membrane**: IBA (is_active_in, PTN000885159), IEA SubCell SL-0039, NAS PMID:24217950, TAS PMID:8660976, Reactome ×8 → ACCEPT (GPI-anchored cell-surface ligand; strongly supported).
- **GO:0016020 membrane** (IEA, IPR001799/IPR019765) → MODIFY → GO:0005886 (matches EFNB1; domain mappings, refined to the established plasma-membrane location).
- **GO:0007267 cell-cell signaling** (TAS, PMID:8660976) → MODIFY → GO:0048013 ephrin receptor signaling pathway (matches EFNB1; the specific pathway is more informative).
- **GO:0007411 axon guidance** (IBA, PTN000885159) → KEEP_AS_NON_CORE (conserved neural-development context; no EFNA3-specific human axon assay; EFNA3 less characterised in guidance than EFNA5).
- **GO:0016525 negative regulation of angiogenesis** (IDA, PMID:18417479): ephrin-A3 is a direct miR-210 target in hypoxic endothelium; restoring miR-210-resistant Ephrin-A3 prevents miR-210-driven tubulogenesis/chemotaxis → ephrin-A3 restrains angiogenesis. [PMID:18417479 "the expression of an Ephrin-A3 allele that is not targeted by miR-210 prevented miR-210-mediated stimulation of both tubulogenesis and chemotaxis"]. Real but specialised endothelial role → KEEP_AS_NON_CORE.
- **GO:1902993 positive regulation of amyloid precursor protein catabolic process** (IGI with EPHA4, PMID:24217950): ephrin-A3 acts only as the ligand that activates EphA4; APP proteolysis is a distal EphA4-Lyn-proteasome consequence. Ligand-initiated, peripheral, indirect → KEEP_AS_NON_CORE (respecting the experimental curator while marking non-core).

## New pubs cached: none new (all cited PMIDs already in publications/).
