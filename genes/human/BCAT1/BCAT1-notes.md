# BCAT1 (branched-chain-amino-acid aminotransferase, cytosolic, P54687) — review notes

## Sources used

- `BCAT1-goa.tsv` (QuickGO snapshot, 31 rows; **no experimental evidence code** —
  IBA 6, IEA 8, ISS 8, TAS 5, plus duplicated ISS blocks).
- `BCAT1-uniprot.txt` (P54687). Note the evidence split: FUNCTION, all three
  CATALYTIC ACTIVITY blocks and SUBCELLULAR LOCATION are
  `ECO:0000250|UniProtKB:P54690` (**rat** Bcat1), whereas COFACTOR
  (pyridoxal 5'-phosphate), ACTIVITY REGULATION (gabapentin) and SUBUNIT
  (homodimer) are `ECO:0000269|PubMed:16141215` — i.e. UniProt already holds
  human experimental evidence that GOA has not turned into experimental rows.
- `BCAT1-deep-research-affinage.md` (Affinage, 36 PMIDs) — leads only.
- Literature search this session: Europe PMC REST core records (abstracts quoted
  below), Consensus semantic search, OLS4 for GO ids (all ids below checked,
  non-obsolete; note `GO:0006537` is obsolete, so glutamate claims must use
  `GO:0006536`).

## Summary of core function

BCAT1 (BCATc) is the cytosolic PLP-dependent class-IV aminotransferase that
catalyses the first, reversible step of branched-chain amino acid metabolism:
leucine/isoleucine/valine + 2-oxoglutarate ⇄ the corresponding branched-chain
2-oxo acid + glutamate. Because the reaction is reversible and consumes αKG, the
enzyme works in both directions physiologically — catabolic (BCAA → BCKA +
glutamate, the brain nitrogen-donor role) and biosynthetic (BCKA → BCAA, used by
tumour cells) — and acts as a setter of intracellular αKG. Beyond catalysis it
carries a redox-active CXXC motif (antioxidant / disulfide-isomerase-like
activity) and has a reported moonlighting role in mitosis.

**Verdict on the curation-gap question: a clear and large curation gap.** Unlike
RAG2, BCAT1 has abundant direct human-protein evidence — purified recombinant
human BCATc with kinetics, several hBCATc crystal structures, inhibitor assays,
knockdown in human cells, and now human bi-allelic patient variants modelled in
hiPSCs — yet every GOA row is IBA/IEA/ISS/TAS. The ISS rows project from **rat**
P54690 even though the human enzyme has been characterised directly.

## Human experimental evidence by GO aspect

### Molecular function

- `GO:0004084` branched-chain-amino-acid:2-oxoglutarate transaminase activity —
  **IDA on purified human protein.**
  [source: PMID:9478945 "We have developed overexpression systems for the human branched-chain aminotransferase isoenzymes. The enzymes function as dimers and have substrate specificity comparable with the rat enzymes."],
  [source: PMID:9478945 "The human cytosolic enzyme appears to turn over 2-5 times faster than the mitochondrial enzyme"].
  Structure + kinetics of the human cytosolic isozyme:
  [source: PMID:16141215 "This study presents the first three-dimensional structures of human cytosolic branched-chain aminotransferase (hBCATc) isozyme complexed with the neuroactive drug gabapentin, the hBCATc Michaelis complex with the substrate analog, 4-methylvalerate, and the mitochondrial isozyme (hBCATm) complexed with gabapentin."]
  Assayable human enzyme used for inhibitor development:
  [source: PMID:16143519 "Compound 2 exhibited an IC50 of 0.8 microM in the hBCATc assays; it is an active and selective inhibitor."]
  Phospho-regulation measured on human protein:
  [source: PMID:40414328 "The crystal structures of the phosphorylation mimics at T33 and T36 were determined. The modified transaminase activity of these variants was analyzed."],
  [source: PMID:42520105 "The phosphomimetic variant BCAT, S123D, exhibited a significant reduction in transaminase activity compared with the wild type protein."]
- `GO:0052654` L-leucine:2-oxoglutarate transaminase activity — **IDA**, the one
  substrate-resolved human measurement found:
  [source: PMID:16141215 "Pre-steady state kinetics show that 1.3 mm gabapentin can completely inhibit the binding of leucine to reduced hBCATc, whereas 65.4 mm gabapentin is required to inhibit leucine binding to hBCATm."]
- `GO:0052655` / `GO:0052656` (valine / isoleucine) — no human substrate-resolved
  kinetics located; PMID:9478945 asserts specificity "comparable with the rat
  enzymes" and the rat numbers are in PMID:8381418 (below). These two rows
  remain similarity-based in substance.
- `GO:0030170` pyridoxal phosphate binding — **candidate NEW, IDA.** Already in
  UniProt with `ECO:0000269|PubMed:16141215`, and visible in the human structure
  work [source: PMID:42520105 "we identify S123 as a key phosphorylation site, located near the pyridoxal 5'-phosphate (PLP) cofactor that is important for optimal transamination"].
  Absent from the GOA snapshot entirely.
- `GO:0042803` protein homodimerization activity — **candidate NEW (modest), IDA**;
  human enzyme is a dimer (PMID:9478945 quote above; UniProt SUBUNIT from
  PubMed:16141215).
- `GO:0016209` antioxidant activity / `GO:0098869` cellular oxidant detoxification
  — **candidate NEW, IDA**, but check the construct's species in full text:
  [source: PMID:35453368 "in vitro, whereas CXXC motif mutant or WT BCAT2 could not, demonstrating for the first time a novel antioxidant role for the BCAT1 CXXC motif."]
  (the omitted clause is "Our biochemical analyses show that purified wild-type
  (WT) BCAT1 protein could metabolise H2O2", split here only because the record
  carries subscript markup inside the formula)
  The cellular arm of that paper is human (U937). A related human-protein redox
  activity is reported for both hBCAT isoforms
  [source: PMID:24094038 "Here, similar to PDI, the hBCAT proteins showed dithiol-disulfide isomerase activity that was mediated through an S-glutathionylated mechanism."] —
  relevant to `GO:0003756`, but I would not add that to BCAT1 without the
  isoform-resolved data (the co-IP/PDI-binding results in that paper are hBCATm).
- `GO:0003824` catalytic activity (row 7) is a root-level InterPro row and should
  not survive alongside the specific transaminase terms.

### Biological process

- `GO:0006552` L-leucine catabolic process — **IMP in human cells.**
  [source: PMID:39085353 "T cells increase the expression of BCAT1, a cytosolic enzyme responsible for BCAA catabolism, and SLC7A5, a major BCAA transporter."]
  (the subject of that sentence, omitted because of superscript markup in the
  record, is "TCR-activated human CD4+ T cells"),
  [source: PMID:39085353 "Inhibition of BCAT1-mediated cytosolic leucine metabolism, either with BCAT1 inhibitor 2 (Bi2) or through BCAT1, HPD, or HPDL silencing using shRNA, attenuates IL-17 production, whereas HMB supplementation abrogates this effect."]
- `GO:0009081` branched-chain amino acid metabolic process — **IMP in human
  cells**, two independent systems:
  [source: PMID:23793099 "Suppression of BCAT1 in glioma cell lines blocked the excretion of glutamate and led to reduced proliferation and invasiveness in vitro, as well as significant decreases in tumor growth in a glioblastoma xenograft model."],
  [source: PMID:29144447 "We show that BCAT1, which transfers α-amino groups from BCAAs to α-ketoglutarate (αKG), is a critical regulator of intracellular αKG homeostasis."]
- `GO:0009082` branched-chain amino acid biosynthetic process — **IMP in human
  cells; the reverse direction is real, not an artefact of the IEA row.**
  [source: PMID:42418320 "BCAT1, a cytoplasmic BCAA aminotransferase, is upregulated in claudin-low TNBC and enables tumor growth by promoting BCAA production from branched-chain ketoacids."],
  [source: PMID:40924473 "T cell-independent BCR/TLR9 costimulation, which drives malignant and autoimmune B cell states, highly induced transaminase branched chain amino acid transaminase 1 (BCAT1), which localized to lysosomal membranes to support branched chain amino acid synthesis and mTORC1 activation."]
  The old TAS row for this term is also human in origin (see row 31).
- `GO:0006536` glutamate metabolic process — **candidate NEW, IMP/IDA**; glutamate
  is the co-product and the human-brain rationale for the enzyme:
  [source: PMID:23043456 "We have studied this and report, for the first time, that the mitochondrial isoform, hBCATm is largely confined to vascular endothelial cells, whereas the cytosolic hBCATc is restricted to neurons."],
  plus the glutamate-excretion result in PMID:23793099 above. Participation test
  (CLAUDE.md): BCAT1 itself performs the transamination step that makes
  glutamate, so `involved_in` is earned rather than inferred from necessity.
- Moonlighting mitotic role — `GO:0051983` regulation of chromosome segregation,
  **IMP in human cells/organoids**, catalysis-independent:
  [source: PMID:36260995 "Here, we show that BCAT1 localizes to mitotic structures and has a non-metabolic function as a mitotic regulator."],
  [source: PMID:36260995 "we show that the BCAT1 CXXC redox motif is crucial for controlling cysteine sulfenylation specifically in mitotic cells, promoting Aurora kinase B localization to centromeres, and securing accurate chromosome segregation"].
  I would propose the regulation term rather than `GO:0007059`: the work BCAT1
  does is positioning Aurora B, not moving chromosomes.
- Human loss-of-function with mechanistic follow-up (new, 2026):
  [source: PMID:41029903 "Here, we identify compound heterozygous BCAT1 variants in a patient with a severe progressive neurodevelopmental syndrome."],
  [source: PMID:41029903 "Both disease models show profound defects in cortical neuron differentiation and neurite outgrowth."],
  [source: PMID:41029903 "metabolic analysis revealed evidence of mitochondrial dysfunction associated with increased levels of tricarboxylic acid (TCA) cycle intermediates, glutamate, and glutamine"].
  This is strong IMP-grade human genetics, but the readouts (neuron
  differentiation, TCA/mitochondrial homeostasis) are downstream metabolic
  consequences; by the participation standard BCAT1 is not performing a step of
  neuron differentiation, so I would record this in the review's notes and as
  support for the metabolic terms, not as a new neurodevelopment BP row.

### Cellular component

- `GO:0005829` cytosol — **human-supported**, though by isoform assignment and
  immunolocalisation rather than fractionation:
  [source: PMID:16141215 "The cytosolic isozyme is the predominant BCAT found in the nervous system, and only hBCATc is inhibited by gabapentin."],
  PMID:42418320 ("a cytoplasmic BCAA aminotransferase"), PMID:23043456 (human
  brain IHC, hBCATc in neurons).
- `GO:0005765` lysosomal membrane — **candidate NEW, IDA in primary human B
  cells** (PMID:40924473 quote above). Worth a `located_in` row flagged as
  condition-specific (BCR/TLR9-activated B cells).
- `GO:0005739` mitochondrion (row 1, `is_active_in`) — **wrong for this
  paralog.** The mitochondrial isozyme is BCAT2/hBCATm; the IBA row comes from a
  PANTHER family that mixes BCAT1, BCAT2 and the fungal Bat1/Bat2 proteins.
  Trap to avoid: PMID:41029903 reports mitochondrial *dysfunction* after BCAT1
  loss, not mitochondrial localisation.

## Non-human evidence behind the ISS / IEA(Ensembl) rows

- ISS rows (19–26) project from **rat** Bcat1 `UniProtKB:P54690`; the IEA
  (Ensembl) rows (15–18) project from **mouse** Bcat1 `UniProtKB:P24288`.
- Rat primary source for the catalytic and substrate-specificity claims:
  [source: PMID:8381418 "This paper presents the first complete purification of the branched chain aminotransferase (EC 2.6.1.42) from rat brain cytosol (BCATc)."],
  [source: PMID:8381418 "Both enzymes exhibited ping-pong kinetics with apparent Km values for leucine and isoleucine of about 1 and 5 mM for valine, respectively."],
  and the tissue/compartment restriction
  [source: PMID:8381418 "These data provide clear evidence that BCATc, unlike BCATm, is restricted to several highly specialized tissues."]
- Rat cDNA and PLP-orientation inference:
  [source: PMID:8530459 "The cDNA for the rat cytosolic branched chain aminotransferase (BCATc) has been cloned."]
- Mouse-side functional work behind the immune-metabolism story:
  [source: PMID:24847056 "Induction of BCATc correlates with increased Leu transamination, whereas T cells from the BCATc(-/-) mouse exhibit lower Leu transamination and higher intracellular Leu concentrations than the cells from wild type (WT) mice."]
- Rat neuronal localisation (the source of the neuron/axon claims):
  [source: PMID:15329886 "We show that BCATc is expressed only in neurons in the adult rat brain."],
  [source: PMID:15329886 "In glutamatergic neurons such as granule cells of the cerebellar cortex and of the dentate gyrus, BCATc is localized to axons and nerve terminals."]
  (Affinage paraphrased this accurately, and did label it rat.)

## Per-row quick verdicts (all 31 rows of `BCAT1-goa.tsv`, in file order)

| # | term | ev | action | reason |
|---|------|----|--------|--------|
| 1 | GO:0005739 mitochondrion (`is_active_in`) | IBA | MARK_AS_OVER_ANNOTATED | BCAT1 is the cytosolic paralog; mitochondrial activity belongs to BCAT2. PANTHER family mixes the paralogs. |
| 2 | GO:0006550 L-isoleucine catabolic process | IBA | ACCEPT | Core catabolic role; human IMP support for BCAA catabolism (23793099, 29144447), isoleucine step by enzyme specificity. |
| 3 | GO:0006574 L-valine catabolic process | IBA | ACCEPT | As row 2. |
| 4 | GO:0052654 L-leucine:2-oxoglutarate transaminase activity | IBA | ACCEPT | Core MF; human IDA available (16141215, 9478945) — upgradeable from IBA. |
| 5 | GO:0052655 L-valine:2-oxoglutarate transaminase activity | IBA | ACCEPT | Core MF; human data not substrate-resolved, rat is (8381418). |
| 6 | GO:0052656 L-isoleucine:2-oxoglutarate transaminase activity | IBA | ACCEPT | As row 5. |
| 7 | GO:0003824 catalytic activity | IEA | MARK_AS_OVER_ANNOTATED | Root-level InterPro row, uninformative beside the specific transaminase terms. |
| 8 | GO:0004084 BCAA:2-oxoglutarate transaminase activity | IEA | ACCEPT | Correct grouping term; human IDA available (9478945, 16141215, 16143519, 40414328, 42520105). |
| 9 | GO:0005737 cytoplasm | IEA | KEEP_AS_NON_CORE | Superseded by `GO:0005829` cytosol; parent-level. |
| 10 | GO:0009081 BCAA metabolic process | IEA | ACCEPT | Human IMP (23793099, 29144447). |
| 11 | GO:0009082 BCAA biosynthetic process | IEA | ACCEPT | Reverse (BCKA→BCAA) direction demonstrated in human cells (42418320, 40924473). |
| 12 | GO:0052654 | IEA (RHEA) | ACCEPT | Reaction-based; consistent with UniProt CATALYTIC ACTIVITY (RHEA:18321). |
| 13 | GO:0052655 | IEA (RHEA) | ACCEPT | As row 12 (RHEA:24813). |
| 14 | GO:0052656 | IEA (RHEA) | ACCEPT | As row 12 (RHEA:24801). |
| 15 | GO:0005829 cytosol | IEA | ACCEPT | Mouse projection, but independently true for human (16141215, 42418320, 23043456). |
| 16 | GO:0006550 L-isoleucine catabolic process | IEA | ACCEPT | Duplicate of row 2 from mouse. |
| 17 | GO:0006552 L-leucine catabolic process | IEA | ACCEPT | Human IMP now available (39085353) — upgradeable. |
| 18 | GO:0006574 L-valine catabolic process | IEA | ACCEPT | As row 3. |
| 19 | GO:0005737 cytoplasm | ISS | KEEP_AS_NON_CORE | Rat projection; cytosol is the informative term. |
| 20 | GO:0052654 | ISS | ACCEPT | Rat projection; now redundant with available human IDA. |
| 21 | GO:0052655 | ISS | ACCEPT | As row 20. |
| 22 | GO:0052656 | ISS | ACCEPT | As row 20. |
| 23 | GO:0005737 cytoplasm (`is_active_in`) | ISS | MODIFY | Right idea, wrong granularity — should be `is_active_in GO:0005829` cytosol. |
| 24 | GO:0052654 | ISS | MARK_AS_OVER_ANNOTATED | Exact duplicate of row 20 (same term, qualifier, evidence, with/from). |
| 25 | GO:0052655 | ISS | MARK_AS_OVER_ANNOTATED | Duplicate of row 21. |
| 26 | GO:0052656 | ISS | MARK_AS_OVER_ANNOTATED | Duplicate of row 22. |
| 27 | GO:0005829 cytosol | TAS | KEEP_AS_NON_CORE | Reactome assertion; the IEA/experimental routes are better. |
| 28 | GO:0005829 cytosol | TAS | KEEP_AS_NON_CORE | Duplicate of row 27 (second Reactome pathway). |
| 29 | GO:0000082 G1/S transition of mitotic cell cycle | TAS (PMID:8692959) | MARK_AS_OVER_ANNOTATED | The cited paper's cell-cycle result is a **yeast** deletion: [source: PMID:8692959 "Disruption of ECA39 which is a recessive mutation that leads to a marked alteration in the cell cycle."] and [source: PMID:8692959 "Fluorescence-activated cell sorter analyses indicate that the mutation shortens the G1 stage in the cell cycle."]. Human/mouse work in that paper is sequence conservation and the Myc site only. If any cell-cycle row is kept, the human mitotic evidence (36260995) supports `GO:0051983`, not G1/S. |
| 30 | GO:0004084 BCAA transaminase activity | TAS (PMID:6933702) | ACCEPT | Human-gene evidence, weak but real: [source: PMID:6933702 "Two human genes. BCT1 assigned to chromosome 12 and BCT2 assigned to chromosome 19, were demonstrated to code for the expression of two molecular forms of BCT."] — BCT1/chr12 is BCAT1. Replace with the human IDA rows when the review adds them. |
| 31 | GO:0009082 BCAA biosynthetic process | TAS (PMID:6933702) | ACCEPT | Same paper, and the assay is literally the biosynthetic direction: [source: PMID:6933702 "cells which lack BCT were unable to proliferate in media containing alpha-keto acids in place of the corresponding L-amino acids"]. |

## Affinage check

Checked out (PMID verified; abstract matches the stated finding): 23793099,
29144447, 28235484, 24847056 (correctly flagged as the BCATc−/− mouse),
36260995, 35453368, 37337119, 40924473, 39085353, 23758864-class transcriptional
claims not re-verified individually.

Problems:

1. **PMID:35562710 is mis-described.** Affinage's row reads "BCAT1 promotes
   osteoclast maturation through BCAA catabolism; enzymatic activity is required
   (enzymatically dead mutant abrogates maturation) ... BMC musculoskeletal
   disorders". The actual paper is *Impaired expression of BCAT1 relates to
   muscle atrophy of mouse model of sarcopenia* — mouse skeletal muscle, no
   osteoclasts: [source: PMID:35562710 "Bcat1 expression level in skeletal muscles was lower in murine and cellular models of sarcopenia than in the control groups."].
   The osteoclast/enzymatically-dead result belongs to PMID:35760874, which
   Affinage lists separately — so one finding has been duplicated onto the wrong
   paper.
2. **Year errors.** PMID:35760874 (osteoclasts) is 2022, listed as 2021;
   PMID:38340163 is listed as 2022 but is a 2024 record; PMID:36418376 and
   several 2024-labelled rows do not match their Europe PMC `pubYear`. Minor,
   but the table's "Year" column cannot be trusted.
3. **Misses the entire human-enzymology literature**, which is exactly what this
   review needed: PMID:9478945 (purified human BCATc, kinetics, dimer),
   PMID:16141215 (first hBCATc structures + pre-steady-state kinetics),
   PMID:16143519 (hBCATc inhibitor assay + structure), PMID:40414328 and
   PMID:42520105 (hBCATc phospho-variant structures and activity) — the last two
   are 2025/2026 and should have been inside its window. It also misses
   PMID:41029903 (human bi-allelic patient variants + hiPSC models),
   PMID:42418320 (human TNBC, BCAA synthesis from BCKAs), PMID:23043456 (human
   brain distribution) and PMID:24094038 (hBCAT disulfide-isomerase activity).
4. **No species labelling**, same failure as the RAG2 report: the osteoclast,
   sarcopenia, EAE and T-cell rows are mouse, and PMID:15329886 / PMID:15233768
   are rat, but nothing in the narrative distinguishes them from the human-cell
   work. Its one-line "Current model" presents all of it as human BCAT1 biology.
5. Its localization grounding (`GO:0005829 cytosol`, `GO:0005764 lysosome`,
   `GO:0005694 chromosome`) is defensible, but it does not record that the
   lysosomal localisation is conditional on BCR/TLR9 stimulation, and
   `GO:0005694` is an over-read of "localizes to mitotic structures" in
   PMID:36260995. *(Corrected in the independent-review pass below: `GO:0005764`
   is the right term under `projects/ORGANELLES.md`, and this file's earlier
   preference for `GO:0005765` was the error.)*
6. It never mentions the reversibility of the reaction, which is the single most
   important fact for deciding between `GO:0006550`/`GO:0006552`/`GO:0006574`
   and `GO:0009082` — and the one point on which the ancient TAS rows turn out
   to be right.

## Open questions

- Species of the purified protein in PMID:35453368's H2O2 assay (abstract does
  not say). Needed before adding `GO:0016209`/`GO:0098869` as human IDA.
- Human substrate-resolved kinetics for valine and isoleucine: is there a paper
  with hBCATc Km/kcat per BCAA, or does human evidence stop at leucine
  (PMID:16141215) plus the "comparable with the rat enzymes" statement
  (PMID:9478945)? Affects rows 5, 6, 21, 22, 25, 26.
- `GO:0005765` lysosomal membrane (PMID:40924473): is this constitutive or only
  in BCR/TLR9-activated B cells? Full text needed to word the row.
- Is "localizes to mitotic structures" (PMID:36260995) resolved enough for any CC
  row (spindle? centromere-proximal?), or should only the BP regulation term be
  proposed?
- PMID:41029903 is a candidate disorder on a single patient plus hiPSC models;
  worth watching for a second family before anything disease-adjacent is said.
- Isoform question: UniProt lists five isoforms and all IntAct interactions are
  on P54687-4. None of the structural/kinetic work is isoform-annotated.

## Review addendum (automated review pass, 2026-12-12)

Deviations from the verdicts proposed earlier in these notes, and why:

- **GO:0003824 catalytic activity → TOO_GENERAL, not REMOVE.** True but entailed by the four
  specific transaminase terms on the same entry.
- **The three cytoplasm rows are split.** The two `located_in` rows (IEA GO_REF:0000120, ISS
  GO_REF:0000024) are TOO_GENERAL, since `located_in cytosol` entails them. The `is_active_in`
  row is KEEP_AS_NON_CORE: that qualifier is *not* entailed by a `located_in cytosol`
  annotation, so the row is not redundant, and repo policy forbids refining a propagated
  cytoplasm row to cytosol. This produces an expected "Inconsistent review actions for term
  GO:0005737" warning, which is the correct outcome here rather than something to suppress.
- **GO:0005739 mitochondrion (IBA) → MARK_AS_OVER_ANNOTATED, not REMOVE.** The PANTHER tree
  extract could not be generated in this environment, so the argument is made from the biology
  and from the donor list on the annotation itself, which contains human BCAT2
  (UniProtKB:O15382) and yeast BAT1 (SGD:S000001251) — both mitochondrial members of a family
  whose paralogues differ precisely by compartment. PMID:40924473's explicit negative TOMM20
  colocalisation result in primary human B cells is the direct evidence against it. The
  missing-tree warning is expected.
- **The duplicated ISS rows → ACCEPT plus a DUPLICATE_ASSERTION defect, not
  MARK_AS_OVER_ANNOTATED.** GOA carries 31 rows for 28 distinct assertions: GO:0052654,
  GO:0052655 and GO:0052656 each have two identical ISS/GO_REF:0000024/UniProtKB:P54690 rows
  differing only in date (20240916 vs 20240812). The underlying assertions are correct, and
  REMOVE is not a deduplication tool, so the duplication is reported as a UNIPROT
  `DUPLICATE_ASSERTION` defect with `requested_change: DELETE_ROW` on the GO:0052654 ISS row.
- **No NEW rows for GO:0052654, GO:0006552 or GO:0009082.** The validator rejects
  `action: NEW` for any term already in GOA, and all three are present. The human experimental
  evidence (PMID:16141215 kinetics, PMID:39085353 human CD4+ T cell shRNA, PMID:42418320
  13C tracing and the K222A mutant) is recorded in the ACCEPT reasons of the existing rows.
- **Deliberately not annotated:** GO:0098869 cellular oxidant detoxification (the cellular ROS
  data in PMID:35453368 rest on overexpression in U937, so only the cell-free molecular
  activity GO:0016209 is claimed); GO:0007059 chromosome segregation (BCAT1 is upstream of the
  machinery, so GO:0051983 *regulation of* chromosome segregation is used); and any
  neurodevelopmental process from PMID:41029903, which fails the participation standard.
- **Remaining validation warnings:** the environment's deprecated `UV_NATIVE_TLS` variable;
  the expected missing-PANTHER-tree warning; the intentional GO:0005737 action split described
  above; and "No annotations reference available deep research files". *(The last was cleared
  in the independent-review pass below, by citing the record's B-cell lysosomal finding on the
  GO:0005764 row.)*

## Independent review fixes

An independent reviewer read the first pass; the points raised and what was changed:

- **NEW lysosomal location: GO:0005765 lysosomal membrane → GO:0005764 lysosome.** BCAT1 is
  soluble, has no transmembrane segment and no lysosomal targeting sequence, no named integral
  partner tethers it, and it reaches the organelle only after BCR/TLR9 costimulation. Under
  rule 7 of `projects/ORGANELLES.md` that is regulated recruitment, which stays at the root
  organelle; the membrane term would imply a constitutive membrane component. The row stays
  `NEW`/IDA on PMID:40924473, framed as a conditional, non-core location and still absent from
  `core_functions.locations`. The `full_text_request` reason became `CHECK_FIGURES_TABLES`:
  the cached full text already validates the snippet, so a `VERIFY_SNIPPET_IN_CONTEXT` request
  would close itself without anyone reading the colocalisation figures, which is what is
  actually wanted. The AFFINAGE `WRONG_TERM` defect that repointed GO:0005764 → GO:0005765 was
  deleted (the record's term was right), and the `reference_review` note was corrected: what
  the record omits is that the localisation is stimulation-dependent, not the compartment.
- **`core_functions[1]` (GO:0016209 antioxidant activity + GO:0051983 regulation of chromosome
  segregation) removed.** The peroxidase-like CXXC activity is a single-laboratory, cell-free,
  catalysis-independent result whose own authors hedge ("The biochemical data presented
  suggest ..."), with no rate, no comparison with a dedicated cellular peroxidase and no
  independent replication, and the mitotic role runs through the same activity. Both `NEW`
  rows are kept — the evidence is good enough for an annotation — but are now explicitly
  framed in their `reason` as a secondary, moonlighting module held out of `core_functions`
  until replicated outside the originating group. `core_functions` therefore holds the
  transaminase function alone.
- **GO:0030170 pyridoxal phosphate binding: `original_reference_id` PMID:42520105 →
  PMID:16141215.** PMID:42520105's quotable claims are about the S123 phosphorylation site;
  PMID:16141215 is the hBCATc structural study and the paper UniProt's cofactor
  (ECO:0000269|PubMed:16141215) and Lys-222 modified-residue entries point at. Its cached
  entry is abstract-only and the abstract does not name PLP, so the row cites the structural
  sentence verbatim, keeps the UniProt COFACTOR and MOD_RES lines, keeps PMID:42520105 as
  secondary context, and carries an OPEN `FIND_SUPPORT` request for the cofactor and
  Schiff-base statement from the full text.
- **GO:0005739 mitochondrion IBA: the missing-tree gap stated plainly.** The `reason` now says
  outright that no PANTHER tree placement is cited because none could be obtained here (the
  PANTHER host is unreachable, `just phylo human BCAT1` cannot run, no `BCAT1-phylo.yaml`
  exists to quote), that the validator's warning on this row therefore stands and is expected,
  and that it should be closed by running `just phylo` where PANTHER is reachable rather than
  by weakening the verdict.
- **`core_functions[0].directly_involved_in`: GO:0009081 dropped.** It is an ancestor of the
  four process terms already listed (GO:0006550, GO:0006552, GO:0006574 via branched-chain
  amino acid catabolic process, and GO:0009082), confirmed in OLS, so it was redundant.
  GO:0006536 glutamate metabolic process is not under it and stays.
- **Deep-research warning cleared honestly.** The Affinage record's B-cell lysosomal finding
  states the conditional, stimulation-dependent recruitment the GO:0005764 row rests on, so it
  is cited there beside the primary evidence, and the `reference_review` was updated to say
  which single claim is used.

Validation after the fixes: valid, with three warnings — the environment's deprecated
`UV_NATIVE_TLS` variable, the expected missing-PANTHER-tree warning on the GO:0005739 row, and
the pre-existing GO:0005737 cytoplasm action split described above. The deep-research warning
is gone.
