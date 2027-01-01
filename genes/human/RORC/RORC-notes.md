# RORC (human, P51449) — curation notes

Journal-style notes for the de-novo review. Provenance in square brackets; quotes are
verbatim from the cached `publications/PMID_*.md` entries or the local UniProt record.

## 1. Identity and architecture

- UniProtKB P51449, `RORG_HUMAN`, 518 aa, NR1 subfamily nuclear receptor (NR1F3). Two
  products from alternative promoters: isoform 1 (RORγ, widely expressed, highest in
  skeletal muscle) and isoform 2 (P51449-2, RORγT/RORC2, immune-restricted). Isoform 2
  numbering = canonical − 21 (derived in `RORC-bioinformatics/feature_map.py` from the
  VAR_SEQ features, consistent with the paper usage S38L/S17L, Q329*/Q308*, Q441*/Q420*).
- Domain layout from the feature map (canonical numbering): modulating region 1–30;
  two C4 zinc fingers 31–51 and 67–91 inside the DNA-binding domain 31–96 (Cys31, 34,
  48, 51; Cys67, 73, 83, 86, 91); disordered hinge 105–183 and 238–258; NR
  ligand-binding domain 269–508; AF-2 motif 501–506.
- No transmembrane or signal features; the Kyte–Doolittle scan over the sequence finds no
  window at or above the 1.6 TM threshold (max 1.45 at window start 350), so the protein is
  soluble and nuclear, as expected for an NR.
- 162 X-ray entries cover 259–518 only (the LBD); residues 1–258, including the whole DBD,
  have no experimental structure. AlphaFold `AF-P51449-F1-model_v6` models the DBD at very
  high confidence (30–96 mostly pLDDT ≥ 90) and leaves the hinge (131–262) and the
  C-terminal tail (509–518) at very low confidence.
- Ligand pocket and AF-2 surface, from 4 Å contacts computed in the feature map:
  25-hydroxycholesterol in 3L0L contacts Q286, L287, W317, C320, H323, L324, A327, V361,
  R364, M365, A368, F377, F388, L391, L396, I397, I400, H479; digoxin in 3B0W contacts
  largely the same set plus L292, R367, V376, F378, C393. The NCOA2/SRC-2 LXXLL peptide
  contacts K336, F341, M342, Q346, Q349, I350, L353 and the AF-2 helix P500, L501, K503,
  E504, S507. The three UniProt mutagenesis residues that abolish constitutive activity
  (A327F, F378Q, I397N) [PMID:20203100] all sit in that pocket contact set — an internal
  consistency check of the map rather than new information.

## 2. Molecular function

- DNA binding as a monomer at ROR response elements: "Nuclear receptor that binds DNA as a
  monomer to ROR response elements (RORE) containing a single core motif half-site
  5'-AGGTCA-3' preceded by a short A-T-rich sequence" [file:human/RORC/RORC-uniprot.txt,
  CC FUNCTION]. In vitro SELEX with and without cytosine methylation gives a
  sequence-specific double-stranded motif [PMID:28473536].
- The receptor is constitutively active and ligand-modulated rather than ligand-dependent.
  Agonists: hydroxycholesterols — "hydroxycholesterols promote the recruitment of
  coactivators by RORgamma" and "Mutations that disrupt the binding of hydroxycholesterols
  abolish the constitutive activity of RORgamma" [PMID:20203100]; 7β,27- and
  7α,27-dihydroxycholesterol, which "bind directly to recombinant RORγ ligand binding
  domain (LBD), promote recruitment of a coactivator peptide, and reduce binding of a
  corepressor peptide to RORγ LBD" [PMID:25092323]; desmosterol and other
  cholesterol-biosynthetic intermediates [PMID:25558972, PMID:25651181]. Inverse agonists:
  7-oxygenated sterols, which "function as high affinity ligands for both RORalpha and
  RORgamma by directly binding to their ligand-binding domains (K(i) approximately 20 nM),
  modulating coactivator binding, and suppressing the transcriptional activity of the
  receptors" [PMID:19965867], 24S-hydroxycholesterol [PMID:20211758], and the microbial
  bile-acid metabolite 3-oxoLCA, which inhibits TH17 differentiation "by directly binding
  to the key transcription factor retinoid-related orphan receptor-γt" [PMID:31776512,
  PMID:35296854].
- So `GO:0004879 nuclear receptor activity` (not merely `GO:0003700`) and
  `GO:0008142 oxysterol binding` are both directly supported, and
  `GO:0098531 ligand-modulated transcription factor activity` is its immediate parent.
- Mainly an activator at ROREs (IL17A promoter, clock genes, hepatic metabolic genes), but
  a direct repressor at the FOXP3 promoter: RORC2 "inhibits FOXP3 expression in human T
  cells" and "mediates this inhibition at least partially by binding to two out of four
  ROR-responsive elements on the FOXP3 promoter" [PMID:20427770]. Both activator and
  repressor MF terms are therefore right for this protein.
- Cofactor partners: NCOA1/NCOA2 via AF-2 (structure above, [PMID:20211758]); NCOR1 by
  similarity; CRY1 — "we find robust association between Cry1 and RORα and γ but not with
  RORβ" [PMID:22170608]; FOXP3, where "TGF-beta-induced Foxp3 inhibits RORgammat function,
  at least in part through their interaction" [PMID:18368049]. These are the informative
  content of the bare `GO:0005515` rows.

## 3. Immune function (isoform 2, RORγT) — the half that matters for MONDO:0014710

- Lineage factor for TH17: "RORgammat induces transcription of the genes encoding IL-17 and
  the related cytokine IL-17F in naïve CD4(+) T helper cells and is required for their
  expression in response to IL-6 and TGF-beta" [PMID:16990136], and in human cells the
  same study design "identify[s] RORgammat as having a central function in the
  differentiation of human T(H)-17 cells from naive CD4+ T cells" [PMID:18454151].
- Thymocyte survival and lymphoid organogenesis: mice lacking RORγ "lose thymic expression
  of the anti-apoptotic factor Bcl-xL", and RORγ "was also required for development of
  lymph nodes and Peyer's patches, but not splenic follicles" [PMID:10875923]. In fetal
  life "the nuclear hormone receptor RORgamma(t) is expressed exclusively in and is
  required for the generation of LTi cells" [PMID:14691482].
- Human loss of function (the disease anchor). Okada et al. found bi-allelic RORC LOF in
  seven patients; "The three mutations abolished DNA binding by RORγT to RORE-2 and by
  RORγ to RORE-1, but not by disrupting the nuclear localization of the protein", each
  mutation "resulted in the loss of IL17A promoter activation", patients lacked palpable
  axillary and cervical lymph nodes and had reduced thymus size, lacked MAIT and type I
  NKT cells, had barely detectable ILC3, and — the unexpected part — their γδ and
  CCR6+CXCR3+ Th1* cells failed to make IFN-γ in response to BCG. "In humans, both
  mucocutaneous immunity to Candida and systemic immunity to Mycobacterium require RORγ,
  RORγT, or both" [PMID:26160376].
- Fagniez et al. add five more patients and five new variants spanning all three domains,
  confirm the molecular phenotype (variants "failed to bind RORE"; overexpression
  "abolished transcriptional activity"), and sharpen the mechanism: besides the
  developmental deficit there is "the intrinsic induction of IFN-γ production in these
  cells", i.e. a cell-intrinsic production defect in subsets that are present at normal
  frequency [PMID:42695969]. They also report profound T lymphopenia from impaired
  thymopoiesis and reduced CD117+ ILC progenitors.
- Reading for the review: the IFN-γ link is **two** things, and the GO picture should say
  so — (i) RORγT specifies the innate-like subsets (MAIT, iNKT, Vδ2 γδ, Th1*) that are the
  mycobacterium-responsive IFN-γ producers, and (ii) RORγT is needed cell-intrinsically for
  IFN-γ induction in the cells that do develop. Only (ii) is a direct
  "positive regulation of type II interferon production" claim; (i) is differentiation.
  The direct transcriptional target through which (ii) works is **not** known — no paper
  shows RORγT at the IFNG locus. Recorded as a BIOLOGY knowledge gap.

## 4. Metabolic / circadian function (isoform 1)

- Clock: "RORγ directly regulates the circadian expression of clock genes and downstream
  targets in vivo" [PMID:22753030]; RORγ competes with NR1D1 at shared response elements
  (UniProt CC FUNCTION).
- Lipid and bile acid: RORγ "robustly regulates the rhythmic expression of several lipid
  metabolic genes, including the insulin-induced gene 2a, Insig2a, elongation of very long
  chain fatty acids-like 3, Elovl3 and sterol 12α-hydroxylase, Cyp8b1"; the "whole-body
  bile acid pool size was considerably reduced in RORγ(-/-) mice" [PMID:25143535].
- Glucose: Rorγ-null mice show "improved insulin sensitivity and glucose tolerance due to
  reduced hepatic gluconeogenesis", and RORγ "regulates the transcription of several
  glucose metabolic genes directly by binding ROREs in their promoter regulatory region"
  [PMID:24831725]; 7α-OHC suppresses G6Pase/PEPCK expression and hepatocyte glucose output
  in an ROR-dependent way [PMID:19965867].
- Phase I/II metabolism: regulatory role for RORα and RORγ in phase I and phase II
  metabolism [PMID:17666523] (abstract-only in the cache; the GOA ISS rows for
  `GO:0006805` and `GO:0019218` trace to it through mouse P51450).
- Adipogenesis: RORγ is "a negative regulator of adipocyte differentiation through
  expression of its newly identified target gene matrix metalloproteinase 3"
  [PMID:21853531]. Note the sign: the GOA ISS row uses the unsigned
  `GO:0045598 regulation of fat cell differentiation`.

## 5. Phylogeny and family

- `RORC-phylo.yaml`: the family-level IBAs sit at PTN000637843, a Bilateria speciation
  node of PTHR45805 with 91 leaves; RORC is itself among the seeds for
  `GO:0000978`, `GO:0006357` and `GO:0005634`, and the nearest seed for
  `GO:0004879` is mouse Rorc at 90% identity over 438 columns. The oxysterol-binding IBA
  sits lower, at PTN008698555 (after Euteleostomi, before Tetrapoda), seeded by RORC itself
  and RORA. `just paint-losses human RORC` reports no IRD/IKR on this lineage. Nothing in
  the tree argues against any IBA row here, so no IBA is overruled in this review.
- The family's PAINT rows are consistent: the only questionable one in PTHR45805 is
  `GO:0008502 melatonin receptor activity` at PTN008698560 (seeded by RGD:1306778), which
  does not reach RORC and was already judged wrong for RORB in `genes/human/RORB`.

## 6. Decisions taken in the review (summary)

- Core: ligand-modulated nuclear receptor activity at ROREs in Pol II cis-regulatory
  regions, acting in the nucleus; TH17 lineage specification and IL-17 production
  (isoform 2); IFN-γ competence of innate-like/Th1* lymphocytes (isoform 2); circadian and
  hepatic metabolic gene regulation (isoform 1).
- Six bare `GO:0005515` rows removed under the protein-binding policy; the partners are
  recorded in these notes and in `core_functions` instead.
- Terms kept but demoted or refined: `GO:0003700` → `GO:0000981` where the row's own
  evidence is a Pol II reporter; `GO:0045893` → `GO:0045944`; `GO:0098531` → `GO:0004879`;
  `GO:0010906` → `GO:0006111`; `GO:0045598` → `GO:0045599`.
- `GO:0042753 positive regulation of circadian rhythm` marked over-annotated: the mouse
  data behind it show altered amplitude of clock-gene expression, not a positive effect on
  the rhythm itself, and `GO:0032922` already carries the supported claim.
- `GO:0060612 adipose tissue development` marked over-annotated: the evidence is adipocyte
  progenitor differentiation and adipocyte size in obesity, which `GO:0045598/GO:0045599`
  covers.
- `GO:0006805 xenobiotic metabolic process` marked over-annotated: RORγ regulates the
  expression of phase I/II enzymes, it does not itself metabolise xenobiotics, and GO has
  no "regulation of xenobiotic metabolic process" term (checked on QuickGO) — recorded as
  a proposed new term rather than left as a participation claim.
- `GO:0016604 nuclear body` marked over-annotated: antibody immunofluorescence
  (GO_REF:0000052) with no independent support for residence in a defined nuclear body.

## 7. Co-review with the dismech disease entry (2026-12-25)

The paired session curating MONDO:0014710 in monarch-initiative/dismech sent a pathograph and
a reconciliation; this section records what changed here as a result, and what did not.

**Corrected: K381 is in neither functional site.** A sentence in the function brief sent from
this review put "K381I (= K360I) and the pocket mutagenesis residues A327F/F378Q/I397N" in or
adjacent to the coactivator surface. That conflated two surfaces and was wrong for the one
patient allele among them. Re-measured independently in `feature_map.py` (3L0L, minimum
heavy-atom distances): K381 is 8.6 Å from the agonist and 25.6 Å from the NCOA2 peptide, in
neither site; its side chain instead contacts Glu304 at 3.0 Å and packs against Phe300 at
3.6 Å. A327, F378 and I397 are 3.7–4.0 Å from the agonist and 10–21 Å from the peptide, so
they are ligand-pocket residues, which is what the RESULTS.md text had said all along; the
error was in the brief, not in the committed map. The measurement is now part of the script's
output (`named_residue_locations`, with K336/L353/L501 as positive controls) so the same
mistake cannot be made silently again.

**Added: the Tcra mechanism is direct.** Their question about whether GO has a term for Tcra
locus accessibility led to [source: PMID:38489350 "This analysis revealed strong binding of RORγt to both TEA and Eα (Fig. 7A). JASPAR TF motif analysis identified two overlapping, conserved ROREs immediately upstream of, but separated from, the Tα1 protein binding region of Eα (28)."],
with CRISPR deletion of those ROREs cutting distal Jα rearrangement by 32–41%
[source: PMID:38489350 "indicating that RORγt regulates the Tcra repertoire, in part, by direct binding to Tcra locus chromatin"]. So the thymic row is not only the Bcl-xL survival-window
argument. GO has no regulation term over `GO:0033153`, and `GO:0033153` itself is carried both
by the machinery (LIG4, PRKDC) and by transcription factors (Bcl11b, Lef1, Tcf7); rather than
join the second group, this review proposes
`positive regulation of T cell receptor V(D)J recombination`.

**Added: the Treg caveat on the repressor rows.** The FOXP3-repression rows (`GO:0001227`,
`GO:0000122`) now carry the human boundary condition: in the twelve reported patients
[source: PMID:42695969 "whereas the frequencies of regulatory T cells (TREG) and non-TREG CD4+ T cells remained unaffected"], in the same run that found the TH17 and TH1* reductions. The in vitro
repression stands; what does not follow from it is a Treg phenotype.

**Noted, no change needed: myeloid development is intact** [source: PMID:42695969 "Thus, the development of all major myeloid lineages remains intact in individuals with inherited RORγ/RORγT deficiency."]. The mycobacterial disease runs through failed macrophage
activation, but the lesion is in the signal reaching the macrophage. No myeloid
differentiation term belongs on this gene, and none is proposed.

**Noted: "highest in skeletal muscle" is an expression claim.** It rests on the Northern blot
of the cloning paper and on UniProt's TISSUE SPECIFICITY line, not on any muscle phenotype;
no patient has a myopathy. The description states it as expression and attributes no function
to it.

**Their two open questions, answered on this side.**
- `GO:0032729` versus `GO:0032609` with a DECREASED modifier. These are the right terms for
  the two different objects. A gene gets a regulation term; a cellular node describing reduced
  output gets the production term with a modifier. The stimulus-conditionality — polyclonal
  IFN-γ production is normal, mycobacterium-induced production is not — is a property of the
  evidence, not of the term, and GO has no stimulus-conditional cytokine term to reach for.
  It is captured here by the row's `IMP` evidence and its reference; GO's own mechanism for
  the conditioning stimulus would be an annotation extension, which this project does not
  author. `GO:0032729` does not over-claim: it says the gene product increases the rate or
  extent of IFN-γ production, which is what the rescue-free, antigen-responsive,
  normal-frequency TH1* cells demonstrate.
- Tcra accessibility: no GO term, hence the proposal above. `GO:0033153` on the cellular node
  is right for a node that describes the recombination outcome; it would be wrong on the gene.

**Agreed and unchanged.** Their split of the IFN-γ link into a developmental arm (indirect,
EMERGING) and a cell-intrinsic arm (direct, CANONICAL) matches this review; nothing wires
IFN-γ downstream of IL-17 on either side; the −21 isoform offset agrees on all eight alleles;
both sides carry the same open gap for the unknown transcriptional route to IFN-γ, and
neither asserts a target. Their point that the metabolic and circadian silence in the
patient series is a *reported absence rather than a tested negative* is right and is the
better framing; the knowledge gap in this review says the same.

**Round 2.** The paired session verified the Naik mechanism independently against the deposited
text and corrected its own node, which had carried the accessibility claim as an uncited aside;
it also traced the TNF claim I questioned and found it is weaker than the IFN-gamma claim in a
quotable way (CD8+ T-cell TNF is preserved outright), confirmed there is no TH2 -> IFN-gamma edge
in its graph, and declined to endorse my GO-CAM epimer flag without checking CHEBI itself. That
last response was the right one and it sent me back to the paper: PMID:31776512 is cached in
full, its results define the three isomers explicitly
[source: PMID:31776512 "LCA has a 3α-hydroxyl group as well as a cis 5β-hydrogen configuration at the A/B ring junction and can undergo isomerization, presumably via the actions of gut bacterial enzymes2, to form isoLCA (3β,5β), alloLCA (3α,5α) or isoalloLCA (3β,5α) (Fig. 3a)."] and attribute every step of
the Treg arm to isoalloLCA, including the CNS3 requirement
[source: PMID:31776512 "Whereas CD4+ T cells from mice with deletions in CNS1 and CNS2 up-regulated FoxP3 in response to isoalloLCA, cells lacking CNS3 failed to respond (Fig. 3e, f)."]. The GO-CAM defect is therefore
raised from PROBABLE to CONFIRMED; the modelling defect beside it stays PROBABLE.

## 8. OpenScientist: attempted, not obtained

The one question in this review that a computational agent could plausibly have helped with is
the open gap above: how RORgammaT confers IFN-gamma competence on TH1* and Vdelta2 cells when
those cells are present and antigen-responsive. Three attempts were made from this environment:

1. `just deep-research-openscientist human RORC` — returned `OpenScientist job cancelled: None`.
2. `just gene-hypothesis-research openscientist human RORC --focus-type core-function
   --hypothesis "RORgammaT ... acting through a transcriptional target other than IFNG itself"`
   — the job directory was created and the process ran for about 25 minutes, then exited with
   no report and nothing in its log.
3. The same command again, harness-tracked. Ran 90 minutes and was then stopped by the harness's
   own background time limit, having written nothing: the job directory it created is still empty
   and its log holds only the provider-registry warning. Note what this third attempt does and does
   not show: it was killed by a local timeout, not refused by the service, so unlike attempt 1 it is
   not evidence about the service at all. Whether it would have produced a report given longer is
   unknown. The skill's guidance that these jobs run quietly for 50-70 minutes was the reason for
   waiting; 90 minutes was the limit available, and it was not enough to settle the question.

**Correction (same session, after the paired session challenged this paragraph).** This section
first attributed the failures to a missing `agentapi` binary. That was wrong, and the reasoning
behind it was lazy: every run does log `WARNING - agentapi not found in PATH`, and `agentapi` is
indeed absent from this container, but the warning has nothing to do with the provider that
failed. Checked in the installed package rather than inferred from the log: the string exists at
exactly one place, `deep_research_client/providers/cyberian.py:139`, where the cyberian provider
reports itself unavailable during provider-registry construction; the other two such messages
(`claude_code.py`, `antigravity.py`) each name their own executable.
`deep_research_client/providers/openscientist.py` contains no reference to agentapi or cyberian
at all - it is an httpx client against the hosted OpenScientist API. So the warning fires on
every run of any provider and says only that cyberian is unavailable here.

What the evidence actually supports: attempt 1 reached the API and got `OpenScientist job
cancelled: None`, which means a job existed to be cancelled, so the credential worked and the
failure was server-side. Attempt 2 produced no report and no error. **The cause is not
established**, and the agentapi warning should not be read as the reason.

How the wrong claim travelled is worth recording, because it is the generalisable part. The
`agentapi` line was in this session's own run logs from the first attempt onward, so the premise
was available here independently; it was also written as a causal parenthetical in the paired
session's history record ("cancelled server-side (agentapi not in PATH)") and relayed in a
message. Neither side traced it to its source until one of us was asked to. A log line that
co-occurs with a failure, repeated by a second party, reads as an observation on the third
telling - and at no point did anyone have to assert anything they would have defended if asked
for evidence.

A second claim in the first version of this section was also wrong. It said the paired
disease-curation session hit the same failure in its own environment, and treated that as a
common factor across two independent environments. `get_session` reports
`environment_id: env_01KAi4HJW7R2gdAGQ65JNELm` for both sessions: the same cloud environment,
the same container image, the same missing binary. The two failures are one observation, not
two, and nothing here is corroborated by repetition.

This is recorded rather than passed over because a reader cannot otherwise distinguish a question
nobody asked a model about from one where the attempt failed. No OpenScientist output informs any
part of this review, and the open gap stands on the published evidence alone.

## 9. Automated review of the PR (#9651), and what it corrected

The repository's reviewer bot requested changes on one item and raised six smaller ones. All seven
were checked against primary sources before being acted on; all seven held.

**The one that mattered.** The ILC3 term proposal justified itself with "GO has no
innate-lymphoid-cell differentiation terms at all (checked on QuickGO)". That is wrong.
`GO:0001779 natural killer cell differentiation` exists, is not obsolete, and NK cells are the
cytotoxic group 1 ILCs in the current nomenclature, so GO does cover one ILC lineage — under its
older name. Verified live: `GO:0001779` resolves, and `GO:0030098 lymphocyte differentiation` is
among its `is_a` ancestors. The substantive gap is still real — no group 2 or group 3 terms exist
— but the claim as written would not have survived the first check a GO curator made, and
`proposed_new_terms` is exported upstream, so it is the operative content of the request rather
than prose. The justification now states the group 1 coverage explicitly and proposes the term as
a sibling of `GO:0001779`; the parent moved from `GO:0030154 cell differentiation`, several levels
too high for a lymphocyte lineage, to `GO:0030098`.

The error has the same shape as the others this session: the search was for the phrase "innate
lymphoid cell" and the conclusion was about the concept. GO names the lineage "natural killer
cell", so a phrase search could not find it.

**Also fixed.** The two regulation-term proposals named the regulated process as
`proposed_parent`; in GO, "regulation of X" is `is_a` "regulation of the parent of X" and
*regulates* X, never `is_a X`. They now name `GO:0019222` and `GO:0045911` as parents with the
regulates target stated. A `GO:0008270` supporting quote ended mid-sentence at "has **no
experimental", which read as evidence against the zinc claim it was cited for, and is now cut at
the clause that supports it. One UniProt quote in a knowledge gap's provenance lacked
`record_section` (the backfill tool reaches annotation rows, not gap provenance) and now carries
`CC:TISSUE SPECIFICITY`. The family review's prose still pointed at a "NEEDS_PRUNING assessment"
of PTN008698560 after that verdict was changed to `WRONG_NODE`.

**Counter-argument recorded rather than resolved.** The reviewer noted `GO:0042753` is the call
most open to challenge, since RORgamma activates BMAL1 and the term's definition reaches "extent"
as well as rate, so amplitude control may be within scope. That argument is now on the row itself,
against the verdict, so a curator who prefers the wider reading can see what was weighed.
