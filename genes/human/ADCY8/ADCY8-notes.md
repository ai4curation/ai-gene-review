# ADCY8 (human, UniProtKB:P40145) — review notes

Adenylate cyclase type 8 / AC8 / "Ca(2+)/calmodulin-activated adenylyl cyclase".
1251 aa, PTHR45627:SF1 (ADENYLATE CYCLASE TYPE 8), EC 4.6.1.1, RHEA:15389.

## Headline for this review

**Every functional experiment behind these 108 GOA rows was done on a non-human
protein, with two exceptions.** The human entry is annotated almost entirely by
transfer: 58 ISS rows (GO_REF:0000024), 4 IBA rows, 22 IEA rows and 24 TAS rows,
and no positive experimental row at all. Tracing the ISS donors settles whose
protein was actually assayed:

| donor accession | gene | taxon | role here |
|---|---|---|---|
| UniProtKB:P40146 | Adcy8 | *Rattus norvegicus* (10116) | donor of 28 human ISS rows |
| UniProtKB:P97490 | Adcy8 | *Mus musculus* (10090) | donor of 29 human ISS rows |
| UniProtKB:O88444 | **Adcy1** | *Mus musculus* (10090) | donor of 1 human ISS row — a **paralogue** |

Donor species were read from QuickGO (`annotation/search?geneProductId=<ACC>`,
taxonId 10116 / 10090 / 10090) and cross-checked against the local
`interpro/panther/PTHR45627/PTHR45627-entries.csv`, which lists P40146 as rat
Adcy8, P97490 as mouse Adcy8 and O88444 as mouse Adcy1.

The two exceptions, both genuine human-protein evidence, are:

1. **The cardiac AC8 transgenic mice express the human AC8 cDNA.** AC8TG
   (Fischmeister/Hanoune) and TGAC8 (Lakatta) are α-MHC–driven transgenics of
   *human* ADCY8 in mouse heart. In TGAC8 left ventricle, "AC8 expression was
   markedly increased (by 8–9-fold in TGAC8 vs WT), and AC activity (measured in
   membranes isolated from LV tissue) in TGAC8 was 50% higher than that in WT"
   and "PKA activity was increased by 57.8% in TGAC8 vs WT"
   [PMID:36515265]; the methods confirm the transgene identity — "RT-qPCR of LV
   tissue was performed to determine the transcript abundance of human AC8".
   The earlier line gives the same picture: "cardiac expression of AC8 leads to
   an increase in cAMP that activates specifically Ca2+ uptake into the
   sarcoplasmic reticulum but not Ca2+ influx at the sarcolemma" and "ICa, L was
   unchanged even when AC8 was activated by raising intracellular Ca2+"
   [PMID:12206999]. So the human protein's adenylate cyclase activity, its
   membrane residence and its Ca2+ activation have all been measured — in a mouse
   cardiomyocyte, heterologously.
2. **CRISPR-Cas9 deletion of ADCY8 in human U87MG glioma cells** remodels the
   mitochondrial proteome and shifts metabolism towards oxidative phosphorylation
   [PMID:40669556]. This is human loss-of-function, but the readout is a
   transcriptional/proteomic consequence several steps downstream, so under the
   repo's participation test it supports no process term for ADCY8 itself.

Human data elsewhere are expression only: ADCY8 protein in intimal VSMCs of human
atherosclerotic vessels [PMID:20527026], ADCY8 transcript in human islets and its
downregulation by chronic glucose [PMID:21046358, PMID:25403481], reduced ADCY8 in
visceral adipose of obese individuals [PMID:40527393]. In each of those papers the
*functional* arm (knockdown, re-expression, knockout) is rat or mouse.

Per the batch policy, no NEW row was added: the human experimental evidence found
supports terms GOA already carries, so it was cited on the existing rows
(GO:0004016, GO:0006171, GO:0008294, GO:0016020, GO:0034199).

## Biology

AC8 is one of the two calmodulin-stimulated membrane adenylyl cyclases (with AC1).
Architecture: two cassettes of six transmembrane helices, each followed by a
cytoplasmic cyclase (C1a/C2a) domain; the catalytic site lies at the C1a/C2a
interface and needs both halves. AC8 is unusual in having long N- and C-terminal
tails [source: PMID:8076676 "Type VIII adenylyl cyclase is unique in that it has both a long carboxy terminal and a long amino terminal tail."]. It carries two
calmodulin-binding elements — a 1-5-8-14 motif in the N terminus and an IQ-like
motif in the C terminus — and CaM binding at the C-terminal IQ-like motif relieves
an N/C autoinhibitory association [source: PMID:19305019 "We additionally find that the N and C termini of AC8 interact, which is an association specifically abrogated by fully Ca(2+)-bound, but not Ca(2+)-free, CaM."]. The bovine enzyme has been solved
by cryo-EM bound to Gαs and forskolin, with LiP-MS/XL-MS mapping of the CaM, Gαs
and Gβγ interfaces [PMID:38351373].

Activation is **source-selective**: AC8 responds to store-operated (capacitative)
Ca2+ entry, not to Ca2+ from other routes. The selectivity is built from
localisation and direct partners — AC8 resides in cholesterol-rich rafts and
caveolae ("residence of Ca(2+)-sensitive adenylyl cyclases in caveolae is
essential but not sufficient for regulation by CCE", [PMID:11744699]); N-linked
glycosylation, gated by an intact leucine zipper, targets it to rafts
[PMID:19158400]; it co-resides with Orai1 and STIM1 in rafts [PMID:19171672] and
binds Orai1 directly N-terminus to N-terminus [PMID:22494970]. It also builds its
own microdomain by recruiting cortical actin [PMID:22399809] and traffics via a
dynamic caveolin-1 interaction [PMID:30746562].

Negative and positive regulators on the N terminus: the PP2A core dimer binds the
AC8 N terminus and the interaction is antagonised by Ca2+/calmodulin
[PMID:16258073]; AKAP79/150 binds AC8 and damps its Ca2+ sensitivity
[PMID:20410303]; the AKAP79-recruited PKA phosphorylates Ser-112 (rat numbering)
for negative feedback [PMID:22976297]. Gβγ mediates both acute Gi/o-coupled
inhibition and chronic opioid-induced superactivation of AC-VIII [PMID:16186630].

Physiology (rodent unless stated):
- **Synaptic plasticity and memory.** AC8 is enriched presynaptically — "expression
  of AC8 was observed in the presynaptic active zone and extrasynaptic fractions"
  while AC1 is in the postsynaptic density [PMID:17335981] — and "AC8 accumulates
  in puncta of dendrites and axons in hippocampal neurons and colocalizes with
  synaptic marker proteins" [PMID:14585998]. *Adcy8*-/- mice lose mossy-fibre LTP
  and short-term plasticity [PMID:14585998], lose CA1 LTD [PMID:10864938], and are
  impaired in working/episodic-like memory [PMID:18448650].
- **Stress and anxiety.** AC8 KO mice "fail to activate CRE-binding protein in the
  CA1 region after restraint stress" and do not mount normal anxiety after
  repeated stress [PMID:10864938].
- **Opiate dependence.** AC1 and AC8 KO mice have attenuated morphine withdrawal
  [PMID:18222416]; mu-opioid inhibition/superactivation of AC-VIII is
  pertussis-toxin and Gβγ dependent [PMID:16186630].
- **Beta cell.** Type VIII AC is the isoform behind the Ca2+/CaM + Gsα synergy in
  insulin-secreting cells [PMID:13680124]; ADCY8 knockdown blocks GLP-1-induced
  cAMP, Ca2+ signalling, CRE activation and exocytosis amplification
  [PMID:21046358]; Ca2+ influx activates ADCY8 to raise PKA activity and replenish
  the readily releasable pool [PMID:25381556]; *Adcy8* KO mice have reduced islet
  insulin secretion and glucose intolerance [PMID:25403481].
- **Heart, adipose, vessel.** Human AC8 transgene increases cardiac contractility
  and cAMP with PDE remodelling that shields L-type Ca2+ channels
  [PMID:12206999, PMID:12890691, PMID:36515265]; *Adcy8*-/- mice have impaired
  cAMP-PKA-dependent lipolysis [PMID:40527393]; AC8 is induced de novo in
  trans-differentiating VSMCs [PMID:22613711, PMID:20527026].

UniProt's own FUNCTION, SUBUNIT, ACTIVITY REGULATION, SUBCELLULAR LOCATION, DOMAIN
and PTM blocks on P40145 are all tagged `ECO:0000250|UniProtKB:P40146` (rat) or
`ECO:0000250|UniProtKB:P97490` (mouse) — i.e. the human record is itself a
by-similarity record. The only `ECO:0000269` statements are TISSUE SPECIFICITY
(brain cortex, PubMed:1715695; islet, PubMed:25403481).

## Problems found in the source records

1. **Postsynaptic density over-reads a faint band.** *(Revised; see "Independent
   review fixes" below. The earlier version of this item called it "probably an
   AC1/AC8 swap" and said only the abstract was read — both are superseded.)*
   Four GOA rows put human ADCY8 in the postsynaptic density (IEA from
   UniProtKB-SubCell SL-0297, two identical ISS rows from mouse Adcy8, and one ISS
   row from mouse **Adcy1**). The mouse Adcy8 PSD row is an IDA on PMID:17335981,
   read here in full (PMC1939925): "In contrast, AC8 was expressed more robustly in
   the PAZ with only slight expression in the PSD", and the authors attribute AC8's
   co-localisation with PSD-95 and MAP-2 to the extrasynaptic fraction, which holds
   both pre- and postsynaptic membranes. Raised as a CHECK, not asserted as fact:
   AC8 *was* detected in the PSD fraction, slightly rather than not at all, and is
   also seen in dendrites [PMID:14585998], so the keyword over-states a weak signal
   rather than naming a compartment the paper excludes.
2. **One ISS donor is a paralogue, not an ortholog.** `UniProtKB:O88444` on the
   GO:0014069 row is mouse **Adcy1**. GO_REF:0000024 is "manual transfer … to
   orthologs"; AC1 is the sister calmodulin-stimulated cyclase, and PMID:17335981
   is precisely the paper that separates the two by compartment. Adcy1's own
   GO:0014069 row is an IDA on PMID:18448650, not on PMID:17335981 (QuickGO), so
   this transfer carries AC1's independently made location across to AC8.
3. **Apical and basolateral plasma membrane came from a hippocampal-neuron paper.**
   Both terms trace to mouse Adcy8 IDA rows on PMID:14585998, which reports AC8 in
   dendrites, axons and excitatory synapses of hippocampal neurons and says nothing
   about epithelial polarity. The most likely mechanism is apical/basal *dendrite*
   being read as apical/basolateral *cell membrane* (LABEL_WITHOUT_DEFINITION), and
   UniProt then propagated both to human as "Apical cell membrane
   {ECO:0000250|UniProtKB:P97490}. Basolateral cell membrane
   {ECO:0000250|UniProtKB:P97490}".
4. **"Cellular response to glucagon stimulus" from a GLP-1 paper.** The human ISS
   row cites rat Adcy8, whose GO:0071377 row is an IMP on PMID:21046358 — a study
   of **glucagon-like peptide 1**, not glucagon. GO has no "response to GLP-1"
   term (GO:0044508 glucagon-like peptide 1 receptor activity exists, but no
   corresponding response term), so the gap is filed in `proposed_new_terms`.
   Against this: mouse Adcy8 does carry GO:0071377 by IDA on PMID:23292513, a
   hepatic glucagon-signalling study — but neither human row rests on that mouse
   row, and AC8 is not a major hepatic isoform.
5. **PMID:8163524 is the rat cloning paper, used as a TAS on the human protein.**
   Two human rows (GO:0008294, GO:0016020) are TAS on "Type VIII adenylyl cyclase.
   A Ca2+/calmodulin-stimulated enzyme expressed in discrete regions of rat brain",
   whose own first sentence is "A cDNA that encodes type VIII adenylyl cyclase has
   been isolated from two rat brain libraries." The claims are right (the human and
   rat proteins "share 97% identity in amino acids", PMID:8076676) but the evidence
   is an ortholog transfer dressed as an author statement about the human protein.
6. **GO:0007611 learning or memory rests on a speculative closing sentence.** The
   human cloning paper's only statement is "The distribution and regulation of this
   particular adenylyl cyclase suggest that it may be involved in learning, in
   memory and in drug dependence" — a hypothesis, annotated as a TAS. The claim
   itself survives on mouse genetics.
7. **Eleven Reactome TAS rows are generic adenylate-cyclase set memberships.**
   R-HSA-432040 (vasopressin/aquaporin renal water homeostasis), R-HSA-164378 (PKA
   activation in glucagon signalling) and R-HSA-9856530 (laminar shear stress) name
   only "adenylate cyclase" or no cyclase at all in their summaries; the nine
   G-alpha-olf events (R-HSA-170666…170686) are olfactory signalling, where the
   relevant isoform is ADCY3. The plasma-membrane location those rows assert is
   true for ADCY8 whatever the pathway, so only the process rows were marked over-
   annotated. Two Reactome entries do name the isoform and are good support:
   R-HSA-111930 ("Four of the ten known adenylylcyclases are calcium sensitive, in
   particular type 8 (AC8).") and R-HSA-381676 ("The activated G(s) alpha subunit
   interacts with Adenylyl Cyclase VIII (Adenylate Cyclase VIII, AC VIII) and
   activates AC VIII to produce cyclic AMP (cAMP).").
8. **Neuroinflammatory response rests on a double-knockout pain study.** Mouse
   Adcy8's GO:0150076 row is an IMP on PMID:12441059, where "behavioral responses
   to peripheral injection of two inflammatory stimuli, formalin and complete
   Freund's adjuvant, were reduced or abolished in AC1&8 DKO mice" — a behavioural
   allodynia phenotype of the *double* knockout, not neuroinflammation and not AC8
   alone.
9. **Four exact ISS duplicates.** GOA carries two rows each for GO:0014069,
   GO:0016323 and GO:0016324 from mouse Adcy8 and two for GO:0045121 from rat
   Adcy8, differing only in date. The donor records carry the same multiplicity, so
   this is one transfer per donor annotation rather than a curator slip (batch-3
   ruling); the stub already collapses each pair and the review follows it. No
   duplicate defect filed.

## Contested points recorded rather than resolved

- **Is AC8 Gs-responsive?** PMID:18448650 states in its introduction that "AC8 is a
  pure Ca sensor. It is neither stimulated by G(s) nor inhibited by G(i)." That is
  at odds with PMID:8163524 ("The addition of activated recombinant alpha subunit
  of Gs synergistically increases the Ca2+/calmodulin-stimulated activity"), with
  PMID:13680124 (Ca-CaM/Gsα synergy "characteristic for type I and type VIII AC
  isoforms"), with the bovine AC8–Gαs cryo-EM structure [PMID:38351373] and with
  UniProt ("Synergistically activated by calcium/calmodulin and GNAS"). GO:0007189
  was therefore kept; the dissent is recorded in that row's reason and in
  `reference_review` for PMID:18448650.
- **Mouse GO-CAMs put the AC8 activity in the cytosol.** `gocams/index.tsv` lists
  five MGI models for mouse Adcy8 (MGI:MGI:1341110); four "Positive regulation of
  insulin secretion" models give `occurs_in GO:0005829` cytosol for the
  GO:0004016 activity node, with no evidence attached, while
  `636d9ce800000147` gives GO:0005886 plasma membrane. A 12-TM plasma-membrane
  enzyme cannot have its catalytic activity occur in the cytosol; raised as a
  suggested question rather than as a defect on this gene, since the models are
  mouse and are not the source of any row reviewed here.
- **Model 62f58d8800004529 uses human ADCY8 as an ISO donor.** Its
  GO:0007189 `part_of` association carries `ECO:0000266` with
  `with_objects: UniProtKB:P40145` and `reference: PMID:21046358` — i.e. a curator
  treated PMID:21046358 as establishing a role for the *human* protein and
  transferred it to mouse. No such row exists in human GOA. Worth asking GO
  whether the human annotation was intended.

## Open questions

- Has anyone assayed recombinant **human** AC8 — kinetics, Ca2+/CaM EC50, forskolin
  and Gαs responses? Everything quantitative in the literature is rat, mouse or
  bovine.
- Is human AC8 pre- or postsynaptic, and does its compartment differ from AC1's as
  it does in mouse?
- What is the AC8 "heterodimer" partner? PMID:11856299 shows dimerisation/
  oligomerisation via the hydrophobic domains without naming a hetero-partner.
- Does the glioma phenotype [PMID:40669556] reflect a direct AC8 role in
  transcriptional control, or loss of cAMP tone?

## Files and tools used

- `genes/human/ADCY8/ADCY8-goa.tsv` (108 rows), `ADCY8-uniprot.txt` (UniProt 2026_04),
  `ADCY8-deep-research-affinage.md`.
- `interpro/panther/PTHR45627/PTHR45627-paint.tsv` — the four PAINT IBD rows behind
  the four IBA rows, all at node PTN002899368, taxon:2759.
- `interpro/panther/PTHR45627/PTHR45627-entries.csv` — family composition
  (18 subfamilies, ADCY1–9 plus Dictyostelium acaA and Drosophila cyclases).
- `reactome/R-*.md` — all 17 cited Reactome entries were cached and read.
- QuickGO REST for donor taxa, donor annotations, term obsoletion and ancestry;
  Europe PMC for the AC8 title survey. `data.pantherdb.org` and `reactome.org` are
  blocked in this environment, so no PANTHER tree (`GENE-phylo.yaml`) was available;
  the local `PTHR45627-paint.tsv` was used instead and no IBA row needed overruling.
- Two papers in this literature are **retracted** and were deliberately not used:
  PMID:22983116 (Wolfram syndrome 1–AC8, retracted as PMID:25679031) and
  PMID:23389926 (GABA/CaMKI-dependent AC8 in cholangiocytes, retracted as
  PMID:40536395).

## Independent review fixes

Applied after an independent review of the batch-5 files (2026-12-19). Where this
section and an earlier note disagree, this section stands.

- **PMID:17335981 was read in full, not as an abstract.** `publications/PMID_17335981.md`
  carries `full_text_available: true` and 198 lines (PMC1939925). Four statements in
  the review said the abstract was all that was read; all four are gone. The open
  question the hedge rested on — whether the body reports an additional postsynaptic
  AC8 pool — is answered: it does not. Results: "In contrast, AC8 was expressed more
  robustly in the PAZ with only slight expression in the PSD." Discussion: "Although
  little AC8 was detected in the PSD, the extrasynaptic fraction comprises membranes
  from both pre-and postsynaptic cells and would account for the co-localization of
  AC8 with these postsynaptic proteins." Both quotes are now on the GO:0014069 rows
  beside the abstract quote, and the paper's `reference_review` moved from DISPUTED
  to VERIFIED: the citation is the right paper and is sound, and it is the mouse
  donor row's reading of it that is thin.
- **Verdicts deliberately not strengthened.** With the full text in hand the three
  postsynaptic-density rows stay `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`, and
  the `WRONG_TERM` defect stays `CHECK`/`PROBABLE` rather than becoming a `REPOINT`
  to GO:0048786. Reason: the paper positively detects AC8 in the PSD fraction, just
  slightly, so the term is not false — which is exactly what over-annotation is for.
  What the full text removes is the *uncertainty* about an unread postsynaptic pool,
  not the fact of a weak PSD band; reading it therefore sharpened the explanation
  without licensing a stronger claim. The P97490 `propagation_review` was retitled
  accordingly, from `SOURCE_BAD`/`SOURCE_MISCITATION` to `SOURCE_WEAK_OR_INFERRED`:
  nothing is miscited, the donor's row simply rests on a faint band.
- **Donor tracing corrected.** The old explanation said the keyword line and "its
  three GOA rows" all trace to mouse Adcy8's GO:0014069 IDA on PMID:17335981. GOA
  in fact carries four GO:0014069 rows on P40145 — one IEA plus three ISS — of which
  two ISS come from P97490 (mouse Adcy8, IDA on PMID:17335981) and one from O88444
  (mouse Adcy1), whose own GO:0014069 row is an IDA on **PMID:18448650**. Verified
  in QuickGO (`geneProductId=O88444,P97490&goId=GO:0014069&goUsage=exact`). The
  "four postsynaptic-density rows" in the reference note and the "three" in the
  defect explanation are now reconciled: four rows in GOA, collapsed to three in
  the review because two of the P97490 ISS rows differ only in DATE.
- **"Cached as abstract only" dropped from two more reference notes.** PMID:19158400
  and PMID:19305019 both carry `full_text_available: true` (268 and 267 lines).
  Verdicts unchanged.
- **Row-count difference checked, no change made.** ADCY8-goa.tsv holds 108 data
  rows and 58 ISS rows; the review holds 104 and 54. The difference is the four
  exact duplicates recorded in item 9 above, which differ only in DATE. Confirmed
  by collapsing the GOA rows on every field but DATE (four duplicate rows). The
  collapse is deliberate and no YAML change was needed.
