# HCRT (orexin/hypocretin neuropeptide precursor, UniProt O43612) — review notes

## Sources used

- `HCRT-goa.tsv` (QuickGO snapshot): 49 rows, **no experimental evidence code** —
  11 IBA (GO_REF:0000033, PANTHER), 29 IEA (GO_REF:0000107 Ensembl Compara from rat
  `UniProtKB:O55232` / mouse `UniProtKB:O55241`, GO_REF:0000002 InterPro, GO_REF:0000044
  UniProt-SubCell, GO_REF:0000108 GOC inference), 4 ISS (GO_REF:0000024 and PMID:23700511),
  7 TAS (Reactome ×5, ProtInc ×2 on PMID:9419374).
- `HCRT-uniprot.txt`. Every FUNCTION and SUBCELLULAR LOCATION line is
  `ECO:0000250|UniProtKB:O55232` (By similarity, rat); the only `ECO:0000269` lines are
  TISSUE SPECIFICITY (PubMed:9491897) and DISEASE (PubMed:10973318).
- `HCRT-deep-research-affinage.md` (6 PMIDs; checked below).
- Literature: Europe PMC + NCBI eutils searches on the human peptides, the human receptors,
  human narcolepsy, and the rodent sources behind the ISS/Ensembl rows. GO ids checked in OLS.

## Summary of core function

HCRT encodes prepro-orexin, cleaved to two secreted neuropeptides, orexin-A
(hypocretin-1) and orexin-B (hypocretin-2), made by a small population of lateral/posterior
hypothalamic neurons. The peptides' own molecular work is ligand work: they bind and
activate the class A GPCRs HCRTR1/OX1R and HCRTR2/OX2R, with orexin-A acting at both and
orexin-B preferring OX2R, and receptor activation drives Gq/PLC signalling in the target
cell. Everything else attributed to HCRT — arousal/sleep-wake state, feeding, locomotor
activity, thermogenesis, autonomic and endocrine effects — is downstream of that single
ligand step and is performed by receptor-bearing cells, so under the repository's
participation standard the process terms that belong to HCRT itself are the neuropeptide
signalling/behavioural terms it initiates as the ligand, not the ion-channel- and
transcription-level events in the responding neuron.

**This is a curation gap, not a knowledge gap.** Direct human experimental evidence exists
for (i) activation of the human receptors by the orexin peptides, (ii) a structure of the
human OX2R with the endogenous peptide bound, (iii) presence of the peptide in human brain,
plasma and CSF, and (iv) human loss of function (narcolepsy type 1 hypocretin deficiency,
plus one HCRT mutation). None of it is in GOA for O43612.

## Human experimental evidence by GO aspect

### Molecular function

- **GO:0005184 neuropeptide hormone activity** (and parent-level `GO:0048018 receptor
  ligand activity`) — **IDA**. Orexin-A/orexin-B activate the cloned *human* receptors in
  recombinant cells: [source: PMID:10498827 "the pharmacology of the recombinant human orexin receptors was studied using FLIPR"], [source: PMID:10498827 "In conclusion, orexins cause a phospholipase C-mediated release of calcium from intracellular stores, with subsequent calcium influx."]; [source: PMID:12606634 "we have compared the abilities of orexin-A and orexin-B and variants of orexin-A to activate different Ca(2+) responses (influx and release) in human OX(1) and OX(2) receptor- expressing Chinese hamster ovary cells"];
  [source: PMID:18599270 "In HEK-293 cells stably over-expressing recombinant human OX2R, orexin-A/B resulted in a rapid, dose and time dependent increase in activation of ERK(1/2) and p38 MAPK"]. Also at the human receptor in the Affinage-cited EMPA paper:
  [source: PMID:19751316 "EMPA competitively antagonized orexin-A- and orexin-B-evoked accumulation of [(3)H]IP at hOX(2) receptors with pA(2) values of 8.6 and 8.8 respectively."].
  Native human tissue: [source: PMID:11600547 "Both orexins A and B stimulated catecholamine secretion from pheochromocytoma slices"], [source: PMID:11600547 "Orexins A and B (10(-8) mol/liter) increased IP3, but not cAMP production, by tumor slices, and the effect was blocked by the PLC inhibitor U-73122."].
- **GO:0031772 type 2 orexin receptor binding** — **IPI/IDA**. Cryo-EM of the active human
  receptor with the endogenous peptide: [source: PMID:33547286 "Here we report cryo-electron microscopy structures of active-state OX2R bound to an endogenous peptide agonist and a small-molecule agonist."], [source: PMID:33547286 "The extended carboxy-terminal segment of the peptide reaches into the core of OX2R to stabilize an active conformation"].
- **GO:0031771 type 1 orexin receptor binding** — **IPI**. Direct competition binding at
  the human OX1R, and the structural basis of orexin-A recognition by hOX1R:
  [source: PMID:14691055 "Competition studies in whole cells revealed that the native orexin peptides display a low affinity for the OX(1) receptor, with orexin-A displaying a approximately five-fold higher affinity than orexin-B (K(i) values of 318+/-158 and 1516+/-597 nm, respectively)."]; [source: PMID:26950369 "The hOX1R structures also reveal a conserved amphipathic α-helix, in the extracellular N-terminal region, that interacts with orexin-A and is essential for high-potency neuropeptide activation at both receptors."].
  Caveat: the Ki values in PMID:14691055 (whole-cell, non-peptide radioligand displacement)
  are orders of magnitude weaker than the functional pEC50s; the binding claim is safe, the
  affinity figure is assay-dependent.
- Peptide-level structures of the *human* peptides exist but support identity/conformation,
  not an activity: orexin-B [PMID:10583376] and orexin-A [PMID:15479620] solution NMR, and
  the alanine-scan/truncation SAR at the human receptors [PMID:14971895].

### Biological process

- **GO:0030431 sleep** — **IMP** (human loss of function). [source: PMID:10973318 "One Hcrt mutation, impairing peptide trafficking and processing, was found in a single case with early onset narcolepsy."], [source: PMID:10973318 "most cases of human narcolepsy are associated with a deficient hypocretin system"]. Supporting human measurements:
  [source: PMID:11558795 "We conclude that the hypocretin ligand is deficient in most cases of human narcolepsy, providing possible diagnostic applications."], [source: PMID:11055430 "Here we show that human narcoleptics have an 85%-95% reduction in the number of Hcrt neurons."],
  [source: PMID:12374492 "Hypocretin-1 levels below 110 pg/mL were diagnostic for narcolepsy."].
  Note the ladder: the HCRT *mutation* row is a genuine IMP; the deficiency/cell-loss papers
  establish loss of the gene product's signal in patients but not a lesion in the gene, so a
  curator would cite them as supporting (IC/IEP-like) rather than as the IMP.
- **GO:0007218 neuropeptide signaling pathway** — the ligand step of the pathway is HCRT's
  own; supported by the human-receptor activation papers above (IDA).
- **GO:0007200 phospholipase C-activating G protein-coupled receptor signaling pathway** —
  **IDA** at the human receptors ([PMID:10498827], [PMID:11600547] quotes above).
- Feeding: the orexigenic effect is rodent (see below). The only human-side data are
  correlative ([source: PMID:11558795 "CSF leptin and adjusted BMI were significantly higher in patients versus controls."]), so human feeding evidence is **not** IDA/IMP-grade.

### Cellular component

- **GO:0005576 extracellular region** — **IDA** in human. [source: PMID:11179609 "This study has shown for the first time the presence of orexin-A in human plasma."];
  [source: PMID:11558795 "Hypocretin-1 was measurable (169 to 376 pg/ml) in all controls."].
- Human brain localisation (peptide, not a specific organelle):
  [source: PMID:10822113 "The highest concentration of orexin-A-like immunoreactivity in the human brain was found in hypothalamus (17.8 +/- 4.3 pmol/g wet weight, mean +/- SEM, n = 7), followed by thalamus, medulla oblongata, and pons."],
  [source: PMID:10822113 "These findings suggest that orexin-A is produced in the hypothalamus and transported to various brain regions via axons."]; human hypothalamic Ox-ir neurons across
  ages [source: PMID:25212464 "These results demonstrate a decrease in Ox expression with normal human maturation and aging."]; human axonal distribution [source: PMID:12946023 "Human narcolepsy is correlated with a greatly reduced number of hypocretin (orexin) containing neurons and axons, and an elevated level of hypothalamic gliosis."]. None of these resolves the
  vesicle-level compartment in human tissue — that claim is rat-only (next section).

## Non-human evidence behind the ISS / Ensembl rows

The ISS rows (GO_REF:0000024, `UniProtKB:O55232` = rat Hcrt) and the GO_REF:0000107 rows
(Ensembl Compara from rat O55232 or mouse O55241) rest on:

- **Rat, founding papers.** [source: PMID:9419374 "Hcrt immunoreactivity is associated with large granular vesicles at synapses."] and [source: PMID:9419374 "One of the Hcrt peptides was excitatory when applied to cultured, synaptically coupled hypothalamic neurons, but not hippocampal neurons."] — this is the sole source for the `rough endoplasmic reticulum`, `cytoplasmic
  vesicle`, `synapse`, `synaptic vesicle`, `chemical synaptic transmission` and
  `excitatory postsynaptic potential` claims, and for UniProt's SUBCELLULAR LOCATION block.
  [source: PMID:9491897 "We have identified two novel neuropeptides, both derived from the same precursor by proteolytic processing, that bind and activate two closely related (previously) orphan G protein-coupled receptors."], [source: PMID:9491897 "When administered centrally to rats, these peptides stimulate food consumption."], [source: PMID:9491897 "prepro-orexin mRNA level is up-regulated upon fasting"] — behind `eating behavior`,
  `feeding behavior` and `response to starvation`.
- **Mouse.** [source: PMID:10481909 "orexin knockout mice exhibit a phenotype strikingly similar to human narcolepsy patients, as well as canarc-1 mutant dogs, the only known monogenic model of narcolepsy."] — the sleep/arousal role. The one ISS row with a real reference,
  `GO:0120162` on PMID:23700511, is mouse: [source: PMID:23700511 "Brown preadipocytes in OX-null mice display undifferentiated histological appearance and fail to support both diet- and cold-induced thermogenesis."], [source: PMID:23700511 "We show that the OXR1-null mice phenocopies the differentiation defect observed in the ligand-null mice indicating that OXR1 relays OX's differentiation and thermogenic function."].
- **Dog.** [source: PMID:21525270 "We conclude that Hcrt-r2 is a vital element in a feedback loop integrating Hcrt, acetylcholine, and norepinephrine function."] — a receptor-side result.
- Note on species identity: orexin-A is identical in human and rat, and human/rat orexin-B
  differ by one residue, so the "orexin-A/orexin-B" used in the human-receptor pharmacology
  papers is the human sequence; the rodent dependence is in the *in vivo* and localisation
  claims, not in the ligand chemistry.

## Per-row verdicts (`HCRT-goa.tsv`)

Rows are grouped by term; every row in the file is covered, with its evidence codes listed.

### Molecular function

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0005184 neuropeptide hormone activity | IBA, IEA(rat) | ACCEPT | Core. Now directly supported in human by PMID:10498827 / PMID:12606634 / PMID:19751316; the row should be upgradeable to IDA. |
| GO:0031771 type 1 orexin receptor binding | IBA, IEA(rat) | ACCEPT | Core ligand interaction; human direct evidence PMID:14691055, PMID:26950369. |
| GO:0031772 type 2 orexin receptor binding | IBA, IEA(rat) | ACCEPT | Core; human cryo-EM complex PMID:33547286. |

### Biological process

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0030431 sleep | IBA (zebrafish ortholog) | ACCEPT | Core; human IMP available (PMID:10973318) plus mouse KO (PMID:10481909). |
| GO:0007218 neuropeptide signaling pathway | IEA(InterPro) | ACCEPT | The ligand step of this pathway is HCRT's own work. |
| GO:0042755 eating behavior | IBA, IEA(rat) | ACCEPT | Second core process; rat ICV administration (PMID:9491897). |
| GO:0007631 feeding behavior | IEA(InterPro) | MODIFY → GO:0042755 | Parent of the eating-behavior term the gene already carries; same claim, less precise. |
| GO:0042594 response to starvation | IBA (zebrafish) | KEEP_AS_NON_CORE | Evidence is fasting-induced *prepro-orexin mRNA* up-regulation (PMID:9491897); the gene responds, it does not perform starvation response. |
| GO:0007200 PLC-activating GPCR signaling pathway | IEA(rat) | ACCEPT | Measured directly for the human peptides at human receptors (PMID:10498827, PMID:11600547). |
| GO:0007204 positive regulation of cytosolic calcium ion concentration | IEA(rat) | KEEP_AS_NON_CORE | The immediate measured consequence of ligand binding, but the Ca2+ rise is the target cell's work; keep, not core. |
| GO:0051928 positive regulation of calcium ion transport | IEA(rat) | MARK_AS_OVER_ANNOTATED | Channel-level transport step performed by the responding neuron's channels, traced only through an Ensembl rat projection. |
| GO:0043267 negative regulation of potassium ion transport | IEA(rat) | MARK_AS_OVER_ANNOTATED | Same: K+ conductance is the postsynaptic channel's activity, not the peptide's. |
| GO:0060079 excitatory postsynaptic potential | IEA(rat) | KEEP_AS_NON_CORE | Rat neuron excitation (PMID:9419374); a postsynaptic event the ligand triggers, peripheral to HCRT's own function. |
| GO:0051971 positive regulation of transmission of nerve impulse | IBA, IEA(rat) | KEEP_AS_NON_CORE | True of the peptide's excitatory action, but network-level. |
| GO:0051970 negative regulation of transmission of nerve impulse | IEA(rat) | MARK_AS_OVER_ANNOTATED | Opposite sign to the positive row from the same rat projection; no traced source, and a net inhibitory effect would be circuit-mediated. |
| GO:0046928 regulation of neurotransmitter secretion | IBA, IEA(rat) | KEEP_AS_NON_CORE | Presynaptic modulation by the ligand; rodent, non-core. |
| GO:0001659 temperature homeostasis | IBA, IEA(rat) | KEEP_AS_NON_CORE | Rodent thermoregulation via OX1R (PMID:23700511); real but peripheral. |
| GO:0120162 positive regulation of cold-induced thermogenesis | IEA(mouse), ISS PMID:23700511 | KEEP_AS_NON_CORE | Mouse ligand-null BAT phenotype; the only ISS row with a traceable reference, and it checks out. |
| GO:0042756 drinking behavior | IEA(rat) | KEEP_AS_NON_CORE | Rodent behavioural effect of central orexin. |
| GO:0048149 behavioral response to ethanol | IEA(rat) | KEEP_AS_NON_CORE | Rat/zebrafish ectopic-Hcrt ablation (PMID:36301208); peripheral. |
| GO:0097305 response to alcohol | IEA(rat) | KEEP_AS_NON_CORE | Same evidence line; "response to" row, non-core. |
| GO:1901652 response to peptide | IEA(rat) | KEEP_AS_NON_CORE | Untraced rat projection, uninformative but not wrong. |
| GO:0008156 negative regulation of DNA replication | IEA(rat) | MARK_AS_OVER_ANNOTATED | Antiproliferative orexin effects in tumour cells are far downstream of the ligand step; not a replication-level activity of the peptide. |
| GO:0007268 chemical synaptic transmission | TAS PMID:9419374 | ACCEPT | HCRT is a secreted neuropeptide transmitter; note the cited paper is rat, so the human row is a TAS transfer. |

### Cellular component

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0005576 extracellular region | TAS Reactome ×5 | ACCEPT | Secreted peptide; human IDA available (plasma PMID:11179609, CSF PMID:11558795). |
| GO:0030141 secretory granule | IEA(rat) | ACCEPT | Matches the rat "large granular vesicles" result (PMID:9419374) and the peptide's regulated-secretion route. |
| GO:0099013 neuronal dense core vesicle lumen | IEA(rat) | ACCEPT | Correct compartment for a dense-core-vesicle neuropeptide; consistent with PMID:9419374. |
| GO:0008021 synaptic vesicle | TAS PMID:9419374 | MODIFY → GO:0098992 neuronal dense core vesicle (or GO:0099013) | The cited paper reports large *granular* (dense-core) vesicles, not clear-core synaptic vesicles; the gene already carries the dense-core terms. |
| GO:0045202 synapse | IEA(SubCell), ISS(rat) | ACCEPT | Release site; rat-based (PMID:9419374). |
| GO:0098794 postsynapse | IEA GO_REF:0000108 from GO:0060079 | MARK_AS_OVER_ANNOTATED | Automatic inference from the EPSP row. The peptide is released presynaptically and acts on postsynaptic receptors; being the ligand in the cleft is not residing in the postsynapse. |
| GO:0005791 rough endoplasmic reticulum | IEA(SubCell), ISS(rat) | KEEP_AS_NON_CORE | Biosynthetic compartment of the precursor (rat, PMID:9419374-era data); true but not the mature peptide's functional location. |
| GO:0031410 cytoplasmic vesicle | IEA(SubCell), ISS(rat) | MODIFY → GO:0030141 secretory granule | General parent; the specific granule/dense-core terms the gene already carries are what the evidence supports. |
| GO:0048471 perinuclear region of cytoplasm | IBA(mouse + UniProtKB:F1P0W5), IEA(mouse) | UNDECIDED | Could not trace the mouse source behind this transfer; plausible as the perikaryal rough-ER pool, but unverified. |

## Affinage check

Affinage returned 6 PMIDs, all verified against PubMed. What checked out:

- PMID:19751316 (EMPA): correct, and it is the *only* human-receptor datum Affinage supplies —
  `K(D)` 1.1 nM at hOX2 and pA2 8.6/8.8 against orexin-A/orexin-B-evoked [3H]IP are in the
  abstract verbatim. Minor imprecision: the in vivo agonist was the analogue
  [Ala(11),D-Leu(15)]orexin-B, not orexin-B.
- PMID:16774153 (anti-Hcrt autoantibodies, 3/181 patients, no phenotype correlation): correct.
- PMID:35914171 (TCR reactivity, ~11% vs ~50% activation, no cross-peptide reactivity): correct.
- PMID:36301208 (ectopic Hcrt neurons after embryonic ethanol; rat + zebrafish; ablation
  blocks anxiety/hyperlocomotion): correct; Affinage's summary omits that the paper is equally
  about MCH neurons.
- PMID:21525270 (Hcrt-r2-mutant dogs): correct, and correctly presented as a receptor-side,
  non-human result.

Errors / gaps:

- **Wrong year.** The table dates PMID:26555080 (ROHHAD sequencing) to 2022; it is
  Respir Physiol Neurobiol **2016**. Its content claim is right.
- **GO grounding is wrong on one of two terms.** `GO:0060089 molecular transducer activity`
  is the receptor side of a ligand-receptor pair, not an activity of a secreted peptide;
  `GO:0048018 receptor ligand activity` is right but is a parent of the precise term
  (`GO:0005184 neuropeptide hormone activity`). `localization: (none)` misses the
  well-supported `extracellular region` / dense-core-vesicle locations.
- **Misses every strong human paper.** No narcolepsy hypocretin deficiency
  (PMID:10973318, PMID:11055430, PMID:11558795, PMID:12374492), no human receptor
  structures (PMID:33547286, PMID:26950369), no human receptor pharmacology
  (PMID:10498827, PMID:12606634), no human peptide detection (PMID:11179609,
  PMID:10822113). Its narrative is weighted toward narcolepsy-autoimmunity negatives, which
  support no GO annotation at all. Useful as a lead list, not as a function summary.

## Open questions

1. Which chain does each row belong to? GOA treats O43612 as one entity, but
   `neuropeptide hormone activity`, the receptor-binding rows and `extracellular region`
   are properties of the mature orexin-A / orexin-B chains, while
   `rough endoplasmic reticulum` and `perinuclear region of cytoplasm` are properties of the
   precursor. Isoform/chain-level annotation would separate them.
2. Is any human-tissue evidence available for the dense-core-vesicle localisation, or does
   that claim remain rat-only (PMID:9419374)?
3. Is `GO:0098794 postsynapse` worth a ticket upstream? The GO_REF:0000108 rule that derived
   it from an EPSP annotation will keep regenerating it for every secreted ligand annotated
   to a postsynaptic-potential term.
4. `GO:0005615 extracellular space` is obsolete in the current GO release, so
   `GO:0005576 extracellular region` is the right target for the proposed human IDA row.
5. Should the OX1R affinity discrepancy (nanomolar functional potency vs micromolar
   whole-cell displacement Ki in PMID:14691055) be noted in the review, so a later curator
   does not read the binding row as a weak-affinity claim?

## Review pass: verdicts adopted and where they differ from the proposals above (2026-12-12)

Final counts over the 49 GOA rows: 18 ACCEPT, 22 KEEP_AS_NON_CORE, 4 MODIFY, 5 MARK_AS_OVER_ANNOTATED, 0 REMOVE, 0 NEW.

Departures from the per-row proposals in the table above:

- GO:0007268 chemical synaptic transmission (TAS PMID:9419374) was kept as non-core rather than accepted. The author
  statement is traceable, but orexins act as slow neuromodulators through GPCRs and that role is already captured
  precisely by GO:0007218 neuropeptide signaling pathway.
- GO:0031410 cytoplasmic vesicle (both rows) was modified to GO:0098992 neuronal dense core vesicle, as was the PINC
  GO:0008021 synaptic vesicle row, so that three rows now converge on the real storage compartment.
- GO:0048471 perinuclear region of cytoplasm was kept as non-core (perikaryal biosynthetic pool) rather than dropped;
  the is_active_in qualifier on the IBA row is noted as overstated in the row's reason.
- No NEW rows were added. The six human direct-evidence additions that were planned (GO:0005184 IDA, GO:0031771 IPI,
  GO:0031772 IPI, GO:0007218 IDA, GO:0007200 IDA, GO:0005576 IDA) are all terms that already exist in GOA, and the
  repo's GOA validator rejects action=NEW for any term present in GOA under any evidence code. The human papers
  (PMID:10498827, 12606634, 14691055, 26950369, 33547286, 11600547, 11179609, 11558795) are instead cited in the
  supported_by and additional_reference_ids of the existing rows, as the AGT review does.
- A NEW sleep IMP row from PMID:10973318 was considered and not added; see suggested_questions in the review.

Source defects raised: PINC GO:0008021 (WRONG_TERM, REPOINT to GO:0098992, PROBABLE); GOC GO:0098794
(WRONG_TERM, CHECK, OVER_PROPAGATION of an inter-ontology rule onto a diffusible ligand); two against AFFINAGE
(GO:0060089 grounding, and the PMID:26555080 year).

## Independent review fixes

Changes made after an independent review of this file (2026-12-12):

- GO:0007631 feeding behavior (IEA, InterPro IPR001704): MODIFY to GO:0042755 withdrawn. Under the 2026-11-14
  maintainer ruling a row's own evidence must support the replacement, and an InterPro2GO family mapping stops at
  feeding behavior. Feeding behavior is not imprecise on its own, so it is not TOO_GENERAL either; it is now
  KEEP_AS_NON_CORE, with the core feeding claim carried by the accepted GO:0042755 eating behavior rows.
- The OX1R core function no longer says "selective, high-affinity". PMID:14691055 reports low affinity of the native
  peptides at OX1R in antagonist-radioligand competition, and PMID:10498827 (recombinant human receptors, calcium
  readout) shows orexin-A equipotent at OX1R and OX2R with orexin-B modestly OX2R-selective. The core function now
  says this and cites PMID:10498827.
- GO:0031410 cytoplasmic vesicle (IEA SubCell, ISS): MODIFY to GO:0098992 replaced by TOO_GENERAL. Neither row's own
  source names dense core vesicles (UniProt says "large granular vesicles"), and GO:0030141 secretory granule and
  GO:0099013 neuronal dense core vesicle lumen are accepted elsewhere. This supersedes the note above that three rows
  converge on GO:0098992; only the PINC synaptic vesicle row is still repointed there.
- The sleep suggested question now names GO:0010841 positive regulation of circadian sleep/wake cycle, wakefulness
  (checked in OLS, live).
- Core location: GO:0005576 extracellular region is kept. GO:0005615 extracellular space is obsolete in the current
  GO release (OLS), so it cannot replace it.
