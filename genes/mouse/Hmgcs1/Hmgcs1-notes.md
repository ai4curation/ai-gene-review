# Hmgcs1 (mouse) review notes

UniProt Q8JZK9 (HMCS1_MOUSE), MGI:107592, 520 aa, cytoplasmic HMG-CoA synthase (EC 2.3.3.10).
PANTHER PTHR43323:SF4 (HYDROXYMETHYLGLUTARYL-COA SYNTHASE, CYTOPLASMIC). No deep-research
provider file exists (no provider keys in this environment); these notes are my own literature
work. Reviewed orthologs and paralogs in this repository: `genes/human/HMGCS1`,
`genes/human/HMGCS2`, `genes/rat/Hmgcs2`, `genes/yeast/ERG13`, `genes/SCHPO/hcs1`,
`genes/CANAL/ERG13`, `genes/ASPFU/erg13A`, `genes/ASPFU/erg13B`, `genes/EMENI/AN1593`.

## Literature search (2026-12-19)

Europe PMC queries:

- `(Hmgcs1 OR "HMG-CoA synthase 1" OR "cytosolic HMG-CoA synthase" ...) AND (mice OR mouse) AND
  (knockout OR deletion OR deficient OR conditional ...)`: 1789 hits, mostly papers in which
  Hmgcs1 appears in a transcriptome. The mouse-genetic one is the 2026 pathogenic-TH17 paper
  (PMID:42616895, full text), which made `Cd4CreERT2;Hmgcs1flox/flox` mice. No germline or
  hepatic Hmgcs1 knockout has been published.
- `TITLE:(Hmgcs1 OR "HMG-CoA synthase") AND (mouse OR mice) AND (embryo OR lethal OR knockout
  OR "loss of function")`: 17 hits; the disease paper PMID:39531736 and the zebrafish ortholog
  paper PMID:28686747 are the functional ones.
- QuickGO by gene product for the rat (P17425) and human (Q01581) sources of the ISO/ISS rows,
  then each source paper: PMID:8094614, PMID:14984735, PMID:16260, PMID:17764185,
  PMID:20346956.
- The two covalent-inhibitor papers cited by the MGI rows were read: PMID:35671633 (ursolic
  acid) and PMID:37579692 (ligustilide).

## Biochemistry and the catalytic cysteine

- Reaction and pathway. UniProt gives the reaction (acetoacetyl-CoA + acetyl-CoA + H2O =
  (3S)-HMG-CoA + CoA + H+, RHEA:10188, EC 2.3.3.10) with physiological direction left-to-right,
  and the pathway as [source: file:mouse/Hmgcs1/Hmgcs1-uniprot.txt "PATHWAY: Metabolic intermediate biosynthesis; (R)-mevalonate biosynthesis; (R)-mevalonate from acetyl-CoA: step 2/3."]. Both
  are by similarity from human Q01581 and hamster P13704.
- Catalytic residues. UniProt annotates Cys129 as the acyl-thioester intermediate and Glu95 and
  His264 as proton donor/acceptors, from the PROSITE rule. Cys129 is confirmed experimentally
  across species: hymeglusin inactivates the hamster and rat enzymes by modifying it
  [source: PMID:14984735 "These findings showed that hymeglusin inhibits hamster cytosolic HMG-CoA synthase by covalently modifying the active Cys 129 residue of the enzyme."], the ursolic acid
  metabolite does the same in mouse liver [source: PMID:35671633 "The UA metabolite epoxy-modified UA irreversibly bonds with the thiol of Cys-129 in HMGCS1, which inhibits the catalytic activity of HMGCS1 and reduces the generation of precursors in cholesterol biosynthesis in vivo."], and
  so does ligustilide [source: PMID:37579692 "Lig irreversibly binds to Cys129 of HMGCS1 via its metabolic intermediate 6,7-epoxyligustilide, thereby reducing cholesterol synthesis and improving lipid metabolism disorders."]. In mouse T cells a C129A mutant is non-functional for
  the non-canonical role too [source: PMID:42616895 "we treated differentiating T cells with hymeglusin, a specific irreversible inhibitor that covalently modifies the Cys129 residue"].
- Homodimer. Human structures show the dimer [source: PMID:20346956 "we report high-resolution crystal structures of the human cytosolic (hHMGCS1) and mitochondrial (hHMGCS2) isoforms in binary product complexes"]; the human disease variants keep it [source: PMID:39531736 "showed that all mutants maintained their dimerization state"].

## Mouse genetics and in vivo evidence

- Pharmacological inhibition in mouse liver is the main in vivo evidence for the catalytic role,
  and both inhibitor papers identify HMGCS1 as the target in mouse hepatocytes and show reduced
  cholesterol-pathway output (PMID:35671633, PMID:37579692). These are the papers behind the
  GO:0004421 IMP and GO:0019287 IMP rows, so those rows are about this gene, unlike several of
  the other MGI rows (below).
- A T-cell conditional knockout exists [source: PMID:42616895 "we developed Cd4CreERT2;Hmgcs1flox/flox mice in which HMGCS1 deletion in peripheral T cells is induced upon tamoxifen treatment"]. The
  paper reports a non-canonical role: HMGCS1 binds and stabilises IRE1alpha, requiring Cys129,
  and the authors say this is "independent of its canonical function in cholesterol metabolism".
  They also report that the wild-type but not the C129A protein is "preferentially located to
  the ER membrane" (supplementary figures, retrovirally expressed constructs). I have not
  annotated an ER location from this: the protein has no transmembrane segment or signal
  peptide, the assay is on overexpressed protein, and the CLAUDE.md ER rules require an
  ER-specific assay on the endogenous protein plus, for the cytoplasmic-side term, evidence that
  losing the named integral partner releases the protein. Recorded as a question instead.
- No germline mouse knockout. The zebrafish ortholog is lethal early [source: PMID:39531736 "Hmgcs1 mutant zebrafish displayed severe early defects, including immobility at 2 days and death by Day 3 post-fertilisation and were rescued by HMGCS1 mRNA."], and biallelic human HMGCS1
  variants cause rigid spine syndrome (PMID:39531736), so mouse null is likely lethal, but that
  is an inference, not data.

## Rat-sourced ISO rows: two that need care

Four MF/BP rows come by ISO from rat Hmgcs1 (RGD:70970) rather than from human HMGCS1:

- **GO:0016853 isomerase activity.** The rat row is an RGD IDA citing PMID:17764185, whose
  abstract is entirely about a *different* enzyme [source: PMID:17764185 "Selective inactivation of cytosolic thiolase by 2-alkynoyl-CoA via its intrinsic isomerase activity was studied"]. The
  intrinsic isomerase side-activity described there belongs to the cytosolic thiolase (Acat2),
  not to HMG-CoA synthase, and a reference-level QuickGO query shows the paper supports exactly
  one annotation in the whole database, this one. It is a short Organic Letters communication
  and only the abstract is available, so the full text could in principle also assay HMG-CoA
  synthase; following CLAUDE.md I record this as a SUSPECTED wrong-gene query with
  `requested_change: CHECK` and name Acat2 as a candidate, and I use UNDECIDED rather than
  REMOVE on the mouse row.
- **GO:0014074 response to purine-containing compound** and **GO:0071404 cellular response to
  low-density lipoprotein particle stimulus** both come from PMID:16260. The purine compound is
  4-aminopyrazolopyrimidine, used there only to lower plasma cholesterol [source: PMID:16260 "When the plasma cholesterol level was lowered by administration of 4-aminopyrazolopyrimidine, a treatment known to enhance cholesterol synthesis in the adrenal, synthase activity in the gland rose by 14- to 29-fold"], and LDL infusion reversed the effect [source: PMID:16260 "The subsequent intravenous infusion of low density lipoprotein restored the plasma cholesterol level and suppressed synthase and reductase activities in parallel."]. The proximal stimulus
  the enzyme responds to is therefore sterol supply, which GO:0071404 captures; the purine
  compound is the means by which the authors changed it. GO:0014074 is marked over-annotated for
  that reason, GO:0071404 kept as non-core.
- **GO:0036094 small molecule binding** and **GO:0043177 organic acid binding** come from the
  beta-lactone inhibitor work (PMID:14984735, PMID:8094614), where the rat enzyme was the
  labelled protein [source: PMID:8094614 "This protein was identified as cytoplasmic HMG-CoA synthase."].
  These record inhibitor binding at the active-site cysteine. GO:0043177 is the more specific of
  the two and is kept as non-core; GO:0036094 is its ancestor and is relabelled TOO_GENERAL.

## The MGI GO-CAM-derived rows

As for Acat2, several rows are exported from the three MGI GO-CAM models of mouse cholesterol
and GGPP synthesis (67c10cc400008232, 682fbcd000004876, 68b0f0d000003768). For Hmgcs1 the
enabling edge and the GO:0019287 edge both carry PMID:35671633, which really is about this gene,
so those rows are sound. The rows that inherit foreign evidence are GO:0006695 IMP
(PMID:18669642, an Hsd17b7 knockout whose WITH allele MGI:3811923 is Hsd17b7 tm1Gibo),
GO:0036197 IMP (PMID:33109681, liver Hmgcr and Dhdds deletion) and GO:0036197 IDA
(PMID:36378328, hepatic Acat2 overexpression). The cohort defect is recorded on the
PMID:18669642 row, as it was for Mvk, Pmvk and Mvd in batch 1 and for Acat2 here.

## Localization

- Cytosol is the site of action: the rat and hamster enzymes were purified from liver cytosol,
  UniProt records "Cytoplasm" by similarity from hamster P13704, and the GO-CAM occurs_in
  evidence is the ligustilide paper in hepatic cells (PMID:37579692). The cytosol IDA
  (is_active_in) row is accepted as the core location and the two cytoplasm rows are relabelled
  TOO_GENERAL by matching qualifier.
- Nucleoplasm and plasma membrane come by Ensembl projection and ISO from human HMGCS1's Human
  Protein Atlas IDA rows, which the human review also marks over-annotated. There is no
  independent evidence for either in the mouse and no function HMGCS1 could perform at the
  plasma membrane.

## Annotation decisions (summary)

- GO:0004421 (IBA, IEA, three ISO, ISS, IMP): accept, core.
- GO:0019287 IMP: accept, core process. GO:0008299: accept (pathway-level parent that still
  says something). GO:0006084 acetyl-CoA metabolic process: KEEP_AS_NON_CORE, as in the human
  review.
- GO:0006695 and GO:0033386: KEEP_AS_NON_CORE. GO:0036197 zymosterol: MARK_AS_OVER_ANNOTATED.
- GO:0005829 cytosol: accept; GO:0005737 cytoplasm: TOO_GENERAL; nucleoplasm and plasma
  membrane: MARK_AS_OVER_ANNOTATED.
- GO:0042803 protein homodimerization activity: KEEP_AS_NON_CORE.
- GO:0016746: TOO_GENERAL. GO:0016853: UNDECIDED with a source defect. GO:0036094: TOO_GENERAL;
  GO:0043177: KEEP_AS_NON_CORE. GO:0014074: MARK_AS_OVER_ANNOTATED; GO:0071404:
  KEEP_AS_NON_CORE.
- No NEW rows. The TH17/IRE1alpha role (PMID:42616895) is one recent paper with an
  overexpression-based localisation and a regulatory mechanism; it is recorded as questions and
  a knowledge gap rather than annotated.
