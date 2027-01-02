# ced-10 notes

## Substitution context

ced-4 and ced-9 (the originally assigned apoptosis pair) are already reviewed
on main, as are ced-1, ced-2, ced-5, ced-6, ced-7 and ced-12, and both
`modules/c_elegans_core_apoptosis.yaml` and `modules/phagocytic_engulfment.yaml`
already exist. ced-10 was the missing engulfment-pathway member: the Rac
GTPase on which both engulfment routes converge
[source: PMID:15744306 "the CED-10(Rac) GTPase acts genetically downstream of these proteins to mediate corpse removal"]. ced-8 (dying-cell scramblase) is the paired review in the
same PR, completing the signal (CED-8 phosphatidylserine) and response
(CED-10 actin) sides of corpse clearance.

## Mechanism and sign checks

- Activation: CED-2/CrkII-CED-5/DOCK180-CED-12/ELMO in engulfing cells
  [source: PMID:15744306 "function to activate CED-10 (Rac1)"]; UNC-73/Trio in
  P-neuroblast/axon contexts
  [source: PMID:12297102 "acts as a direct activator of ced-10 and mig-2"]. Wnt/MOM-5 signals to CED-10 for engulfment, distal tip
  cell migration and spindle orientation, but the spindle role does not use
  CED-2/5/12 [PMID:20126385].
- Restraint: SRGP-1 is a GAP binding GTP-bound CED-10 [PMID:21170032];
  PDR-1/Parkin ubiquitylates CED-10 for degradation [PMID:24625979];
  SWAN-1 associates with Rac and inhibits it [PMID:16980389].
- Effectors: PAK kinases (direct binding to GTP-bound CED-10
  [PMID:8824291]), RIN-1 [PMID:23900541], MIG-10/lamellipodin in guidance.
- Sign: positive regulation of engulfment is correct in worm (loss impairs
  clearance; MOM-5 activates the branch). Negative regulation of microtubule
  polymerization is also correct but only in the VD growth-cone context,
  redundantly with MIG-2, where Racs limit EBP-2 plus-end accumulation
  [PMID:30045855]. Netrin terms are kept sign-free: CED-10 acts in both
  attractive and inhibitory UNC-6 signalling depending on receptor context.
- Redundancy: MIG-2 and RAC-2 share axon/migration roles; ced-10 is uniquely
  required for corpse phagocytosis
  [source: PMID:11714673 "ced-10 is uniquely required for cell-corpse phagocytosis"]. Most developmental rows are
  therefore KEEP_AS_NON_CORE rather than core.

## Curation decisions

- Core: GTPase activity + GTP binding (direct recombinant assay
  [source: PMID:7677998 "binds GTP and exhibits intrinsic GTPase activity"]),
  protein kinase binding (PAK), engulfment of apoptotic cell, Rac protein
  signal transduction, actin filament organization, cell migration,
  plasma membrane / cytoplasmic side of plasma membrane.
- All six bare protein binding IPI rows are REMOVE under the protein-binding
  policy; the specific partners (UNC-73, SWAN-1, SRGP-1, RIN-1, PAK) are
  recorded above and in each row's reason. Alternative considered: MODIFY to
  signaling adaptor activity, rejected because CED-10 is the GTPase switch,
  not an adaptor, and PAK binding is already captured by protein kinase
  binding.
- G protein activity (IEA from EC 3.6.5.2) is MODIFY to GTPase activity;
  regulation of phagocytosis is MODIFY to positive regulation of engulfment
  of apoptotic cell. Small GTPase-mediated signal transduction and bare
  membrane are TOO_GENERAL beside the specific asserted terms.
- Cytoskeleton (IBA) and cytoplasmic vesicle (IBA + IDA) are
  KEEP_AS_NON_CORE: CED-10 is a membrane-cycling GTPase that organizes
  cortical actin, not a cytoskeletal component, and the vesicular pool is
  not where engulfment activity acts. The vesicle IDA (PMID:17227344) and
  neuronal cell body IDA (PMID:24625979 supplement) rest on uncached
  full text / supplementary figures; full_text_requests are recorded and
  no non-supporting quote is asserted for either. Nematode larval
  development is MARK_AS_OVER_ANNOTATED (participation context, phenotype
  flagged data not shown), not KEEP_AS_NON_CORE. MARK_AS_OVER_ANNOTATED for
  cytoskeleton was considered; kept non-core because cortical actin
  colocalization is real and no phylo file could be generated to dispute
  the PAINT transfer (PANTHER 19.0 cache absent in this checkout).
- No NEW terms: engulfment, Rac signalling, actin organization and migration
  already cover the mechanism. A positive regulation of programmed cell
  death term (engulfment genes promote death of weakly signalled cells) was
  considered and rejected for ced-10: that claim belongs to the engulfment
  pathway collectively and is already modelled in the modules; asserting it
  per-gene would over-annotate.
- IBA rows: none removed. Several PAINT nodes are seeded by the worm gene
  itself (WB:WBGene00000424 in WITH/FROM), consistent with direct worm
  evidence. `just phylo worm ced-10` could not run (PANTHER cache absent);
  phylo is a follow-up.
- WormBase description centers engulfment/distal tip cell migration and
  CED-2/CED-5 activation, omitting neuronal, spindle, gastrulation and
  GABAergic roles; assessed in reference_review and the descriptions file.
