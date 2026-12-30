# GABRA6 (Q16445) — research notes

Human GABA(A) receptor subunit alpha-6, 453 aa precursor (signal 1-19), four TM helices,
large extracellular N-terminal domain, intracellular TM3-TM4 loop. HGNC:4080, chromosome
5q34, in the GABRA1-GABRG2-GABRB2 cluster. UniProt PE 1 (evidence at protein level).

## Starting point: no positive experimental GO evidence

The GOA file (`GABRA6-goa.tsv`, 39 rows) contains **no experimental evidence code at all**.
The rows are: 9 IBA (GO_REF:0000033, PAINT node PTN008360627 / PTN001054635), 14 IEA
(InterPro2GO, UniProt SubCell, ARBA, GOC inter-ontology inference, Ensembl Compara from
mouse Gabra6 P16305), 5 NAS (ComplexPortal, citing three reviews/structure papers), 5 ISS
(4 from rat Gabra6 P30191 via GO_REF:0000024, 1 from ComplexPortal CPX-280 via
GO_REF:0000114) and 4 TAS (3 from PMID:8632757 assigned by PINC in 2003, 1 from Reactome).
Two of the ISS plasma-membrane rows are byte-identical except for their date
(20250130, 20240215) — a duplicated assertion in the GOA snapshot. *[Superseded: now recorded
only as a suspected duplicate (CHECK); see Independent review fixes.]*

Donor identities checked against the EBI proteins API and Complex Portal
(rest.uniprot.org and reactome.org are blocked in this environment):

- **UniProtKB:P30191 = GBRA6_RAT** (rat Gabra6) — donor of the four GO_REF:0000024 ISS rows.
  A one-to-one orthologue, so the transfers are sound; they are *rat*, not human, evidence.
- **UniProtKB:P16305 = GBRA6_MOUSE** (mouse Gabra6) — donor of the two GO_REF:0000107
  Ensembl Compara rows (`ensembl:ENSMUSP00000126114`). Also mouse, not human.
- **ComplexPortal:CPX-280 = "GABA-A receptor, alpha-4/beta-3/delta" (rat), 2xGabra4:2xGabrb3:Gabrd**
  — donor of the GO:1902711 ISS row. GO_REF:0000114 transfers between *homologous complexes*,
  and alpha-4 is the closest paralogue of alpha-6 (both are the delta-partnering,
  diazepam-insensitive alpha subunits), so the transfer is defensible; but Complex Portal
  itself curates five human alpha-6 complexes (CPX-2164, CPX-2951, CPX-2952, CPX-8581,
  CPX-8727, all in the UniProt DR lines), which would be the natural source.

## Biology

GABA(A) receptors are heteropentameric, GABA-gated chloride channels assembled from 19
subunit genes; GABA sites sit at beta(+)/alpha(-) interfaces and the benzodiazepine site at
the alpha(+)/gamma2(-) interface, so every ligand site is shared between two subunits and
no single subunit has the activity on its own (hence `contributes_to`).

The alpha-6 subunit is the most restricted of the six alpha subunits:

- **Cerebellar granule cells.** Human alpha-6 mRNA is in the granule cell layer of the human
  cerebellar cortex [source: PMID:8632757 "In situ hybridization histochemistry reveals the alpha 6 mRNA to be located within the granule cell layer of the human cerebellar cortex."]; UniProt
  TISSUE SPECIFICITY (ECO:0000269 on the same paper) says "Expressed in brain, in cerebellar
  granule cells."; the 2026 rat cerebellar structure paper states "The GABAAR α6 subunit is
  almost exclusively expressed at the cerebellar granule cells (27) and contributes to
  distinct receptor properties compared to the more broadly expressed α1 subunit."
  [PMID:41650215]. HPA classes the gene as tissue-enriched (brain).
- **Two receptor pools.** alpha6-beta-gamma2 receptors at Golgi-cell-to-granule-cell
  (glomerular) synapses, and extrasynaptic alpha6-beta-delta receptors that carry tonic
  inhibition: "The most popular isoforms of extrasynaptic GABAARs mediating tonic inhibition
  are α4βδ receptors in the forebrain, α6βδ receptors in the cerebellum and α1βδ receptors in
  the hippocampus" [PMID:34417930]. UniProt: "Alpha-6/GABRA6 subunits are found at both
  synaptic and extrasynaptic sites (PubMed:8632757)".
- **Distinctive pharmacology.** alpha-6-containing receptors are **diazepam-insensitive**:
  "The recombinant receptor has a diazepam-insensitive pharmacology, with negligible affinity
  for a number of classic benzodiazepines." [PMID:8632757]. The structural reason is the
  arginine that replaces the alpha-1 histidine at the benzodiazepine pocket: PZ-II-029 "is
  also observed to bind at the α6+/γ2− pocket ... the hydrogen bond with α1-H101 is
  substituted by a weaker π-cation interaction with α6-R100" [PMID:41650215]; PMID:35355020
  notes "'classical' benzodiazepines do not bind α4 and α6-containing receptors due to the
  presence of R135 (α4+ numbering)". Imidazobenzodiazepines are the exception — Ro 15-1788
  (flumazenil) and Ro 15-4513 act as *agonists* at human alpha6-beta2-gamma2
  [PMID:8632757]. alpha-6 selective pyrazoloquinolinone PAMs (PZ-II-029, DK-I-56-1) are an
  active drug programme (essential tremor, trigeminal activation, tic disorders).
- **Structure of an alpha-6 receptor.** The first structures of alpha-6-containing receptors
  were solved in 2026 from **rat** cerebellum: "we successfully purified receptors composed of
  α1 and α6 subunits from rat cerebellum and solved their cryo-EM structure from two different
  datasets", giving a beta2-alpha1-beta1-alpha6-gamma2 pentamer [PMID:41650215]. No structure
  of the human alpha-6 protein exists.

## Human experimental evidence (what GOA is missing)

Two papers assay the **human** alpha-6 protein directly:

1. **PMID:27622563** (Hernandez et al. 2016, PLoS One, full text cached). Methods:
   "cDNAs encoding human α1, α4, α5, α6, β1, β2, β3, γ1, γ2 and γ3 GABAA receptor subunit
   subtypes (GenBank accessions NM000806, NM000809, NM000810, NM000811, ...)" — NM_000811 is
   GABRA6. Wild-type human alpha6-beta2-gamma2 receptors were expressed in HEK293T cells and
   GABA-evoked whole-cell currents recorded: "Macroscopic peak currents were evoked by applying
   various concentrations of GABA for 4 s to wild type and variant α5β3γ2, α6β2γ2, α1β2γ2, and
   α5β3γ3 GABAA receptors." and "Wild type α5β3γ2 receptors displayed the highest potency for
   GABA (EC50 = 0.2 μM), followed by α6β2γ2, α1β2γ2 and α5β3γ3 receptors". Surface expression
   of the alpha-6 subunit was measured: "None of the variants reduced total or surface levels
   of α1, α4, α5, α6, β1, β2, β3, γ1, γ2, or γ3 subunits", the receptors being "incorporated
   and expressed as pentameric αβγ receptors on the cell surface". The epilepsy-cohort variant
   alpha6 Q237R reduced current density and slowed gating. This is **IDA-grade evidence on the
   human protein** for a GABA-gated chloride channel activity, for plasma-membrane location and
   for pentamer membership, and none of it is in GOA.
2. **PMID:8632757** (Hadingham et al. 1996, abstract only). Cloned the human alpha-6 cDNA and
   expressed "Recombinant human alpha 6 beta gamma 2S GABAA receptors ... in both stably
   transfected cells and Xenopus oocytes"; "A number of compounds that bind to the
   benzodiazepine site potentiated the GABA response of alpha 6 beta 2 gamma 2 receptors."
   GOA uses this paper only for three 2003 PINC **TAS** rows (plasma membrane, signal
   transduction, benzodiazepine receptor activity) — author-statement rows for a paper whose
   content is direct assay.

Disease and rodent context (not used to support annotations on the human protein):

- **R46W / childhood absence epilepsy** [PMID:21930603, abstract only; subunit species not
  stated in the cached abstract]: "we expressed wild-type (α6β2γ2L and α6β2δ) and mutant
  (α6(R46W)β2γ2L and α6(R46W)β2δ) receptors in HEK 293T cells"; mutant receptors had reduced
  current density, altered desensitization and deactivation, shorter mean open times and
  reduced surface levels of alpha6, beta2 and delta. Loss-of-function variant evidence; it
  shows what the subunit does, not an additional process.
- **Surface anchoring** [PMID:15196679, abstract only]: "We show that the alpha1 and alpha6
  subunits immobilize recombinant GABAAR in transfected cells." Relevant to the
  `inhibitory synapse assembly` IBA row (below) but done in COS-7/HEK cells.
- **Pentobarbital gating** [PMID:20109529, full text; **rat** subunit cDNAs in HEK-293T]:
  pentobarbital is a better agonist than GABA at alpha-6-containing receptors and gates them
  through a mechanism distinct from GABA (the M2-M3 lysine mutation K277M affected GABA but
  not pentobarbital sensitivity for alpha-6).
- **Ketamine selectivity** [PMID:18480294, abstract only; oocytes, and mouse knockouts]:
  "the actions of ketamine were unique to alpha6beta2delta and alpha6beta3delta receptors",
  absent in granule cells from alpha6(-/-) and delta(-/-) mice.

## Annotation-by-annotation reasoning

**Core claims accepted** (the gene is exactly what every source says it is): GABA-A receptor
activity (GO:0004890), transmitter-gated ion channel activity involved in regulation of
postsynaptic membrane potential (GO:1904315), the GABA-A receptor complex (GO:1902711),
chloride transmembrane transport (GO:1902476), GABA signalling pathway (GO:0007214),
GABAergic synaptic transmission (GO:0051932), regulation of postsynaptic membrane potential
(GO:0060078), extrasynaptic signalling via GABA (GO:0160001), and the location rows
(plasma membrane, postsynaptic membrane, postsynaptic specialization membrane, postsynapse,
dendrite membrane, cerebellar Golgi cell to granule cell synapse).

**One NEW row.** GOA has the receptor-side term (GO:0004890, which sits under
*transmembrane signaling receptor activity*, not under *channel activity*) and the
context-specific channel term (GO:1904315), but **no term stating that the channel is a
GABA-gated chloride channel**. `GO:0022851 GABA-gated chloride ion channel activity`
(checked in OLS: not obsolete; parents chloride channel activity, transmitter-gated
monoatomic ion channel activity, ligand-gated monoatomic anion channel activity) is proposed
as a NEW `contributes_to` row with IDA evidence from PMID:27622563, the human
alpha6-beta2-gamma2 recordings. GO's own comment on GO:0004890 advises exactly this pairing
("Consider also annotating to the molecular function term 'chloride channel activity ;
GO:0005254'"). It is a descendant of GO:0005216 and GO:0005230, which the gene already
carries from InterPro2GO — the justification for adding it is that those rows stop at
"some ion, some extracellular ligand", and the human recordings resolve both. *[Superseded
in part: the recordings resolve the ligand; chloride selectivity is inferred from the family.
See Independent review fixes.]*

**Redundant ancestors marked TOO_GENERAL** (true of the gene, uninformative once the
specific terms above are asserted; the action judges the term, not the row's evidence, and
the InterPro2GO/ARBA rows cannot be MODIFYed to a deeper term because their own evidence —
a domain signature match — stops at the general term):
GO:0038023 signaling receptor activity, GO:0004888 transmembrane signaling receptor activity,
GO:0005216 monoatomic ion channel activity, GO:0005230 extracellular ligand-gated monoatomic
ion channel activity, GO:0016020 membrane, GO:0006811 monoatomic ion transport, GO:0034220
monoatomic ion transmembrane transport, GO:0006821 chloride transport, GO:0007165 signal
transduction *[superseded for GO:0007165: now KEEP_AS_NON_CORE; see Independent review
fixes]*. Each was checked in OLS to be a genuine ancestor of a term asserted elsewhere
in this review (GO:1904315, GO:0004890, GO:0022851, GO:0005886, GO:1902476, GO:0007214).

**GO:0008503 benzodiazepine receptor activity (TAS, PMID:8632757) — MARK_AS_OVER_ANNOTATED.**
The cited paper's own headline result is that alpha-6-containing receptors are
diazepam-insensitive with "negligible affinity for a number of classic benzodiazepines". A
benzodiazepine-site pocket does exist at the alpha6(+)/gamma2(-) interface and some
imidazobenzodiazepines act there, so the term is not false — but (i) it is drug pharmacology,
not an evolved function of the subunit, (ii) the pocket is shared with gamma2, so a single
subunit does not `enable` it, and (iii) GO:0008503 asserts combining with benzodiazepines as a
class, which is the opposite of what this receptor is known for. Recorded as a PINC source
defect with `requested_change: CHECK` (qualifier `enables` → `contributes_to` at best).

**GO:1904862 inhibitory synapse assembly (IBA) — KEEP_AS_NON_CORE.** The PAINT node
PTN008360627 is seeded by subunits whose clustering roles are established (human GABRA1
P14867, GABRG2 P18507, mouse Gabra1/Gabra2/Gabrb3), and alpha-6, like alpha-1, immobilizes
receptors at the cell surface [PMID:15196679]. But no experiment shows alpha-6 organizing an
inhibitory synapse: a receptor subunit is the cargo that gets clustered, and a large fraction
of alpha-6-containing receptors is extrasynaptic by design. Kept, not core.
PANTHER is unreachable here, so `just phylo` could not be run and the node placement itself
was not inspected; the missing-tree-evidence warning is expected (this row is kept, not
overruled, so no tree quote is required).

**GO:0160001 extrasynaptic signaling via GABA (NAS, PMID:35355020) — ACCEPT, with a
reference query.** The claim is right for alpha-6 (cerebellar alpha6-beta-delta receptors are
*the* textbook tonic-inhibition receptor), but the cited paper assays **human alpha-4, beta-3,
delta and gamma-2L** subunits ("Stable tetracycline-inducible HEK293S TetR cell lines
expressing full-length human 4, 3 and δ subunits"; "the structures of extrasynaptic GABAARs
assembled from α4, β3 and δ subunits"), and mentions alpha-6 only in passing. PMID:34417930,
already cited on this gene, carries the alpha-6 statement explicitly, so the row is better
repointed there. Recorded as a Complex Portal `WRONG_REFERENCE` / `REPOINT` defect at
`PROBABLE` confidence (the full text was read; an author statement in a supplement could still
cover alpha-6).

## Affinage record: assessment

`GABRA6-deep-research-affinage.md` is accurate where it reports PMID:21930603 (R46W gating and
assembly) and the 1994/1997 gene-mapping papers, and it is the source of the R46W framing used
above. Defects found:

1. **Grounding is too shallow and partly wrong.** Its `molecular_activity` is
   "GO:0005215 transporter activity, GO:0060089 molecular transducer activity" — two near-root
   terms — while the obvious grounding (GABA-A receptor activity / GABA-gated chloride channel
   activity) is absent. `localization` is only "plasma membrane", with no postsynaptic or
   extrasynaptic term for a subunit whose whole interest is its synaptic/extrasynaptic split.
   `complexes` says "GABAA receptor" in free text although Complex Portal curates five human
   alpha-6 complexes.
2. **The Homer1/cAMP claim needs scrutiny.** It reports, from PMID:39665190, that in a mouse
   TBI+PTSD model Smad3/4 upregulates *cortical* Gabra6 and that "Gabra6 protein interacts with
   Homer1, activating downstream cAMP signaling". Cortical expression of Gabra6 contradicts the
   near-exclusive cerebellar granule-cell restriction documented above, and a cAMP output from
   an ionotropic chloride channel is mechanistically unexpected; it is mouse, in a disease
   model, and single-source. Nothing from it is used here.
3. **Weak items presented alongside strong ones**: the 119-fold Gabra6 reduction in
   aspartoacylase-null mice (PMID:12909286) is a microarray correlate in mouse, and the gene
   mapping papers say nothing about function.

## Open questions

- No human experimental GO annotation exists for this gene at all; PMID:27622563 and
  PMID:8632757 are both human-protein assays and should seed IDA rows upstream.
- Is there a human alpha-6 structure, or human-protein evidence for the alpha6-beta-delta
  extrasynaptic pool (all the tonic-inhibition evidence is rodent)?
- Does alpha-6 contribute anything to receptor clustering *in vivo*, or only the surface
  immobilization seen in transfected cells?
- Is the cortical Gabra6/Homer1/cAMP axis (PMID:39665190) reproducible outside the mouse
  TBI+PTSD model?

## Independent review fixes

Applied after an independent review of this file (2026-12-14):

- **GO:0007165 signal transduction (TAS, PMID:8632757): TOO_GENERAL → KEEP_AS_NON_CORE.**
  Checked in QuickGO (is_a/part_of ancestors): none of the terms this review asserts,
  including GO:0007214, GO:0160001, GO:0051932, GO:0060078 and GO:1904315, descends from
  GO:0007165, so TOO_GENERAL had no asserted specific term to point to. The earlier statement
  above that every TOO_GENERAL term is an ancestor of an asserted term no longer applies to it.
- **core_functions locations:** GO:0005886 plasma membrane removed, since GO:0045211
  postsynaptic membrane (also listed) is its descendant; the description already names the
  extrasynaptic membrane.
- **Duplicate plasma-membrane ISS rows (P30191):** the DUPLICATE_ASSERTION source defect is now
  SUSPECTED with requested_change CHECK and no cause (was CONFIRMED / DELETE_ROW /
  PRACTICE_CHANGE). In QuickGO the rat donor P30191 itself carries more than one
  UniProt-assigned plasma-membrane row (IDA and EXP from PMID:9464994, one dated 20240215), so
  the two human ISS rows may be one transfer per donor annotation rather than an error. The
  review still holds a single row for them.
- **NEW GO:0022851 (IDA, contributes_to, PMID:27622563):** wording softened. PMID:27622563
  shows GABA-gated currents directly on receptors built from human alpha-6; it did not measure
  ion selectivity, so chloride selectivity is inferred from the family (Reactome R-HSA-975340,
  UniProt FUNCTION).
- **GO:0160001 (NAS, PMID:35355020):** added a RESULTS-section quote from PMID:35355020 naming
  extrasynaptic alpha-4/6-beta-3-delta receptors, beside the existing INTRODUCTION quote.

### Second-round review fixes (PR 8914 bot findings)

- **NEW GO:0022851 (IDA kept, finding 5):** the methods of PMID:27622563 were read. The whole-cell
  recordings are chloride-based on both sides (external 142 NaCl, 8 KCl, 6 MgCl2, 1 CaCl2;
  internal 153 KCl, 1 MgCl2), the authors state that "The Cl- reversal potential was near 0 mV,
  and cells were voltage clamped at -20 mV", so the GABA-evoked current recorded from the human
  alpha-6-beta-2-gamma-2 receptor is carried by chloride. That quote was added to `supported_by`
  (METHODS) and the reason now distinguishes the two things: the ion carrying the measured current
  is shown by the paper, while selectivity for chloride - that the pore prefers it, rather than
  that these solutions offered it - is still inferred from the family (no ion-substitution or
  reversal-potential series was run). IDA kept; IC was not needed. **This supersedes** the bullet
  in the first-round section above which says only that chloride selectivity is inferred from the
  family, and the earlier wording of the row's reason to the same effect.
- **GO:0007165 TAS (finding 7):** the row had no `supported_by`. Added two: the author statement
  in its own reference PMID:8632757 that compounds at the benzodiazepine site potentiated the GABA
  response of alpha-6-beta-2-gamma-2 receptors (ABSTRACT), and the UniProt CC:FUNCTION statement
  that GABA binding opens a chloride conductance. The QuickGO ancestor check in the reason stays,
  and the verdict is unchanged (KEEP_AS_NON_CORE).
- **Findings 3 and 4** named GABRA6 as the model the other three genes were brought into line with
  (the `DUPLICATE_ASSERTION` defect on the duplicate plasma-membrane ISS rows, and complete
  `record_section` coverage); no change was needed here beyond the one section added by
  `backfill-record-sections` for the new UniProt quote on GO:0007165.
