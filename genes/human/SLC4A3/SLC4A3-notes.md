# SLC4A3 (AE3) curation notes

UniProt: **P48751** (B3A3_HUMAN). HGNC:11029. Gene SLC4A3, synonym AE3.
1232 aa (isoform BAE3, displayed). PANTHER PTHR11453:SF15 (ANION EXCHANGE PROTEIN 3).

## Functional summary (synthesized)

SLC4A3 encodes **Anion exchange protein 3 (AE3)**, a sodium-independent, electroneutral
**Cl⁻/HCO₃⁻ exchanger** of the SLC4 (bicarbonate transporter) family. It is a large
polytopic plasma-membrane protein: a ~708-residue cytoplasmic N-terminal domain followed by
a 14-TM membrane domain that carries out anion exchange (UniProt FT; PDB 8Y85/8Y86/8Y8K cryo-EM).
It catalyses the 1:1 exchange of extracellular Cl⁻ for intracellular HCO₃⁻
(Rhea:RHEA:72363), thereby exporting base and **lowering/regulating intracellular pH**, and
secondarily modulating the cardiac action potential via effects on pHi and [Cl⁻]i. Two
major N-terminal isoforms exist — a brain form (bAE3/BAE3, the displayed 1232-aa sequence)
and a cardiac form (cAE3/CAE3, N-terminally truncated, 1034 aa) — both expressed in heart
[PMID:7923606]. Loss-of-function variants cause autosomal-dominant **short QT syndrome 7
(SQT7, MIM:620231)**.

## Key evidence

- **Cl⁻/HCO₃⁻ exchange, plasma membrane, intracellular pH, cardiac AP** — primary SQT7 paper,
  full text available.
  [source: PMID:29167417 "SLC4A3) gene, which encodes a Cl,HCO3-exchanger (AE3)"]
  [source: PMID:29167417 "The mutation causes reduced surface expression of AE3 and reduced membrane bicarbonate transport."]
  [source: PMID:29167417 "Slc4a3 knockdown in zebrafish causes increased cardiac pHi, short QTc, and reduced systolic duration, which is rescued by wildtype but not mutated SLC4A3."]
  [source: PMID:29167417 "the surface localization of the mutated protein was significantly reduced compared to the wild-type protein"]
  [source: PMID:29167417 "The increased pHi was associated with a reduced APD of the cardiomyocytes"]
  The R370H variant sits in the conserved E367-TARWIKFEE376 SLC4 motif; the functional assay
  (Fig. 2d/e) measured net base transfer upon Cl⁻ removal/addition in the presence of HCO₃⁻,
  i.e. the coupled Cl⁻/HCO₃⁻ exchange, which is reduced for the mutant — so the IMP on
  "bicarbonate transmembrane transporter activity" is really evidence for the coupled
  antiport (GO:0140900).

- **Chloride transport by both isoforms; isoform diversity; heart expression** — cloning paper
  (abstract only; full_text_available: false).
  [source: PMID:7923606 "Cl-/HCO3- exchange contributes to regulation of pHi and [Cl-] in cardiac muscle"]
  [source: PMID:7923606 "produced increased 36Cl- uptake into the oocytes, confirming the ability of both AE3 isoforms to transport Cl-"]
  [source: PMID:7923606 "Northern blot analysis with isoform-specific probes revealed the presence of both cAE3 and bAE3 mRNAs in human heart tissue."]

- **UniProt curated statements** (ECO:0000269 tied to the two PubMed refs):
  CC FUNCTION "Sodium-independent anion exchanger which mediates the electroneutral exchange
  of chloride for bicarbonate ions across the cell membrane"; "May be involved in the
  regulation of intracellular pH, and the modulation of cardiac action potential."
  CC SUBCELLULAR LOCATION "Cell membrane; Multi-pass membrane protein."
  CC CATALYTIC ACTIVITY hydrogencarbonate(in) + chloride(out) = hydrogencarbonate(out) + chloride(in).

- **Additional SQT7 genetic support** (not in GOA, not cached): PMID:36806574 (Christiansen et al.,
  Heart Rhythm 2023) reports further SQT7 variants (C573, W594, D825, H925) that fail to
  rescue zebrafish heart-rate abnormalities — reinforces the cardiac-conduction role but
  only quoted in UniProt refs; recorded here, not used as a supporting_text (uncached).

## Annotation review reasoning

- **Core MF = GO:0140900 chloride:bicarbonate antiporter activity** (IBA + Ensembl IEA), the
  level matching the biology. OLS confirms GO:0140900 is a descendant of GO:0005452
  (solute:inorganic anion antiporter activity), GO:0008509 (monoatomic anion transmembrane
  transporter activity) and GO:0015106 (bicarbonate transmembrane transporter activity) — so
  those three are genus terms for the core activity.
  - GO:0005452 (×3: IEA, TAS PMID:7923606, TAS Reactome) → **TOO_GENERAL** (genus of GO:0140900).
  - GO:0008509 (IEA) → **TOO_GENERAL**.
  - GO:0015106 bicarbonate transmembrane transporter activity (IMP PMID:29167417) → **MODIFY → GO:0140900**;
    the IMP assay demonstrates Cl⁻-dependent HCO₃⁻/base flux = the coupled antiport, so this
    row's own evidence supports the deeper, already-carried term.
- **Location = GO:0005886 plasma membrane** — all 5 rows (IBA, IDA, IEA, TAS×2) ACCEPT; this is
  the functional location. IBA phylo (phylo.yaml): SLC4A3 is itself a seed of the IBD and sits
  inside the clade the seeds span, so the row is well-grounded.
  - GO:0016020 membrane (×2 IEA, TAS) → **TOO_GENERAL** (plasma membrane asserted).
  - GO:0009897 external side of plasma membrane (IMP PMID:29167417) → **MODIFY → GO:0005886**;
    the surface-biotinylation IMP shows cell-surface localization (reduced for R370H); for a
    14-TM integral exchanger "plasma membrane" (already IDA) is apt, "external side" is overly
    specific/contorted (it is for extracellular-leaflet-restricted proteins).
- **Transport processes**:
  - GO:0015701 bicarbonate transport (×3: IBA, IMP, TAS) → **ACCEPT** (core process).
  - GO:1902476 chloride transmembrane transport (IEA from GO:0140900) → **ACCEPT** (the Cl⁻ leg).
  - GO:0006820 monoatomic anion transport (IEA), GO:0098656 monoatomic anion transmembrane
    transport (IEA), GO:0055085 transmembrane transport (IBA) → **TOO_GENERAL** (chloride
    transmembrane transport and/or bicarbonate transport asserted). These are not REMOVE/MARK,
    so no phylo-tree quote required for the IBA.
- **pH / cardiac processes**:
  - GO:0045851 pH reduction (IMP) → **ACCEPT**; AE3 exports base (HCO₃⁻), lowering pHi; knockdown
    raises pHi.
  - GO:0051453 regulation of intracellular pH (IBA) → **ACCEPT** (core homeostatic role; phylo
    supports — orthologs among seeds, gene in clade).
  - GO:0098901 regulation of cardiac muscle cell action potential (IMP) → **KEEP_AS_NON_CORE**
    (genuine but downstream physiological role).
  - GO:0086001 cardiac muscle cell action potential (ISS from zebrafish A0A096X8J7) → **MODIFY →
    GO:0098901**; AE3 modulates/regulates the AP (via pHi, [Cl⁻]i) rather than generating it
    (that is the ion channels) — lateral correction to the regulation term, which is itself
    annotated by the IMP row.
  - GO:0061337 cardiac conduction (IMP, acts_upstream_of_or_within) → **KEEP_AS_NON_CORE**
    (SQT7 disease/physiology; peripheral to the molecular transport function).
- **GO:0005515 protein binding** (IPI, PMID:32296183, TRAF2/Q12933) → **REMOVE** per protein-binding
  policy; HuRI binary-interactome Y2H screen, uninformative, no evidence-backed specific function
  derivable. Removal does not mean the interaction is false.
- **GO:0150104 transport across blood-brain barrier** (NAS, PMID:30280653) → **MARK_AS_OVER_ANNOTATED**.
  The reference is a broad BBB physiology review (Sweeney et al. 2019); NAS, non-traceable. AE3's
  established roles are neuronal and cardiac intracellular-pH regulation, not transcellular
  transport across the BBB endothelium. No primary data place AE3 as a BBB transcellular transporter.

No NEW rows warranted: the molecular function, location and principal processes are all already
covered at appropriate specificity. No sub-compartment NEW (plasma membrane is the terminal,
asserted location; not a root-organelle case).

## Searches performed
- Read cached publications/PMID_29167417.md (full text), PMID_7923606.md (abstract), 
  PMID_30280653.md (abstract/review), PMID_32296183.md (HuRI interactome).
- OLS getAncestors GO:0140900 (confirmed genus terms); OLS fetch GO:0045851, GO:0009897 definitions.
- UniProt P48751 record (FUNCTION, CATALYTIC ACTIVITY, SUBCELLULAR LOCATION, features, isoforms, disease).
- phylo.yaml (PTHR11453) for the 5 IBA rows.
