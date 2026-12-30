# GNRH1 (progonadoliberin-1 / GnRH-I precursor, UniProt P01148) — review notes

## Sources used

- `GNRH1-goa.tsv` (QuickGO snapshot): 35 rows, **no experimental evidence code** —
  4 IBA (GO_REF:0000033, PANTHER), 21 IEA (GO_REF:0000107 Ensembl Compara from rat
  `UniProtKB:P07490`, GO_REF:0000002 InterPro, GO_REF:0000120 from rat/mouse + InterPro +
  UniProt-SubCell), 1 ISS (GO_REF:0000024 from mouse `UniProtKB:P13562`), 9 TAS
  (Reactome ×5, plus PMID:2863757, PMID:10832105, PMID:8692981, PMID:1310542).
- `GNRH1-uniprot.txt`. Unlike HCRT, the FUNCTION block here *is* human-experimental:
  `ECO:0000269|PubMed:19535795`, `ECO:0000269|PubMed:23936060`, `ECO:0000269|PubMed:6090951`,
  `ECO:0000269|PubMed:8875443`. So UniProt already curates human evidence that GOA's
  P01148 rows do not carry.
- `GNRH1-deep-research-affinage.md` (22 PMIDs; checked below).
- Literature: Europe PMC + NCBI eutils searches on human GNRH1 mutations, GnRH action on the
  human pituitary, human GnRH immunocytochemistry/secretion, and the rodent sources behind
  the Ensembl/ISS rows. GO ids checked in OLS.

## Summary of core function

GNRH1 encodes prepro-GnRH, processed into two secreted products: the invariant mammalian
GnRH-I decapeptide (gonadoliberin-1) and the 56-residue GnRH-associated peptide (GAP).
The decapeptide's own molecular work is ligand work: released in pulses from hypothalamic
neuron terminals into the hypophyseal portal circulation, it binds and activates GNRHR on
pituitary gonadotropes, which couples to Gq/PLC → IP3/Ca2+/PKC → ERK and drives LH and FSH
synthesis and secretion. GAP has a separate, measured activity: inhibition of prolactin
secretion. Everything downstream — gametogenesis, steroidogenesis, puberty, the ovulatory
surge, estrous/menstrual cyclicity — is performed by gonadotropes and gonads, so the process
terms that belong to GNRH1 itself are the gonadotropin-secretion-regulating and
prolactin-secretion-regulating steps it drives as the ligand.

**This is a curation gap, not a knowledge gap**, and a larger one than for HCRT: the human
decapeptide's receptor binding, signalling and LH-inducing activity were measured directly
(PMID:23936060), human loss-of-function with mechanistic follow-up is published twice over
(PMID:19535795, PMID:19567835), human pituitary responsiveness to native GnRH was measured
in GnRH-deficient men (PMID:8875443), and GAP's activity was measured on *human* pituitary
cells (PMID:2692878). None of this is in GOA for P01148, which carries only IBA/IEA/ISS
plus four TAS rows whose references are mostly about cytotoxic LHRH analogues.

## Human experimental evidence by GO aspect

### Molecular function

- **GO:0005183 gonadotropin hormone-releasing hormone activity** (core) — **IDA**.
  The R31C work assays the decapeptide itself against wild type across receptor binding,
  signalling and gonadotropin output: [source: PMID:23936060 "Using different cellular models, we clearly demonstrate a dramatic reduction of the mutant decapeptide capacity to bind GnRH-receptor, to activate MAPK pathway and to trigger inositol phosphate accumulation and intracellular calcium mobilization."], [source: PMID:23936060 "In addition it is less able than wild type to induce lh-beta transcription and LH secretion in gonadotrope cells."].
  Human in vivo, native peptide on the human pituitary: [source: PMID:8875443 "We tested the hypothesis that the contour of the GnRH pulse also modulates gonadotropin output in 10 men with isolated GnRH deficiency in whom a fixed GnRH dose was administered at a constant physiologic frequency by either instantaneous bolus or by 1-, 5-, or 30-min infusions."],
  [source: PMID:8875443 "These results demonstrate that the pituitary is sensitive to subtle changes in the contour of the GnRH stimulus, with a more prolonged duration of GnRH stimulation resulting in a diminished pituitary response."]. (A curator might prefer IDA for the
  cell-based assays and treat the human infusion study as supporting; the decapeptide
  sequence is identical in human, pig, mouse and rat, so ligand identity is not in doubt in
  any of these assays — only the receptor/cell species varies.)
- **GO:0031530 gonadotropin-releasing hormone receptor binding** — **IPI** (with GNRHR).
  Direct binding of the decapeptide to the receptor is the assay in
  [PMID:23936060] (quote above); the human receptor's high-affinity GnRH binding was
  established at cloning: [source: PMID:1333190 "Binding studies of the cloned receptor demonstrate high affinity and pharmacological properties similar with the native human pituitary GnRH receptor."].
- **GO:0005179 hormone activity** — **IDA**, but for the *GAP* chain, not the decapeptide:
  [source: PMID:2692878 "Bacterially synthesized GAP inhibited PRL secretion from human pituitary cells."], [source: PMID:2692878 "At 10(-6) M GAP inhibition of prolactin release was 67.7% which was similar to that observed in rat pituitary cells (65.5%)."], and originally
  [source: PMID:2863757 "GAP was found to be a potent inhibitor of prolactin secretion and to stimulate the release of gonadotropins in rat pituitary cell cultures."].
- No structure of the **human** receptor with GnRH exists yet. The 2025 cryo-EM paper that
  UniProt cites for human function is pig and frog: [source: PMID:40523184 "Using high-resolution cryoelectron microscopy, we determined the structures of Sus scrofa and Xenopus laevis GnRHRs bound to mammal GnRH, uncovering conserved and species-specific mechanisms of receptor activation and G protein coupling."], [source: PMID:40523184 "GnRH conformation mediates high-affinity binding through key interactions with residues such as K3.32, Y6.51, and Y6.52."] (the paper calls it a conserved U-shaped
  conformation). The *ligand* in those structures is the mammalian
  (hence human-identical) decapeptide, so it supports `GO:0031530` by sequence identity of
  the ligand while the receptor is non-human — an ISS-flavoured structural datum, not an
  IDA/IPI one for the human pair.

### Biological process

- **GO:0032278 positive regulation of gonadotropin secretion** (and/or
  `GO:0033686 positive regulation of luteinizing hormone secretion`,
  `GO:0046881 positive regulation of follicle-stimulating hormone secretion`) —
  **IMP** from human loss of function plus **IDA** from the ligand assays.
  [source: PMID:19535795 "This mutation results in an aberrant peptide lacking the conserved GnRH decapeptide sequence, as shown by the absence of immunoreactive GnRH when expressed in vitro."], [source: PMID:19535795 "This isolated autosomal recessive GnRH deficiency, reversed by pulsatile GnRH administration, shows the pivotal role of GnRH in human reproduction."];
  [source: PMID:19567835 "Our results establish mutations in GNRH1 as a genetic cause of nIHH."],
  [source: PMID:19567835 "In 1 patient with severe congenital nIHH (with micropenis, bilateral cryptorchidism, and absent puberty), a homozygous frameshift mutation that is predicted to disrupt the 3 C-terminal amino acids of the GnRH decapeptide and to produce a premature stop codon was identified."]. PMID:19535795 is the model case for an IMP with mechanistic
  follow-up: patient genotype, in vitro demonstration that the mutant precursor yields no
  immunoreactive GnRH, and rescue by the peptide.
- **GO:1902721 negative regulation of prolactin secretion** — **IDA** for GAP, on human
  cells [PMID:2692878] (quotes above). This is the one GNRH1 process claim measured directly
  in human tissue, and GOA carries no row for it.
- Human cognition/olfaction (a non-reproductive role) rests on administered GnRH:
  [source: PMID:36048943 "Epigenetic, cellular, chemogenetic, and pharmacological interventions that restore physiological GnRH levels abolish olfactory and cognitive defects in Ts65Dn mice, whereas pulsatile GnRH therapy improves cognition and brain connectivity in adult DS patients."] — mouse for the gene-level claim, human only as therapy. Not annotation-grade
  for a human process row.
- Peripheral/autocrine human claims are weaker and all come from tumour cell lines:
  [source: PMID:10832105 "More than 80% of human ovarian cancers express LHRH and its receptor."],
  [source: PMID:10832105 "These findings suggest that LHRH produced by human ovarian cancer cells might act as a negative autocrine regulator of proliferation."].

### Cellular component

- **GO:0005576 extracellular region** — **IDA** in human. Pulsatile release from human
  hypothalamic explants: [source: PMID:2657474 "Fetal human MBHs released GnRH in discrete pulses, with a periodicity of approximately 1 h."], [source: PMID:2657474 "Adult human MBHs also released GnRH in a pulsatile manner, with a periodicity of 60-100 min."]; release from human
  placental cells [source: PMID:2156890 "The aim of the present study was to evaluate whether steroid hormones or opiate receptor agonists participate in the mechanisms regulating the release of immunoreactive GnRH (irGnRH) from cultured human placental cells."].
- **GO:0043204 perikaryon / GO:0043679 axon terminus** — **IDA** in human.
  [source: PMID:2036986 "In all six brains examined, cell bodies were concentrated in the preoptic area and basal hypothalamus, but were also evident in the septal region, anterior olfactory area, and cortical and medial amygdaloid nuclei."], [source: PMID:2036986 "GnRH-containing fibers were observed within the hypothalamus (predominantly infundibular region and preoptic area), septum, stria terminalis, ventral pallidum, dorsomedial thalamus, olfactory stria, and anterior olfactory area."]; the hypophysiotropic terminal field in human:
  [source: PMID:25247878 "KP-IR, NKB-IR and SP-IR plexuses intermingled, and established occasional contacts, with hypophysiotropic GnRH fibers in the postinfundibular eminence and through their lengthy course while descending within the infundibular stalk."].

## Non-human evidence behind the ISS / Ensembl rows

- **Rat (`UniProtKB:P07490`, GO_REF:0000107)** is the source of 20 of the 21 Ensembl rows —
  every `response to ...`, cycle and vesicle/neurite term. The best-characterised rat/primate
  mechanisms behind them: autocrine GnRH signalling in fetal rat GnRH neurons
  [source: PMID:15184526 "These findings demonstrate that expression of GnRH receptor, GnRH-dependent activation of Ca2+ signaling, and autocrine regulation of GnRH release are characteristics of early fetal GnRH neurons"], and soma-dendritic release — which is the
  evidence shape behind `dendrite`/`perikaryon`/`neurosecretory vesicle` — demonstrated in
  **monkey**, not rodent, neurons [source: PMID:21896672 "cultured GnRH-1 neurons derived from monkey embryos were labeled with the lipophilic dye, FM1-43"], [source: PMID:21896672 "These results suggest that GnRH-1 neurons have the capacity to release the peptide from the soma and dendrites."].
- **Mouse (`UniProtKB:P13562`, ISS GO_REF:0000024, and the `hpg` mouse)** is the classical
  gene-level loss of function: [source: PMID:3024317 "Hereditary hypogonadism in the hypogonadal (hpg) mouse is caused by a deletional mutation of at least 33.5 kilobases encompassing the distal half of the gene for the common biosynthetic precursor of gonadotropin-releasing hormone (GnRH) and GnRH-associated peptide (GAP)."] with transgenic rescue
  [source: PMID:3097822 "Introduction of an intact GnRH gene into the genome of these mutant mice resulted in complete reversal of the hypogonadal phenotype."], [source: PMID:3097822 "Pituitary and serum concentrations of luteinizing hormone, follicle-stimulating hormone, and prolactin were restored to those of normal animals."]. Neither mouse paper is cited
  anywhere in the GOA file or by Affinage, although the ISS row transfers from mouse.
- Extracellular turnover of the decapeptide is done by ACE, not by GNRH1 — a useful
  participation check: [source: PMID:2983326 "We investigated the hydrolysis of luteinizing hormone-releasing hormone (LH-RH) by homogeneous human ACE."].

## Per-row verdicts (`GNRH1-goa.tsv`)

Rows grouped by term; every row in the file is covered, with its evidence codes listed.

### Molecular function

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0005183 gonadotropin hormone-releasing hormone activity | IBA, IEA(GO_REF:0000120), TAS PMID:10832105 | ACCEPT | Core activity; directly measured for the human decapeptide (PMID:23936060) and in GnRH-deficient men (PMID:8875443). Note the TAS reference (ovarian-cancer autocrine antiproliferation) does not itself demonstrate the activity; the term is still right. |
| GO:0031530 gonadotropin-releasing hormone receptor binding | IBA | ACCEPT | Core; direct binding assay in PMID:23936060, receptor-side affinity in PMID:1333190. |
| GO:0005179 hormone activity | IEA(InterPro), TAS PMID:2863757 | ACCEPT | Correct for the GAP chain, whose hormone activity is measured on human pituitary cells (PMID:2692878). Not MODIFY: narrowing to GO:0005183 would lose the GAP claim, and GO:0005183 is already asserted for the decapeptide. |

### Biological process

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0023051 regulation of signaling | IBA | TOO_GENERAL | True but uninformative once `gonadotropin hormone-releasing hormone activity` / receptor binding are asserted; the IBA row's own evidence supports nothing deeper, so not MODIFY. |
| GO:0007165 signal transduction | TAS PMID:8692981 | TOO_GENERAL | Same; and the cited paper is cytotoxic LHRH-analogue chemistry — [source: PMID:8692981 "also retain the high binding affinity of the peptide hormone portion of the conjugates to rat pituitary receptors for LH-RH"] — which supports receptor binding at best, in rat. |
| GO:0007267 cell-cell signaling | TAS PMID:1310542 | TOO_GENERAL | Entailed by the hormone-activity rows; the cited paper is again analogue chemistry — [source: PMID:1310542 "Most of the monosubstituted agonistic analogues showed high affinities for the membrane receptors of human breast cancer cells"]. |
| GO:0042698 ovulation cycle | IEA(rat) | KEEP_AS_NON_CORE | GnRH drives the preovulatory surge, but the cycle is executed by pituitary and ovary; rat projection. |
| GO:0044849 estrous cycle | IEA(rat) | KEEP_AS_NON_CORE | Rodent-specific physiology; same reasoning. |
| GO:0007565 female pregnancy | IEA(rat) | KEEP_AS_NON_CORE | Placental GnRH expression is real in human (PMID:2156890) but the process is not GNRH1's own work. |
| GO:0030238 male sex determination | IEA(rat) | MARK_AS_OVER_ANNOTATED | Sex determination is an embryonic, SRY-level process; GnRH acts on puberty and gonadal function, well after it. |
| GO:0033087 negative regulation of immature T cell proliferation | IEA(rat) | MARK_AS_OVER_ANNOTATED | Thymic/immunological side effect of GnRH in rodents; not a GNRH1 function. |
| GO:0043066 negative regulation of apoptotic process | IEA(rat) | MARK_AS_OVER_ANNOTATED | Downstream cell-fate outcome in receptor-bearing cells; untraced rat projection. |
| GO:0033574 response to testosterone | IEA(rat) | KEEP_AS_NON_CORE | Steroid feedback on GnRH expression/release — the gene responds, non-core. |
| GO:0043434 response to peptide hormone | IEA(rat) | KEEP_AS_NON_CORE | Same shape (kisspeptin/other feedback), general. |
| GO:1990637 response to prolactin | IEA(rat) | KEEP_AS_NON_CORE | Same shape; interesting given GAP's reciprocal action on prolactin. |
| GO:0032496 response to lipopolysaccharide | IEA(rat) | KEEP_AS_NON_CORE | Inflammatory suppression of the axis; rat. |
| GO:0034695 response to prostaglandin E | IEA(rat) | KEEP_AS_NON_CORE | Secretagogue response in rat hypothalamus. |
| GO:0035864 response to potassium ion | IEA(rat) | KEEP_AS_NON_CORE | Almost certainly the depolarisation-evoked-release experiments (cf. PMID:21896672); a response term, non-core. |

### Cellular component

| Term | Rows | Action | Reason |
|---|---|---|---|
| GO:0005576 extracellular region | IBA, IEA(GO_REF:0000120), ISS(mouse), TAS Reactome ×5 | ACCEPT | Core location of both products; human IDA available (PMID:2657474, PMID:2156890). |
| GO:1990008 neurosecretory vesicle | IEA(rat) | ACCEPT | Correct packaging compartment for the regulated-secretion peptide; supported in primate neurons (PMID:21896672). |
| GO:0043679 axon terminus | IEA(rat) | ACCEPT | Site of release into the portal circulation; directly seen in human (PMID:25247878, PMID:2036986). |
| GO:0043204 perikaryon | IEA(rat) | KEEP_AS_NON_CORE | Human IHC shows somatic peptide (PMID:2036986) and soma release is primate-documented, but the functional site is the terminal field. |
| GO:0030425 dendrite | IEA(rat) | KEEP_AS_NON_CORE | Soma-dendritic release (PMID:21896672, monkey); secondary to axonal release. |
| GO:0005798 Golgi-associated vesicle | IEA(rat) | KEEP_AS_NON_CORE | Biosynthetic/processing route of the precursor, not the mature peptide's functional location. |
| GO:0098556 cytoplasmic side of rough endoplasmic reticulum membrane | IEA(rat) | MARK_AS_OVER_ANNOTATED | Topology artefact: prepro-GnRH is translocated into the ER *lumen* via its signal peptide; a secreted precursor does not sit on the cytoplasmic face. |

## Affinage check

Affinage returned 22 PMIDs. Spot-checked against PubMed; the content claims are accurate in
every case I verified, including the two human-genetics entries (PMID:19535795 frameshift with
absence of immunoreactive GnRH; PMID:19567835 homozygous frameshift plus heterozygous
decapeptide/GAP variants), PMID:1333190 (human GnRHR cloning and binding),
PMID:12537774 (PLC/IP3/Ca2+/PKC and desensitisation), PMID:2863757 (GAP as prolactin
inhibitor), PMID:36048943 (Ts65Dn rescue *and* an adult-patient arm) and PMID:21896672
(soma-dendritic release). What is wrong or missing:

- **Year errors in the dated-findings table.** PMID:9886846 is dated 2002 but is
  Endocrinology **1999**; PMID:11750725 is dated 2002 but is Arch Med Res **2001**.
  (Both content claims are right.)
- **Species omission on the soma-dendritic release entry.** PMID:21896672 used
  GnRH-1 neurons derived from **monkey** embryos; Affinage's finding names no species, and
  its narrative groups it with rodent work. It also compresses the TTX result — the abstract
  blocks the *veratridine*-induced puncta change with TTX.
- **Most of the narrative is about other genes.** GnRHR signalling (PMID:11750725,
  PMID:12537774, PMID:11897687, PMID:19858197, PMID:16481592), GnRHR promoter regulation
  (PMID:9886846, PMID:11861523), a GnRHR mutation (PMID:10084584), kisspeptin/GPR54
  (PMID:19576263), phoenixin/GPR173 (PMID:27268078), Gli3 (PMID:31767679), FE65
  (PMID:21228158) and AXL/MET (PMID:23648337) are receptor- or regulator-side results.
  Under the participation standard none of them annotates GNRH1 itself; read uncritically
  they would generate exactly the downstream over-annotations this review trims.
- **Misses the strongest human functional paper for the peptide.** PMID:23936060 appears
  nowhere in Affinage's citation list even though it is the one study that assays the human
  decapeptide's receptor binding, signalling and LH induction side by side with wild type —
  i.e. the paper a curator needs for `GO:0005183` IDA and `GO:0031530` IPI. It also misses
  PMID:8875443 (human pituitary response to native GnRH), PMID:2692878 (GAP on human
  pituitary cells) and the mouse `hpg` papers (PMID:3024317, PMID:3097822) that the ISS row
  transfers from.
- Its GO grounding repeats the HCRT error: `GO:0060089 molecular transducer activity` is the
  receptor side of the pair, not an activity of a secreted hormone; `GO:0048018 receptor
  ligand activity` is right but less precise than `GO:0005183`, which GOA already carries.

## Open questions

1. Chain-level annotation again: `GO:0005183` and `GO:0031530` belong to gonadoliberin-1,
   `GO:0005179` + `negative regulation of prolactin secretion` to GAP, and
   `Golgi-associated vesicle` / `cytoplasmic side of rough ER membrane` to the precursor.
   Does the review want per-chain rows, or a note that P01148 mixes three entities?
2. For `GO:0005183` from PMID:23936060, is IDA the right code when the receptor and
   gonadotrope cells are non-human but the decapeptide ligand is sequence-identical to
   human? (Same question for the pig/frog cryo-EM structures, PMID:40523184.)
3. Is `negative regulation of prolactin secretion` (GO:1902721) acceptable for GNRH1 given
   that the activity belongs to GAP, and GOA has no isoform/chain qualifier on these rows?
4. The four TAS rows (PMID:2863757, PMID:10832105, PMID:8692981, PMID:1310542) are the only
   literature-backed rows in the file, and three of them are LHRH-analogue pharmacology
   rather than studies of the gene product. Worth flagging to GOA/Reactome as references that
   should be replaced by PMID:23936060 / PMID:19535795?
5. `GO:0098556 cytoplasmic side of rough endoplasmic reticulum membrane` looks like a
   systematic Ensembl-projection artefact for secreted precursors — is it worth a GOA ticket
   rather than a single-gene over-annotation call?

## Review pass: verdicts adopted and where they differ from the proposals above (2026-12-12)

Final counts over the 35 GOA rows: 16 ACCEPT, 13 KEEP_AS_NON_CORE, 1 TOO_GENERAL, 5 MARK_AS_OVER_ANNOTATED, 0 REMOVE,
plus 1 NEW row.

Departures from the per-row proposals in the table above:

- GO:0044849 estrous cycle was marked over-annotated, not kept: humans have a menstrual cycle, so the projected rat
  term asserts participation in a process that does not occur in this organism. The equivalent human biology stays
  on the GO:0042698 ovulation cycle row.
- GO:0007165 signal transduction (TAS PMID:8692981) was kept as non-core rather than called too general, because
  nothing asserted in this review is a descendant of it (the gene's specific contributions are GO:0005183/GO:0031530
  on the function side and GO:0032278 on the process side).
- GO:0023051 regulation of signaling (IBA) is the one TOO_GENERAL row, against the NEW GO:0032278, which is its
  descendant.
- Only one NEW row was added, GO:0032278 positive regulation of gonadotropin secretion (IMP, PMID:19567835, with
  PMID:19535795). The other three planned additions (GO:0005183 IDA, GO:0031530 IPI, GO:0005576 IDA) name terms that
  already exist in GOA, and the repo's GOA validator rejects action=NEW for any term present in GOA; PMID:23936060,
  PMID:1333190 and PMID:2657474 are therefore cited on the existing rows instead.
- A GAP row for GO:1902721 negative regulation of prolactin secretion (PMID:2692878) was considered and not added;
  the activity is recorded as a non-core core_function and the question is left for a curator.

Source defects raised: three CHECK-level WRONG_REFERENCE defects against PINC TAS rows (GO:0005183/PMID:10832105,
GO:0007165/PMID:8692981, GO:0007267/PMID:1310542) where the cited papers are tumour-autocrine or cytotoxic-analogue
chemistry rather than studies of the native human hormone; one CHECK-level WRONG_TERM against the RGD rat row
UniProtKB:P07490 GO:0098556 IDA PMID:2183089, which is topologically impossible for a signal-peptide secretory
precursor and is probably pre-embedding immuno-EM labelling of cytoplasmic membrane faces; and two against AFFINAGE
(GO:0060089 grounding, and the PMID:9886846 / PMID:11750725 year errors plus the unstated monkey species for
PMID:21896672).

## Independent review fixes

Changes made after an independent review of this file (2026-12-12):

- GnRH-associated peptide (GAP) hormone activity is no longer a core function: the review itself calls it non-core.
  The GO:0005179 TAS row (PMID:2863757, GAP, rat pituitary cells) is now KEEP_AS_NON_CORE; the GO:0005179 IEA
  InterPro2GO row stays ACCEPT as the general statement of the core GnRH hormone function. Both reasons explain that
  the two actions grade one true claim by the product each row rests on. `ai-gene-review validate` still warns on the
  mixed actions for GO:0005179; this is deliberate (the row-level `consistency_exception` is not read by that check).
- The six rat "response to" projections were checked in QuickGO by term id on rat Gnrh1 (P07490); each is a single
  RGD IEP row: GO:0032496 LPS (PMID:9075691, hypothalamic LHRH transcription after immune challenge), GO:0033574
  testosterone (PMID:9771467, thymic LHRH), GO:0034695 prostaglandin E and GO:0035864 potassium ion (PMID:3282935,
  proLHRH fragment secretion), GO:0043434 peptide hormone and GO:1990637 prolactin (PMID:7760850, Nb2 T-cell lymphoma
  line). Following projects/IEP.md (KEEP_AS_NON_CORE for a sound induction observation, MARK_AS_OVER_ANNOTATED when
  the term overstates the role) and the GAL review: LPS and prostaglandin E stay KEEP_AS_NON_CORE; testosterone
  (thymus), potassium ion (artificial depolarising stimulus), peptide hormone and prolactin (lymphoma line) are now
  MARK_AS_OVER_ANNOTATED. The rat papers are not cached, so these rows still have no quotes.
- GO:0043679 axon terminus is now KEEP_AS_NON_CORE, like dendrite and perikaryon. QuickGO shows the rat sources are
  RGD IDA rows from PMID:3044520 (axon terminus), PMID:6183141 (dendrite) and PMID:11842221 (perikaryon), not
  PMID:2036986, which is a human mapping study; the reasons now say so, and the perikaryon row quotes the human
  cell-body finding instead of the fibre finding.
- GO:0023051 regulation of signaling (TOO_GENERAL) no longer carries proposed_replacement_terms.
- The NEW GO:0032278 reason no longer says KISS1 carries the same term. QuickGO by term id: human KISS1R and GNAQ
  carry GO:0032278 (positive control), mouse and rat Kiss1 carry it by ISO from human KISS1, and human KISS1 itself
  carries only the child GO:0033686 positive regulation of luteinizing hormone secretion (IBA).
