# DLL4 curation notes (human Delta-like protein 4, UniProtKB:Q9NR61)

No deep-research provider was available for this review (no provider keys in the
batch environment). The literature search was done by hand with PubMed. Queries:
`Dll4 haploinsufficiency arterial embryonic lethality 2004`; `Dll4 tumour
angiogenesis nonproductive Nature 2006`; `Delta-like 4 human endothelial cells VEGF
inhibits Williams Blood 2006`; `Delta-like 4 essential nonredundant ligand Notch1
thymic T cell lineage commitment`; plus metadata look-ups of the cloning paper
(PMID:11134954), the tip-cell papers (PMID:17259973, PMID:17296941) and the
Adams-Oliver paper (PMID:26299364). Papers cited here are cached under
`publications/` (most are abstract-only; PMID:23388056 and PMID:17728344 are full
text).

## Gene product

- Single-pass type I membrane protein of the Delta family: signal sequence, MNNL
  and DSL domains, eight EGF repeats, transmembrane segment and intracellular
  region [source: PMID:11134954 "The new Notch ligand contains a signal sequence, a DSL domain, eight epidermal growth factor-like repeats, a transmembrane domain, and an intracellular region, all of which are characteristics of members of the Delta protein family."].
- Cloned as a Notch ligand selectively expressed in arterial endothelium
  [source: PMID:10837024 "In situ analysis reveals a highly selective expression pattern of Dll4 within the vascular endothelium."].
- PANTHER: UniProt's cross-reference puts DLL4 in PTHR24049 (CRUMBS FAMILY MEMBER,
  SF22), while the GOA IBA rows come from PAINT nodes PTN001170801 (Delta-clade node
  of PTHR24044, NOTCH LIGAND FAMILY MEMBER) and PTN002371879 (DSL ligand node). The
  two sources disagree on the family; see module note below.

## Molecular function: Notch receptor ligand

- Human NOTCH1 binds DLL4 with at least ten-fold higher affinity than DLL1, in a
  Ca2+-dependent manner, and MNNL-EGF3 of the ligand suffices for activation
  [source: PMID:23839946 "Truncation studies of the Dll1 and Dll4 ectodomains showed that the MNNL-EGF3 region was both necessary and sufficient for full activation."];
  [source: PMID:23839946 "Dll4 binds with at least an order of magnitude higher affinity than Dll1"].
- Immobilised recombinant human DLL4 activates Notch in HUVEC (DLL4, HEY2, HES1
  induction; cleaved NOTCH4; HEY1) [source: PMID:23388056 "demonstrating an activation of Notch signalling by rhDLL4"].
- Reactome records DLL4 binding NOTCH1 (wild type and T-ALL mutants), NOTCH2, NOTCH3
  and Notch4 at the plasma membrane.
- Under LIGANDS_IN_SIGNALING decision 4, the Notch binding rows (GO:0005112) are
  MODIFIED to receptor ligand activity (GO:0048018). GO has no Notch-specific child
  of receptor ligand activity (OLS children of GO:0048018 checked 2026-11-28:
  opioid peptide, cytokine, hormone, pheromone, growth factor, morphogen, death
  receptor agonist, chemoattractant, chemorepellent, pathogen-derived and
  neuropeptide activity only), so GO:0048018 itself is the most specific fit.
- Note: genes/human/JAG1 on main still ACCEPTs GO:0005112 (it predates decision 4).
  DLL4 follows decision 4; JAG1 should be revisited for consistency.
- SYNJ2BP binds the C-terminal PDZ-binding motif of DLL1 and DLL4 and stabilises them
  [source: PMID:24025447 "Synaptojanin-2 binding protein (SYNJ2BP, also known as ARIP2) interacted with the PDZ binding motif of DLL1 and DLL4, but not with the Notch ligand Jagged-1."]. The protein-binding IPI row is MODIFIED to PDZ domain binding.

## Biological process

- Arterial development (mouse): heterozygous Dll4 loss is embryonic lethal with
  aortic stenosis/atresia, defective arterial branching and failed yolk-sac
  remodeling [source: PMID:15520367 "heterozygous deletion of Dll4 resulted in prominent albeit variable defects in arterial development"]; [source: PMID:15520367 "Dll4 appears to be a major trigger of Notch receptor activities previously implicated in arterial and vascular development"].
- Sprouting angiogenesis, tip/stalk selection (mouse retina): Dll4-Notch1 restricts
  tip-cell formation [source: PMID:17259973 "Dll4-Notch1 signalling between the endothelial cells within the angiogenic sprout serves to restrict tip-cell formation in response to VEGF"]; [source: PMID:17296941 "these data reveal Dll4 as a negative regulator of vascular sprouting and vessel branching that is required for normal vascular network formation during development"]. Tumour angiogenesis: blockade increases
  non-productive sprouting [source: PMID:17183313 "VEGF-induced Dll4 acts as a negative regulator of tumour angiogenesis"].
- Human endothelial cells: DLL4 overexpression reduces VEGF-A-driven proliferation
  and migration and lowers VEGFR2 [source: PMID:16219802 "Human umbilical vein endothelial cells retrovirally transduced with Dll4 displayed reduced proliferative and migratory responses selectively to VEGF-A."]; rhDLL4 suppresses sprouting of
  CCM3-silenced HUVEC [source: PMID:23388056 "rhDLL4 suppressed the massive angiogenic sprouting caused by CCM3 silence."]. DLL4 silencing in HUVEC phenocopies ICAP1
  effects [source: PMID:20616313 "Active NOTCH1 or silencing of the NOTCH ligand DLL4 phenocopy the ICAP1 effects"].
- Thymus (mouse): DL4 on thymic epithelium is the nonredundant Notch1 ligand for T
  lineage commitment [source: PMID:18824585 "our results demonstrate that DL4 is the essential and nonredundant N1 ligand responsible for T cell lineage commitment"].
- Spinal cord (chick/mouse, human DLL4 used for gain of function): Dll4 inhibits V2a
  interneuron fate [source: PMID:17728344 "In gain-of-function assays, Dll4 inhibited the development of V2a INs"].
- Human genetics: heterozygous loss-of-function DLL4 variants cause Adams-Oliver
  syndrome 6 [source: PMID:26299364 "Our findings demonstrate that DLL4 mutations are an additional cause of autosomal-dominant AOS or isolated ACC"].

## Heart / precomposed term

- GO:0061314 "Notch signaling involved in heart development" is not proposed. The
  human evidence (AOS cardiovascular anomalies; IDA aortic valve row from
  PMID:26491108, whose abstract describes endothelial Notch1 inactivation in mouse
  and does not mention DLL4) does not show DLL4 signalling specifically in heart
  development, and the project precomposition policy prefers Notch signaling pathway
  plus the developmental context rather than a NEW "X involved in Y" term. The mouse
  heart rows (ventricle, trabecula) are kept as non-core.

## Pathway choice

- GO:0007219 Notch signaling pathway is the pathway term. Its only children are
  precomposed contexts (arterial endothelial cell fate commitment; heart
  development); GO has no receptor-specific (Notch1/Notch4) child, so no receptor
  child is proposed.

## Module

- modules/notch_signaling.yaml models the Delta-type ligand step with GO:0048018 and
  PTHR24044 / PTN001170801 but lists only DLL1, Dll1, dla, Dl and Nematostella
  Delta-like as representatives. Proposed minimal edit (not made): add DLL4 (human,
  UniProtKB:Q9NR61) as a representative member of the delta_ligand annoton. Not made
  here because UniProt cross-references DLL4 to PTHR24049 rather than PTHR24044, so
  the representative-member check would need the PANTHER placement confirmed first.
