# EFNA5 (Ephrin-A5, P52803) curation notes

## Summary
EFNA5 encodes ephrin-A5 (AL-1 / LERK-7 / EPLG7), a class-A ephrin: a GPI-anchored
cell-surface ligand for EphA receptor tyrosine kinases. It is a major neuronal
ephrin: the founding "AL-1" ligand of REK7/EphA5 involved in axon bundle
formation, a classic repellent cue in retinotectal topographic mapping, and a
ligand for EphA2/EphA3/EphA4/EphA7/EphA8 (and EphB2). Binding clusters and
activates EphA receptors across cell-cell contacts, driving contact-dependent
adhesion/repulsion, growth-cone collapse, cytoskeletal reorganisation, synapse
development and (EphA5) islet insulin secretion. Class-A reverse signalling
occurs in GPI/caveolae-like microdomains via Fyn.

- GPI anchor: UniProt `LIPID 203 /note="GPI-anchor amidated asparagine"`;
  `SUBCELLULAR LOCATION: Cell membrane; Lipid-anchor, GPI-anchor. Membrane, caveola`.
- UniProt FUNCTION (experimental, ECO:0000269 PMID:10601038/11870224): "Cell surface GPI-bound ligand for Eph receptors ... Activates the EPHA3 receptor to regulate cell-cell adhesion and cytoskeletal organization ... Cognate/functional ligand for EPHA7".

## Convention (campaign standard = genes/human/EFNB1 + modules/ephrin_receptor_signaling.yaml)
- Core MF = **GO:0048018 receptor ligand activity** (already present here as IDA!),
  directly_involved_in **GO:0048013 ephrin receptor signaling pathway** and
  **GO:0007411 axon guidance** (strongly supported for EFNA5/AL-1), location
  **GO:0005886 plasma membrane** (+ external side GO:0009897).
- **GO:0046875 ephrin receptor binding** rows → **MODIFY → GO:0048018**.

## Key evidence
- [PMID:7748564 "REK7 on cortical neurons is efficiently activated by transfected cells expressing GPI-linked AL-1, but not by soluble AL-1"] — AL-1/EFNA5 is the GPI-linked ligand; membrane attachment needed; soluble AL-1 blocks axon bundling. Supports GO:0048018, GO:0048013, GO:0005886, axon guidance/fasciculation.
- [PMID:11870224 "rapid reorganisation of the actin and myosin cytoskeleton occurs through activation of RhoA, leading to the retraction of cellular protrusions, membrane blebbing and detachment, but not apoptosis"] — polymeric ephrin-A5 on EphA3 cells; receptor clustering required. Supports GO:0048018/GO:0048013 (IDA), GO:0009897 (located_in), GO:0022407 (de-adhesion), GO:0032956/GO:0051893/GO:0070507 (cytoskeleton/focal adhesion), and the **NOT GO:0006915 apoptotic process** negation ("but not apoptosis").
- [PMID:19036963 "We have identified a novel cis interaction between ephrinA5 and TrkB on retinal ganglion cell axons"] and "augments the PI-3 kinase/Akt pathway" — basis of the TRKB-binding / RTK-activator / PI3K-AKT NAS rows. The paper establishes **TrkB** specifically (via TrkB-CC2), not TrkA or TrkC.
- [PMID:23242526 "Recombinant EFNA5 reduced cell spreading and increased cell rounding in mouse primary granulosa cells and in a rat granulosa cell line"] — basis of GO:0022604 / GO:1900025.
- [PMID:22036564] EphA7 tumor-suppressor paper; EFNA5 is a cognate EphA7 ligand → GO:0046875 IPI EPHA7 → MODIFY.

## Per-annotation decisions
- MF core: **GO:0048018** IDA (PMID:11870224, 7748564) + IEA → ACCEPT.
- **GO:0046875** (IBA, IEA, IPI EphA1 [11519828], EphA10 [15777695], EphA2 [22568954]) → MODIFY → GO:0048018.
- **GO:0005168 neurotrophin TRKA receptor binding** (NAS PMID:19036963) & **GO:0005170 TRKC** (NAS) → MARK_AS_OVER_ANNOTATED: the paper shows ephrin-A5/**TrkB** binding only; TrkA/TrkC binding not demonstrated.
- **GO:0005169 neurotrophin TRKB receptor binding** (NAS + IEA mouse) → KEEP_AS_NON_CORE: real cross-class cis interaction, peripheral to the Eph-ligand core.
- **GO:0030297 transmembrane receptor protein tyrosine kinase activator activity** (NAS) → KEEP_AS_NON_CORE: accurate (ephrin-A5 binds and activates Eph **receptor tyrosine kinases**); a distinct MF branch (RTK activator, not a parent of GO:0048018; verified via OLS), so retained rather than modified.
- **GO:0005515 protein binding** IPI: MODIFY → GO:0048018 for the Eph receptors — EPHA4 (P54764) [19836338,19875447,23812375,33961781], EPHA2 (P29317) [20228801,20505120,33961781], EPHA7 (Q15375) [22036564,33961781]. REMOVE (protein-binding policy, non-functional/Y2H membrane interactors) for the HuRI set [PMID:32296183]: ACKR2, AQP2, AQP6, BEST2, CD53, CLDN5, CYB561, FFAR3, GJB1, GPR42/151/152/161, HERPUD2, HIBADH, KASH5, MS4A3, SGPL1, SLC10A2, SLC13A4, SLC35C2, SSMEM1, TM4SF18, TMEM237, TRHR, TSPO2, YIPF6; and RHCG (Q9UBD6) [PMID:40355756 SLC interactome].
- **GO:0048013** (IBA, IDA ×2 [11870224,7748564], IEA, ISS) → ACCEPT.
- **GO:0005886** (IBA, IC [11870224], IDA [7748564], IEA, ISS, TAS Reactome ×8) → ACCEPT. **GO:0009897 external side of plasma membrane** (IBA, IDA [11870224]) → ACCEPT (correct ectodomain face for a GPI ligand). **GO:0016020 membrane** (IEA) → MODIFY → GO:0005886.
- **GO:0005901 caveola** (IEA SubCell, based on PMID:11870224/10601038 caveolae-like microdomains) → KEEP_AS_NON_CORE (membrane microdomain context).
- **GO:0005604 basement membrane** (IEA mouse) & **GO:0005912 adherens junction** (IEA mouse) → MARK_AS_OVER_ANNOTATED: electronic ortholog transfers; no direct evidence a GPI ephrin resides in the basement membrane or cadherin-based adherens junctions.
- **GO:0071944 cell periphery** (IEA mouse) → KEEP_AS_NON_CORE (broad surface location; plasma membrane/external side asserted; is_a entailment to GO:0005886 not confirmed via OLS so not TOO_GENERAL).
- **GO:0007154 cell communication** (ARBA) & **GO:0023052 signaling** (ARBA) → KEEP_AS_NON_CORE (true but broad ARBA umbrellas; is_a descent of GO:0048013 not confirmed via OLS getAncestors, so not TOO_GENERAL per maintainer ruling).
- **GO:0006915 apoptotic process, negated (NOT involved_in)** (IDA PMID:11870224) → ACCEPT (the paper explicitly reports blebbing/detachment "but not apoptosis").
- **GO:0007411 axon guidance** (IBA) → ACCEPT (core BP; AL-1/retinotectal). **GO:0007413 axonal fasciculation** (ISS mouse) → KEEP_AS_NON_CORE.
- **GO:0022407 regulation of cell-cell adhesion** (IBA, IDA [11870224], IEA) → ACCEPT.
- **GO:0032956 regulation of actin cytoskeleton organization** (IBA, IDA, IEA), **GO:0051893 regulation of focal adhesion assembly** (IDA), **GO:0070507 regulation of microtubule cytoskeleton organization** (IDA), **GO:0022604 regulation of cell morphogenesis** (IDA [23242526]), **GO:1900025 negative regulation of substrate adhesion-dependent cell spreading** (IDA [23242526]) → KEEP_AS_NON_CORE (downstream forward-signalling cytoskeletal/adhesion effects in Eph-bearing cells / granulosa context).
- **GO:0045499 chemorepellent activity** (IEA mouse) & **GO:0050919 negative chemotaxis** (IEA) → KEEP_AS_NON_CORE (classic repellent guidance cue; genuine secondary MF/process).
- **GO:0035774 positive regulation of insulin secretion...glucose** (IEA, ISS) → KEEP_AS_NON_CORE (EFNA5-EphA5 islet communication; specialised).
- **GO:0048668 collateral sprouting** (IEA), **GO:0048672 positive regulation of collateral sprouting** (IEA), **GO:0051965 positive regulation of synapse assembly** (IEA), **GO:0070309 lens fiber cell morphogenesis** (ISS), **GO:0098982 GABA-ergic synapse** (IEA), **GO:0099560 synaptic membrane adhesion** (IEA), **GO:0051897 positive regulation of PI3K/AKT** (NAS [19036963]) → KEEP_AS_NON_CORE (specialised neuronal/developmental contexts).

## New pubs cached: none new (all cited PMIDs already in publications/).
