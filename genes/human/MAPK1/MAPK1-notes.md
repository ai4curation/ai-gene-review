# MAPK1 notes

Initial Falcon pass, 2026-05-12. MAPK1/ERK2 started as a fully pending review
with 276 existing annotations, so this pass focuses on the safest term-level
curation rather than attempting a primary-source review of every substrate,
interaction, Reactome, and phenotype annotation.

Core molecular function: MAPK1 is ERK2, an ATP-dependent serine/threonine MAP
kinase. Falcon summarizes the core enzymology as direct ATP-dependent
phosphotransfer [source: file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK2 is a Ser/Thr MAPK that transfers the γ-phosphate of ATP to Ser/Thr-Pro motifs; like other protein kinases it binds ATP in an active-site cleft, with MgATP2− serving as the relevant phosphoryl donor in vitro."]. I therefore accepted MAP
kinase activity, protein serine/threonine kinase activity, ATP binding, and
protein phosphorylation, while modifying broader or incomplete kinase terms to
the specific MAP kinase/serine-threonine kinase terms.

Core process: the most defensible biological process is canonical ERK/MAPK
cascade signal transduction. Falcon places ERK2 downstream of Ras-RAF-MEK and
growth-factor inputs [source: file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK2 is consistently positioned as a downstream effector in the Ras–Raf–MEK–ERK signal transduction cascade, converting extracellular cues (including growth factors/serum) into intracellular phosphorylation events and responses."]. I
accepted ERK1 and ERK2 cascade, MAPK cascade, and intracellular signal
transduction, and kept receptor-specific contexts such as EGFR/ERBB/insulin
signaling as non-core.

Core localization: the best-supported localizations are cytoplasmic/cytosolic
localization in unstimulated cells plus stimulus-dependent nuclear
accumulation. Falcon states that ERK is mainly cytoplasmic in quiescent cells
and accumulates in the nucleus after activation
[source: file:human/MAPK1/MAPK1-deep-research-falcon.md "ERK is predominantly cytoplasmic in quiescent cells and accumulates in the nucleus after activation by certain stimuli; nuclear ERK phosphorylates nuclear targets and contributes to induced gene expression programs."]. Cytosol and nucleus are the core locations.
The cytoplasm rows are TOO_GENERAL because cytosol entails cytoplasm. Nuclear
and nucleoplasm localization carry the stimulus-dependent caveat. Most repetitive
Reactome cytosol/nucleoplasm rows and more specific compartments remain pending
unless later primary-source review supports a stronger decision.

Over-annotation cautions: Falcon explicitly warns that downstream proliferation,
differentiation, apoptosis, migration, developmental, transcriptional, and
disease terms are often ERK pathway outcomes rather than direct MAPK1
functions [source: file:human/MAPK1/MAPK1-deep-research-falcon.md "Many sources link ERK signaling to proliferation/differentiation and disease contexts, but these are typically emergent outcomes of the pathway rather than direct MAPK1 enzymatic functions."]. I marked a small set of automated broad developmental
or transcriptional annotations as over-annotated and retained some source-backed
downstream processes as non-core.

Review follow-up: stress-activated MAPK cascade terms should not be treated as
valid non-core ERK2 biology, because GO:0051403/GO:0032872 are JNK/p38-oriented
stress MAPK terms rather than canonical ERK cascade terms. I marked the
automated stress-cascade rows as over-annotated and left the PMID-backed rows
UNDECIDED pending source-level review.

Protein binding: MAPK1 has many reported interacting partners, but the generic
GO:0005515 term is not useful for this gene. Falcon notes that ERK docking is
motif/exosite-mediated and that generic protein binding risks over-annotation
[source: file:human/MAPK1/MAPK1-deep-research-falcon.md "Because docking is motif-driven and structurally/biochemically dissectable, using only ... protein binding ... is typically uninformative and risks over-annotation."]. I left the
generic protein-binding rows pending for partner-specific follow-up, while
keeping the more informative phosphatase-binding term as non-core.

Left for later: a source-level review should triage individual substrates,
protein interactions, Reactome location rows, and old TAS/NAS phenotype rows.
Several annotations remain PENDING where I did not inspect the primary
publication.

Follow-up pass, 2026-09-30. `just fetch-gene human MAPK1` backfilled
qualifiers/supporting entities and added a block of 49 new pending rows. I
reviewed the newly pending set: 48 rows were generic GO:0005515 protein-binding
IPI assertions from PMID-supported interaction studies, and one was a rat
MAPK1-supported ISS row for GO:0035094 response to nicotine.

The GO:0005515 backfill rows were removed rather than retained as non-core
because the current review policy treats bare protein binding as uninformative
for a multi-partner kinase. ERK2 clearly uses partner docking and binds many
substrates, phosphatases, scaffolds, and regulators, but a generic GO:0005515
row cannot distinguish those mechanisms and should only be reintroduced through
a more specific, source-backed term when one exists.

The duplicate GO:0035094 response to nicotine row was kept as non-core,
matching the already reviewed mouse/rat-supported nicotine response rows:
nicotine is an upstream stimulus context that can recruit ERK signaling, not
MAPK1's primary conserved function.

## 2026-12-13 MECHANOBIOLOGY pass

Both GO:0005925 focal-adhesion rows are KEEP_AS_NON_CORE. The IEA location is
transferred from mouse Mapk1 (P63085). The TAS cites a review whose cached
abstract describes ERK signaling across compartments [source: PMID:19565474 "targets at distinct subcellular compartments"].
Yin et al. detected both activated ERKs together at focal adhesions after EGF
stimulation [source: PMID:15923189 "Immunofluorescence showed that GIT1 co-localized with phospho-ERK1/2 in focal adhesions after epidermal growth factor stimulation."].
GIT1 knockdown reduced that local pool [source: PMID:15923189 "GIT1 small interfering RNA significantly inhibited ERK1/2 recruitment to and activation in focal adhesions."].
This supports stimulus-dependent recruitment. The imaging does not resolve the two kinases.

Hu et al. measured ERK1/2 phosphorylation downstream of MEK in stretched human
umbilical vein endothelial cells (Fig. 3C) [source: PMID:23977025 "PD98059, a selective inhibitor of MEK1/2, inhibited stretch-induced phosphorylation of Erk1/2 in a dose-dependent manner"].
This experiment does not establish a force-detection role for ERK2.

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

Rows: GO:0005739 IEA (GO_REF:0000107, Ensembl projection from mouse Mapk1 P63085) and TAS (PMID:19565474),
both located_in, both MARK_AS_OVER_ANNOTATED before. No sub-compartment rows.

Checks:
- QuickGO (2026-11-03): mouse Mapk1 mitochondrion rows are MGI IDA PMID:11884367 and UniProt TAS PMID:19565474.
  The IDA is Baines et al. 2002, abstract-only [source: PMID:11884367 "MAPK co-localized with cardiac mitochondria"];
  projection not circular, ER control of the fraction not checkable.
- TAS review PMID:19565474 is abstract-only and does not mention mitochondria.
- Primary studies: PMID:18545666 (full text, mouse LP07) [source: PMID:18545666 "caused ERK2 retention in mitochondria"],
  subfractionation to OMM and IMS (no ER marker); PMID:15030409 (rat brain, abstract-only) [source: PMID:15030409 "outer membrane/intermembrane space fraction"]; PMID:19847302 (HeLa, ERK1, full text) with ER contamination indexes
  [source: PMID:19847302 "5′ nucleotidase and glucose-6-phosphatase were determined in mitochondria from HeLa cells"].

Outcome: both rows MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE (minor stimulus-dependent pool; the earlier
action read the term as a core-location claim). Stays at root: transient trafficking (TRAF3/BRAF precedent), no
targeting signal, OMM vs IMS split, antibodies do not separate ERK1/ERK2. References added: PMID:11884367,
PMID:18545666, PMID:15030409, PMID:19847302.

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Two GO:0005794 rows: IEA GO_REF:0000117 (ARBA00028708) and TAS PMID:19565474 (UniProt), both
  `located_in`. Both stay MARK_AS_OVER_ANNOTATED; reasons rewritten (the old reason argued
  "non-core", which is a different action).
- Check: no readable paper places ERK2 at the Golgi with a marker. The marker-controlled study of the
  Golgi ERK pool, PMID:16533948 (full text cached; Shaul and Seger 2006, PMC2063732), finds the pool is
  the ERK1 splice form ERK1c [source: PMID:16533948 "Interestingly, these ERKs were not found to be associated with the fragmented Golgi"] [source: PMID:16533948 "the monophosphorylated ERK colocalized with ERK1c but not with ERK1/2"].
  PMID:23241949 notes MEK1-driven Golgi fragmentation reported independent of ERK1/ERK2. ERK2
  phosphorylates GRASP55 in mitotic extracts (PMID:11408587, abstract only) - a Golgi substrate, not a
  localization.
- PMID:19565474 (the TAS source, a Seger-lab review) is abstract-only and its abstract does not name
  the Golgi; no PMCID. UNDECIDED was the close alternative for the TAS row.
- Newly cached and cited: PMID:16533948, PMID:11408587.

## ERK2 in endothelial shear signaling

Bao et al. provide the primary IDA evidence for GO:0097700. They varied the temporal profile of laminar flow in human endothelial cells and compared impulse flow with static controls. The 7.5-fold value is for ERK2, and the MEK inhibitor does not distinguish the ERKs in the gene-expression experiment. [source: PMID:10775139 "Relative to static controls, impulse flow stimulated the phosphorylation of ERK1/ERK2 8.5- to 7.5-fold, respectively at 10 min, as well as the mRNA expression of c-fos 51-fold at 30 min, and Cx43 8-fold at 90 min."] A smooth ramp inhibited ERK1/ERK2 activation. [source: PMID:10775139 "In contrast, ramp flow was unable to significantly induce gene expression and even inhibited the activation of ERK1/ERK2."]

Hu et al. independently measured ERK2 activation in human endothelial cells exposed to shear. [source: PMID:9789737 "Potent activation (10-fold) of extracellular signal-regulated kinase (ERK2), a member of the MAPK family, occurred within 10 min of shear stress (5 dynes/cm2), whereupon rapid inactivation ensued."] They also tracked ERK2 movement. [source: PMID:9789737 "Translocation of ERK2 from the cytoplasm to the nucleus was observed in shear-stressed endothelial cells."] The abstract leaves the waveform unspecified. These experiments answer the isoform question for endothelial shear. The pooled stretch readout in PMID:23977025 remains a separate observation.

Cuvelier et al. separated the perfused 3D10 cells from the endothelial monolayer before immunoblotting. In IL-4-stimulated HUVECs, the phospho-ERK2 signal increased with adhesion under flow compared with buffer perfusion. Static adhesion did not reproduce the effect. [source: PMID:16172263 "When these experiments were performed under static conditions, no change in ERK2 phosphorylation was observed (Fig. 3, C and D), suggesting that ERK2 activation by 3D10 cells was shear dependent."] The authors distinguished the ERK isoforms by densitometry. [source: PMID:16172263 "In some experiments, ERK1 was also phosphorylated after 3D10 cell adhesion; however, densitometry revealed that only the increase in ERK2 phosphorylation was significant (P < 0.05; not depicted)."] They identified receptor ligation under laminar shear as the stimulus. [source: PMID:16172263 "The signaling through VCAM-1 and E-selectin that we observed was not the result of initiation of shear stress, but rather the result of adhesion molecule ligation in the presence of laminar shear stress."]

QuickGO exact-term queries for GO:0097700 on 2026-12-31 returned human AKT1 (P31749) and PDPK1 (O15530), both TAS from Reactome R-HSA-9856530. They provide one pathway-curation precedent for downstream kinases. ERK1 (P27361), p38α (Q16539) and ERK2 (P28482) had no exact hit. The chemokine signaling and ERK-cascade processes already reviewed for MAPK1 do not identify endothelial laminar shear as their stimulus. The core molecular function remains MAP kinase activity.
