# EFNB2 (Ephrin-B2, P52799) curation notes

Part of LIGANDS_IN_SIGNALING batch 14 (human ephrin family). Reviewed against the
merged `genes/human/EFNB1` review and `modules/ephrin_receptor_signaling.yaml`.

## Identity / architecture (UniProt P52799)
- Single-pass type I transmembrane protein. Signal 1–27; extracellular 28–229 (Ephrin
  RBD receptor-binding domain); TM 230–250; cytoplasmic tail 251–333 with a C-terminal
  PDZ-binding MOTIF 331–333. "Belongs to the ephrin family." PANTHER PTHR11304 (EPHRIN),
  SF18 EPHRIN-B2. InterPro IPR001799 (Ephrin_RBD), IPR034255 (Ephrin-B_Ecto).
- UniProt FUNCTION: "Cell surface transmembrane ligand for Eph receptors ... contact-dependent
  bidirectional signaling into neighboring cells. The signaling pathway downstream of the
  receptor is referred to as forward signaling while the signaling pathway downstream of the
  ephrin ligand is referred to as reverse signaling." Also a (microbial infection) receptor for
  Hendra and Nipah virus.

## Core function
- **Forward ligand step (primary core):** plasma-membrane **receptor ligand activity**
  (GO:0048018), directly contributing the ligand-engagement step of the **ephrin receptor
  signaling pathway** (GO:0048013). EphB4 is the preferred receptor; EFNB2 also binds EphB1–B3
  and, cross-class, EphA4. GOA already carries GO:0048018 by four IDA rows (PMID:12734395,
  16867992, 19836338, 22555806) — strong experimental grounding for the core MF.
  - [PMID:16867992 "the interaction of the EphB4 receptor with its preferred ligand, ephrinB2"]
  - [PMID:12734395 "identified ephrinB2 and EphB4 as markers and makers of arteriovenous differentiation during vascular development"]
  - [PMID:19836338 "We have solved the crystal structure of the EphA4 ligand binding domain alone and in complex with (1) ephrinB2 and (2) ephrinA2"]
  - [PMID:22555806 "if EphB4 was stimulated with EphrinB2, its natural ligand"]
- **Reverse signaling (second core):** cytoplasmic tail. Tyrosine phosphorylation recruits the
  SH2 adaptor Grb4/NCK2, and the C-terminal PDZ-binding motif binds PDZ-domain proteins
  (GRIP, PICK1, syntenin, MPDZ, PDZK1, DLG/MAGI/scribble etc.). Captured as **PDZ domain
  binding** (GO:0030165).
  - [PMID:12606549 "Tyrosine phosphorylation of the 22-residue cytoplasmic region of ephrinB induces its binding to the SH2 domain of Grb4, thus initiating reverse signaling"]
  - [PMID:36115835 "we measure the affinities of 65,000 interactions involving PDZ domains and their target PDZ-binding motifs (PBM)"] — the ~24 partners in this fragmentomics dataset are PDZ-domain proteins binding the EFNB2 C-terminal PBM.

## Biology (non-core contexts)
- Vascular: arterial vs venous endothelial identity; angiogenesis/lymphangiogenesis, sprouting,
  chemotaxis, adhesion/repulsion at boundaries (PMID:12734395, 9630219, 22555806). Knockout is
  embryonic lethal with vascular defects (literature). Kept non-core (developmental processes),
  matching EFNB1's treatment of developmental roles as non-core.
- Neuronal/synaptic: axon guidance (IBA), presynaptic/glutamatergic synapse, dendrite, synapse
  organization; negative regulation of neuron projection development (PMID:10066262, dopaminergic).
- Viral: cell-entry receptor for Nipah/Hendra henipaviruses (partners O89343 Hendra G, Q9IH62
  Nipah G from PMID:18488039, 28904190) → virus receptor activity (GO:0001618).

## Action decisions
- GO:0046875 ephrin receptor binding (IBA, IEA) → MODIFY → GO:0048018 (per EFNB1/module convention;
  MODIFYed IBA needs no phylo). GO:0005102 signaling receptor binding (IEA Ensembl, mouse ortholog)
  → MODIFY → GO:0048018 (genuine Eph ligand).
- GO:0048018 IDA ×4 → ACCEPT (core). GO:0048013 (IBA/IDA/IEA) → ACCEPT (core).
- GO:0005515 protein binding rows judged by partner:
  - Eph receptors EPHB4 (P54760) / EPHA4 (P54764) → MODIFY → GO:0048018.
  - PDZ partners (PMID:36115835 set; PICK1 Q9NRD5) → MODIFY → GO:0030165 PDZ domain binding.
  - Viral G glycoproteins (O89343 Hendra, Q9IH62 Nipah) → MODIFY → GO:0001618 virus receptor activity.
  - ANKRD46 (Q86W74-2, Y2H; PMID:32296183) → REMOVE (bare uninformative binding; same partner/paper REMOVEd in EFNB1).
  - NCK2 (O43639; PMID:12606549/15764601, structural reverse-signaling SH2 binding) → REMOVE as bare
    protein binding with no informative ligand-side MF; reverse signaling captured in core_functions.
- GO:0005886 plasma membrane (IBA is_active_in; IDA 17251577/28931592; IEA; TAS Reactome×27) → ACCEPT (core location).
- GO:0016020 membrane (IEA IPR) → MODIFY → GO:0005886 (matches EFNB1).
- GO:0005654 nucleoplasm, GO:0005829 cytosol (HPA IDA) → KEEP_AS_NON_CORE (antibody / cytoplasmic-tail / ICD pools; cytosol is a specific term, not bare cytoplasm).
- GO:0005912 adherens junction (IEA SubCell), GO:0005925 focal adhesion (HDA), GO:0030425 dendrite (IEA) → KEEP_AS_NON_CORE.
- GO:0007155 cell adhesion (IDA 12734395) → MODIFY → GO:0098609 cell-cell adhesion (matches EFNB1).
- GO:0009653 anatomical structure morphogenesis (TAS 9630219, arterial/venous paper) → MODIFY → GO:0048514 blood vessel morphogenesis (row's own evidence; GO:0048514 is_a GO:0009653, verified via OLS).
- GO:0048646 anatomical structure formation involved in morphogenesis (ARBA) → KEEP_AS_NON_CORE (broad ARBA umbrella; no asserted is_a descendant entails it — GO:0048514 is NOT is_a GO:0048646 per OLS getAncestors).
- Developmental/physiological BP (angiogenesis, sprouting migration, chemotaxis, proliferation,
  leukocyte adhesion, cardiac differentiation, LPS response, adherens junction organization,
  neuron projection, synaptic processes) → KEEP_AS_NON_CORE.
- GO:0007411 axon guidance (IBA) → KEEP_AS_NON_CORE (consistent with EFNB1 and with EFNB3 in this batch).

## Cross-checks
- OLS: GO:0005005 is a receptor-side term (not used here). GO:0007411 is_a-ancestors do NOT include
  GO:0007399; GO:0048514 is_a GO:0009653 but NOT GO:0048646 — so no TOO_GENERAL traps.
- No IBA row is REMOVEd/MARKed, so no phylo file is required.
