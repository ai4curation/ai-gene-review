# GPR17 (G protein-coupled receptor 17; UniProt Q13304) — review notes

## Sources used

- `GPR17-goa.tsv`: **21 rows, no experimental evidence code** (3 IBA, 7 IEA, 11 TAS).
  Broken down: 3 IBA from GO_Central (`GO_REF:0000033`, PANTHER node PTN000660850);
  7 IEA = 3 InterPro2GO (`GO_REF:0000002`), 1 UniProt SubCell (`GO_REF:0000044`),
  2 Ensembl Compara projections from rat (`GO_REF:0000107`) and 1 GOC inter-ontology
  inference (`GO_REF:0000108`); 11 TAS = 8 Reactome reactions plus 3 PINC rows from a
  single 1996 paper (PMID:8558062). Eleven of the 21 rows are `GO:0005886` plasma
  membrane (1 IBA, 1 IEA, 9 TAS).
- `GPR17-uniprot.txt` (entry version 191, 2026-11-04). 367 aa, 40989 Da (SQ line), seven
  predicted transmembrane helices with an extracellular N-terminus, a PROSITE-ProRule
  disulfide (Cys132–Cys209) and three predicted N-glycosylation sites. The `DE RecName`
  is still "Uracil nucleotide/cysteinyl leukotriene receptor" and the CC FUNCTION block
  still asserts that dual specificity with `ECO:0000269|PubMed:16990797`; both are
  audited below.
- `GPR17-deep-research-affinage.md` (31 PMIDs; audited below). Accurate and unusually
  useful on the ligand controversy.
- `interpro/panther/PTHR24232/PTHR24232-paint.tsv` — the PAINT IBD slice for the family
  (13 rows), which carries all three of this gene's IBD nodes.
- `reactome/R-*.md` — local cache; 6 of the 8 Reactome ids on the gene are cached.
- Literature: Europe PMC search, QuickGO queried by term id and by gene product for
  comparator and orthologue checks, OLS/QuickGO for every authored GO id (none obsolete).
- PANTHER, Reactome, rest.uniprot.org and the GO term database host are blocked here, so
  there is no `just phylo` tree extract; the PAINT export above is used instead.
  RGD and the Alliance are also unreachable, which matters for one identifier (below).

## Summary of core function

GPR17 is a brain-enriched class A (rhodopsin-like) G protein-coupled receptor of the
"purinergic cluster", phylogenetically between the P2Y nucleotide receptors and the
cysteinyl-leukotriene receptors. It has two splice isoforms differing only in the
N-terminus: the displayed Q13304-1 (367 aa, "long") and Q13304-2 (339 aa, "short", and
the MANE-Select product), the latter being the only form present in rodents. **The
receptor is still an orphan**: it has no agreed endogenous agonist, and what it does
have instead is high constitutive activity through Gi, which the cryo-EM structure
explains — extracellular loop 2 folds into its own orthosteric pocket and acts as a
tethered self-agonist. Its best-established biology is in the oligodendrocyte lineage,
where it is transiently expressed in newly post-mitotic NG2+ precursors and
pre-myelinating oligodendrocytes, is absent from mature myelin, and acts as a
cell-intrinsic brake that must be desensitized (by GRK2/GRK5) and down-regulated for
terminal maturation to proceed. A second, ligand-independent function is the
constitutive suppression of cysteinyl leukotriene receptor 1 (CysLT1R) signalling
through physical association. Rodent genetics adds roles in food intake and energy
balance (AgRP and POMC neurons, oligodendrocytes, enteroendocrine cells) that are not
reviewed as annotations here.

## Key papers

- **PMID:8558062** (Raport et al. 1996, J Leukoc Biol; abstract only; PubMed
  publication type **Review**). The source of all three PINC TAS rows. It reports
  degenerate-PCR cloning of seven novel receptors and their chromosomal mapping, with no
  ligand or functional assay of any kind:
  [source: PMID:8558062 "Using degenerate oligonucleotides and polymerase chain reaction, we"],
  [source: PMID:8558062 "that receptors with the highest sequence similarity are closely linked on human chromosomes. This close genetic association suggests a functional relationship as well."]. The receptor
  it describes as "R12" is GPR17 (UniProt cites this paper as reference 1 for the
  genomic sequence of isoform 2). It is the only basis GOA has for
  `GO:0004950` chemokine receptor activity, and the ultimate basis for the inferred
  `GO:0070098` chemokine-mediated signaling pathway row.
- **PMID:9523551** (Blaesius et al. 1998, J Neurochem; abstract only, cached for this
  review). Cited by UniProt
  for the two isoforms; its title — "A novel **orphan** G protein-coupled receptor
  primarily expressed in the brain is localized on human chromosomal band 2q21" — is
  itself the contemporaneous verdict on the 1996 chemokine-receptor assignment.
- **PMID:16990797** (Ciana et al. 2006, EMBO J; abstract only). The deorphanization
  claim: [source: PMID:16990797 "GPR17, a Gi-coupled orphan receptor at intermediate phylogenetic position between P2Y"] ... "is specifically activated by both families of
  endogenous ligands". EC50 nanomolar for CysLTs, micromolar for uracil nucleotides, by
  [35S]GTPgammaS binding; antisense/antagonist protection in a rat focal ischaemia model.
  This single paper is the `ECO:0000269` evidence behind UniProt's protein name and
  FUNCTION block.
- **PMID:20148890** (Benned-Jensen & Rosenkilde 2010, Br J Pharmacol; full text). The
  first isoform-resolved pharmacology of the **human** receptor. Both isoforms are
  constitutively active through Gαi: [source: PMID:20148890 "both human isoforms of GPR17 inhibited a forskolin-induced CREB activity with approximately 75%"],
  [source: PMID:20148890 "the presence of this toxin completely reduced the level of [35S]-GTPγS binding to hGPR17-L and -S membranes to the level observed in pcDNA3 control membranes"]. Uracil nucleotides activated the short isoform at micromolar
  potency and the long isoform 50- to 170-fold more weakly; the cysteinyl leukotrienes
  neither activated nor bound either isoform. Partial support for the nucleotide claim,
  clear refutation of the leukotriene claim.
- **PMID:23908386** (Qi, Harden & Nicholas 2013, J Pharmacol Exp Ther; full text). The
  short **human** isoform (sequence identical to NP_001154888.1) HA-tagged and expressed
  in five cell lines: no cAMP, inositol-phosphate, calcium or internalization response
  to UDP, UDP-glucose, UDP-galactose or LTC4, with surface expression verified each time
  [source: PMID:23908386 "In all cases, expression of GPR17 at the cell surface was verified by an intact cell RIA"]. The same paper independently reproduces the CysLT1R result:
  [source: PMID:23908386 "LTC promoted a 3- to 4-fold increase in inositol phosphate accumulation in CysLTR1-expressing cells, but agonist-stimulated response in cells coexpressing CysLTR1 with GPR17 was reduced by ∼85%."] — with the caveat, which
  Maekawa did not see, that CysLTR1 surface expression also fell by about half.
- **PMID:28254957** (Simon et al. 2017, Mol Pharmacol; abstract only; carries a published
  erratum). The most comprehensive negative study: eight assay platforms, three species,
  primary cells included, with co-application and partner-receptor reconstitution tried,
  and no activation by uracil nucleotides or cysteinyl leukotrienes
  [source: PMID:28254957 "Herein we report that uracil nucleotides and cysteinyl leukotrienes do not activate human, mouse, or rat GPR17 in various cellular backgrounds, including primary cells"]. It also finds that cangrelor and ticagrelor do not antagonize GPR17,
  which undercuts every conclusion resting on cangrelor as a blocking tool, while
  explicitly leaving the myelination role standing
  [source: PMID:28254957 "Whereas regulation of central nervous system myelination by GPR17 is well established, verification of activity of its putative endogenous ligands has proven elusive so far."].
- **PMID:36214386** (Harrington et al. 2023, Br J Pharmacol; abstract only). Screened 77
  oxysterols; five activate GPR17, including 24(S)-hydroxycholesterol, confirmed in rat
  primary oligodendrocytes, with a brain HPLC fraction containing 24S-HC active in vitro.
  Opens by stating [source: PMID:36214386 "Despite multiple claims that the biological ligand has been identified, it remains an orphan receptor."]. A candidate, not a settled ligand.
- **PMID:26971834** (Parravicini et al. 2016, Cell Signal; abstract only). The one report
  of activation by a chemokine: [source: PMID:26971834 "we demonstrate that GPR17 can be activated by SDF-1, a ligand of chemokine receptors CXCR4 and CXCR7"]. From the
  laboratory whose nucleotide/CysLT claims did not replicate, using cangrelor as the
  blocking tool, and not independently reproduced. It postdates the 1996 TAS row by
  twenty years and cannot retrospectively support it.
- **PMID:36105372** (Ye et al. 2022, MedComm; full text). 3.02 Å cryo-EM structure of the
  **human** GPR17–Gi complex in the ligand-free state
  [source: PMID:36105372 "We first solved cryo‐EM structure of human GPR17‐Gi complex in the ligand‐free state."], with ECL2 inserted into the orthosteric pocket as a tethered
  self-agonist; ECL2 point mutants and linker replacements lose constitutive Gi signalling
  without losing surface expression
  [source: PMID:36105372 "mutations of C209, Y213, and R214 of ECL2 greatly reduced the constitutive Gi‐mediated cAMP signaling"]. The pocket is lined with hydrophilic
  residues, which the authors read as pointing to a hydrophilic endogenous ligand — the
  opposite prediction from the oxysterol hypothesis.
- **PMID:24150254** (Hennen et al. 2013, Sci Signal; full text). The surrogate agonist
  MDL29,951 at recombinant **human** GPR17 (HEK293, CHO and 1321N1 lines) engages Gi, Gs
  and Gq and recruits β-arrestin2; pertussis toxin isolates the Gi arm
  [source: PMID:24150254 "pretreatment of cells with the Gαi inhibitor pertussis toxin (PTX) abolished MDL29,951-mediated attenuation of cAMP formation"]. In mouse primary
  oligodendrocytes it settles the direction of the myelination effect
  [source: PMID:24150254 "these data provide evidence that both the presence and activation of GPR17 inhibit the oligodendrocyte maturation program"], with GPR17-null cells as the
  specificity control.
- **PMID:19838178** (Chen et al. 2009, Nat Neurosci; full text). The mouse genetics.
  Transgenic sustained expression in oligodendrocytes causes a dysmyelinating phenotype
  [source: PMID:19838178 "In GPR17 transgenic animals, we observed a significant reduction of Mbp and Plp1 expression in the cerebral white matter region at P14"], while the null is the
  mirror image [source: PMID:19838178 "Thus, in vitro and in vivo observations suggest that the loss of GPR17 function accelerates oligodendrocyte precursor differentiation and myelination."]. OPC formation and proliferation are unaffected in both, so the
  phenotype is a maturation block, not a precursor defect.
- **PMID:19561298** (Maekawa et al. 2009, PNAS; abstract only). GPR17 as a constitutive
  negative regulator of CysLT1R: co-transfection abolishes the LTD4 calcium response and
  [3H]LTD4 binding without reducing CysLT1R surface expression; the two receptors
  co-immunoprecipitate and [source: PMID:19561298 "colocalize on the cell surface of human peripheral blood monocytes"]; knockdown in **mouse** bone-marrow macrophages raises both
  CysLT1R surface protein and the LTD4 calcium flux; GPR17-deficient **mice** show
  increased vascular permeability that a CysLT1R antagonist blocks. Conclusion:
  [source: PMID:19561298 "our findings suggest that GPR17 is a ligand-independent, constitutive negative regulator for the CysLT(1)R that suppresses CysLT(1)R-mediated function at the cell membrane."] The species of the receptor used in the co-transfection experiments is
  not stated in the abstract; PMID:23908386 reports that Maekawa used human or mouse GPR17.
- **PMID:34144038** (Conley et al. 2021, J Biol Chem; full text). Nine human GPR17
  missense variants from metabolic-disease cohorts, all on the long isoform numbering.
  Direct evidence on the human protein for both the location
  [source: PMID:34144038 "receptor localized on plasma membrane was detected in nonpermeabilized cells"] and the Gi arm [source: PMID:34144038 "MDL29,951-mediated hGPR17L signaling inhibited forskolin-stimulated cAMP production in a concentration-dependent manner with a pIC50 value of 8.52"].
- **PMID:21209081** (Fumagalli et al. 2011, J Biol Chem; abstract only). The dissenting
  direction. In purified rodent OPCs, GPR17 activation inhibits cAMP, and
  [source: PMID:21209081 "uracil nucleotides promoted and GPR17 inhibition, by either antagonists or siRNAs, impaired the normal program of OPC differentiation."] — i.e. GPR17 reads as
  pro-differentiation in this system. Also establishes the expression window:
  "GPR17 presence was restricted to very early differentiation stages and completely
  segregated from that of mature myelin."
- **PMID:21956849** (Boda et al. 2011, Glia; abstract only). The in vivo expression
  sequence in rat and mouse cortex, including
  [source: PMID:21956849 "As soon as cells exit mitosis, a fraction of NG2-expressing cells displays accumulation of GPR17 protein in the Golgi apparatus."]
  — the basis of Affinage's Golgi grounding, and biosynthetic transit rather than a
  demonstrated steady-state residence.
- **PMID:40544085** (Lewash, Kostenis & Müller 2025, Trends Pharmacol Sci; abstract only).
  The current field summary: [source: PMID:40544085 "The orphan G protein-coupled receptor (GPCR) GPR17, whose physiological agonist remains unknown, has emerged as a promising drug target for multiple sclerosis (MS)."] Two of the three authors are from the laboratory
  that produced the negative pharmacology, so it is not a neutral referee; but a 2026
  medicinal-chemistry literature that still calls the receptor orphan says the same.

## Verdicts on the 21 GOA rows

| Term | Rows | Action | Why |
|---|---|---|---|
| GO:0004930 G protein-coupled receptor activity | IBA, IEA | ACCEPT ×2 | Core MF. Constitutive Gi coupling of both human isoforms, the Gi-bound cryo-EM structure, and the PAINT IBD node at Bilateria. The right depth: no ligand-specific child is supported, because the receptor is an orphan. |
| GO:0004950 chemokine receptor activity | TAS | REMOVE | The cited paper is a 1996 review that assigned the receptor to the chemokine receptor family on degenerate-PCR sequence similarity and chromosomal linkage, with no ligand assay; the receptor was called an orphan two years later and is still called one in 2025. PINC defect filed. |
| GO:0005886 plasma membrane | IBA, IEA, TAS ×9 | ACCEPT ×11 | Correct and core. Shown directly for the human protein by surface ELISA, intact-cell RIA, non-permeabilized immunostaining and FACS. |
| GO:0007186 GPCR signaling pathway | IBA, IEA, TAS | ACCEPT ×3 | Core BP, and the only pathway term GOA has for the gene. |
| GO:0016020 membrane | IEA | TOO_GENERAL | True but says nothing once plasma membrane is asserted on eleven rows; its own evidence (a 7TM family signature) cannot resolve which membrane. |
| GO:0033612 receptor serine/threonine kinase binding | IEA | REMOVE | Ensembl projection of a rat RGD IPI that records binding to **GRK2** — a cytosolic receptor *kinase*, not a receptor *with* kinase activity, which is what the term's definition requires. RGD defect filed (CONFIRMED, repoint to GO:0120283). |
| GO:0048709 oligodendrocyte differentiation | IEA | ACCEPT | Correct and the gene's central biology, though the row's own evidence is thin (see below). |
| GO:0070098 chemokine-mediated signaling pathway | IEA | REMOVE | A sound inter-ontology inference from the `GO:0004950` row, which is being removed. GOC defect filed. |

Plus two NEW rows: `GO:0045744` negative regulation of G protein-coupled receptor
signaling pathway (IDA, PMID:23908386) and `GO:0048715` negative regulation of
oligodendrocyte differentiation (ISS, donor mouse Q6NS65, PMID:19838178).

## The ligand controversy, weighed

The two claims in UniProt's protein name are not equally supported, and the review
treats them differently.

- **Cysteinyl leukotrienes: refuted.** Five groups report no activation and no binding —
  Heise et al. 2000 in Xenopus oocytes (as reported in PMID:23908386), Maekawa 2009
  ("failed to mediate calcium flux in response to leukotriene D4 with stable
  transfectants"), Benned-Jensen 2010 ("neither of the isoforms was activated or bound by
  the cysteinyl leukotrienes"), Qi 2013 (five cell lines, four readouts) and Simon 2017
  (eight platforms, three species). No independent laboratory has reproduced the 2006
  result.
- **Uracil nucleotides: contested, with the weight against.** Ciana 2006 (GTPgammaS),
  Benned-Jensen 2010 (short isoform, micromolar, CREB and GTPgammaS) and Buccioni 2011
  (GloSensor only, per PMID:23908386's discussion) see activation; Maekawa 2009, Qi 2013
  and Simon 2017 do not. Qi 2013 notes that the discrepancy persists even between the
  laboratories that do see activity, and that GPR17-transfected COS-7 cells, unlike P2Y
  receptor transfectants, show no elevated basal inositol phosphates — so even released
  endogenous nucleotides fail to activate it.
- **What replaced them.** Constitutive Gi activity, independently reported by
  Benned-Jensen 2010 (human and mouse), Hennen 2013 and Ye 2022, and given a structural
  mechanism by the cryo-EM ECL2 self-agonist. Candidate exogenous activators (oxysterols,
  SDF-1) exist but none is established.

Consequences for curation: GOA is, as it happens, unharmed — it never carried a uracil
nucleotide or leukotriene receptor activity row for this gene, so there is nothing to
remove. The defect is in UniProt, whose `DE RecName` and CC FUNCTION still state the
dual specificity as fact on the strength of one 2006 paper, and in Reactome, which
places the gene in both "Leukotriene receptors" (R-HSA-391906) and "P2Y receptors"
(R-HSA-417957) per the `DR Reactome` lines of the UniProt record. The Reactome rows that
actually reach GOA are generic plasma-membrane-location rows and are accepted.

## The 1996 chemokine legacy

Three of the 21 rows (`GO:0004950`, `GO:0005886`, `GO:0007186`) are PINC TAS rows made in
2003 from PMID:8558062, and a fourth (`GO:0070098`) is GOC's inter-ontology inference from
the first of them. The paper is a review that identified seven sequences by degenerate PCR
and inferred a functional relationship from chromosomal linkage. Of the three terms it was
used for, two (plasma membrane, GPCR signaling pathway) are true of the gene for other
reasons and are kept; the chemokine-receptor claim is the one that has never been borne
out. GPR17 is not in the chemokine-receptor branch of the family in any modern
classification — its PANTHER subfamily is PTHR24232:SF44, which the UniProt record names
"URACIL NUCLEOTIDE_CYSTEINYL LEUKOTRIENE RECEPTOR", and its InterPro PRINTS match is
PR01157 P2YPURNOCPTR, the P2Y purinoceptor signature. The one chemokine-adjacent observation that has survived is
heterodimerization with CXCR2 and CXCR4 (PMID:36613703, and an IntAct-curated
Q13304-2 / P25025 CXCR2 interaction in the UniProt record) — a receptor-receptor
association, not chemokine recognition.

## GO:0033612, and where it came from

The human row is an Ensembl Compara projection (`GO_REF:0000107`) from rat Gpr17
(Q09QM4 / ENSRNOP00000091710). Querying that accession in QuickGO shows the source: rat
Gpr17 carries `GO:0033612` by **IPI** from PMID:26228571, assigned by RGD on 2018-03-22,
with `RGD:2062` in WITH/FROM. RGD is unreachable from here, so the identifier could not be
looked up forwards; it is identified by triangulation instead. Querying QuickGO by that
reference returns five rows, and two of them pin it down: rat Mdm2 also carries
`GO:0033612` with `RGD:2062` in WITH/FROM, and rat Grk2 (P26817) carries `GO:0001664`
G protein-coupled receptor binding with rat Gpr17 (`RGD:1589785`) in WITH/FROM. The only
entity that both GPR17 and Mdm2 bind in that paper is GRK2, and the Grk2 row is the
reciprocal of the Gpr17 row. The reverse lookup then settles it from the records
themselves: the EBI proteins API shows P26817 (GRK2_RAT, gene `Grk2`) cross-referencing
`RGD:2062`, and Q09QM4 (GPR17_RAT, gene `Gpr17`) cross-referencing `RGD:1589785`. So
`RGD:2062` is rat Grk2/Adrbk1, and the defect is filed as a correction
(CONFIRMED/REPOINT) rather than a query. The paper's full text was still not read, so the
interaction itself is taken as the curator reports it and only the term is disputed.

That makes the term wrong by definition rather than by biology. `GO:0033612` is defined as
"Binding to a receptor that possesses protein serine/threonine kinase activity" and sits
under `GO:0005102` signaling receptor binding — it is for TGF-beta, activin and BMP
receptors. GRK2 is a cytosolic G protein-coupled **receptor kinase**: it phosphorylates
receptors, it is not one. The correct term for the interaction is `GO:0120283` protein
serine/threonine kinase binding (live, checked in QuickGO). This looks like a label read
in place of a definition, and the row has since spread: mouse Gpr17 carries the same term
by ISO from the rat row and by IEA from Ensembl, so three species now assert it.

The underlying biology is real — GRK2 and GRK5 desensitize GPR17, and that is how the
receptor is switched off for terminal maturation (PMID:24613411, PMID:26228571) — but it
is real in rodent OPCs, it makes GPR17 the kinase's substrate rather than an
informative binder, and no human experiment supports it. The human row is removed; a
`GO:0120283` row is not proposed in its place.

## The oligodendrocyte rows, and a curation gap

`GO:0048709` is the only row in GOA that touches the gene's central biology, and its
evidence chain is startlingly thin: the human row is an Ensembl projection of the mouse
and rat rows; the mouse row is an Ensembl projection too; and the rat row at the end of
the chain is an **IEP** — an expression-pattern inference — from PMID:24613411, a paper
about GRK-mediated desensitization. That rat IEP is the only row with an experimental
evidence code for oligodendrocyte differentiation, or any descendant of it, anywhere in the
orthologue set — IEP counts as experimental in GO's scheme, but it is an expression
correlation, not a perturbation (checked in QuickGO for Q13304, Q6NS65 and Q09QM4; the full
annotation sets are 21, 13 and 10 rows respectively, so this is a complete check, not a
sampled one). `projects/IEP.md` names this exact shape as one of its recurring failure
patterns — a developmental time course read as a tissue-building role — and reports that
only 22.5% of IEP rows in this corpus were accepted. Here the term is accepted anyway, not
on the strength of the IEP but because the lineage-restricted expression and the mouse
genetics establish it independently; what the IEP cannot do is fix the direction, which is
why the negative-regulation term is added as a separate ISS row rather than by MODIFY.

Meanwhile the mouse literature is as strong as loss-of-function evidence gets: a germline
knockout with precocious myelination, a transgenic overexpressor with a dysmyelinating
phenotype, a selective agonist that blocks maturation in heterozygous but not knockout
primary oligodendrocytes, and AAV knockdown that restores myelin after haemorrhage. None
of it has been curated into GO for any species. That is a curation gap at MGI and
GO_Central rather than a knowledge gap, so it is recorded here and as a suggested
question rather than as a `knowledge_gaps` entry or a source defect.

**Direction.** The genetic and pharmacological evidence agrees that GPR17 is a brake:
knockout accelerates, overexpression blocks, agonist blocks with the knockout as control,
and the effector arm (nuclear ID2/ID4) is itself annotated to negative regulation of
oligodendrocyte differentiation in mouse. Against that, Fumagalli 2011 reports that
antagonists and siRNAs *impair* OPC differentiation in purified rodent OPCs, which reads
the other way. The two are usually reconciled as stage dependence — GPR17 is needed
transiently at an early step and must then be switched off — and the Abbracchio-lab
result also rests in part on cangrelor, which Simon 2017 (PMID:28254957) reports its study
does not support as a GPR17 antagonist (that paper tested cangrelor and ticagrelor; the
antagonist pharmacology including MRS2179 is PMID:23640798, whose full text was not read).
The review therefore keeps the direction-neutral
`GO:0048709` row, which both camps support, and adds the negative-regulation term as a
separate ISS row with the dissent recorded in its reason.

## The CysLT1R interaction

This is the gene's other well-supported molecular activity, and GOA records none of it.
Two independent laboratories agree: Maekawa 2009 (co-transfection abolishes the LTD4
calcium response, ERK phosphorylation and [3H]LTD4 binding; co-IP; colocalization on
human monocytes; mouse macrophage knockdown; mouse knockout in vivo) and Qi 2013
(coexpression in human 1321N1 cells cuts the LTC4 inositol-phosphate response by ~85%).
They differ on mechanism: Maekawa saw no change in CysLT1R surface expression and
concluded that GPR17 suppresses the receptor at the membrane, while Qi saw a ~50% drop in
CysLT1R surface expression and argued that the remaining receptor should still be
sufficient for full signalling. Either way the pathway is suppressed, which is what
`GO:0045744` asserts; the mechanism question goes to suggested questions.

GO's only record of this anywhere is bare `GO:0005515` protein binding on **mouse** Gpr17,
IPI from the same PMID:19561298, with mouse Cysltr1 (Q99JA4) in WITH/FROM, assigned by
IntAct. Per the repo's protein-binding policy that row says nothing about function. The
NEW row proposed here is the informative form of the same observation, and the human
evidence (human GPR17 plus human CysLTR1 in human 1321N1 astrocytoma cells, PMID:23908386)
supports IDA on the human protein rather than an orthology transfer.

## The PAINT node

`PTHR24232-paint.tsv` carries three IBD rows, all at node **PTN000660850**, taxon:33213
(Bilateria): `GO:0005886` (17 seeds, 2026-05-29), `GO:0004930` (22 seeds, 2026-08-28) and
`GO:0007186` (14 seeds, 2026-05-29) — exactly the three terms the gene's IBA rows carry.
Comparing the extract's seed lists with the rows' WITH/FROM columns item by item: the
plasma membrane and pathway lists match exactly (17 and 14, ignoring the PTN node itself,
which GOA lists and the extract does not); for `GO:0004930` the extract adds one seed,
`ZFIN:ZDB-GENE-120201-1`, and drops none, which is expected because the extract is dated
2026-08-28 and the GOA row 2026-05-29. The extract post-dates the row.

Q13304 is not among the seeds of any of the three nodes, which is consistent with the
gene having no experimental annotation of its own. All three IBD placements are at the
generic GPCR level, where they are safe for a receptor whose own ligand is unknown, and
none is disputed here. The PANTHER host is blocked, so the tree itself (node depth, seed
bracketing, losses on the path to the gene) was not inspected;
`PTHR24232-entries.csv` is a representative-entry subset, a lead rather than proof, and
was not needed since no IBA row is overruled.

## Audit of the Affinage record

Relevance HIGH, correctness DISPUTED. The narrative is accurate, well cited and
unusually useful on the one judgement this review had to make: it states plainly that
"The endogenous ligand remains unresolved" and names the contradicting multi-platform
studies, and it is the only source consulted that puts the constitutive CysLT1R
suppression and the constitutive Gi activity in the same frame. Its 31 PMIDs cover the
functional literature better than any other single source here. Checks run and their
results:

- **Verified.** The cryo-EM/ECL2 self-activation claim, the ID2/ID4 mechanism, the
  transgenic/knockout myelination phenotypes, the GRK2/GRK5 ligand-biased desensitization,
  the SNX27 recycling, the Golgi accumulation in newly post-mitotic NG2+ cells, the
  oxysterol screen, the SDF-1 report, and the 2006 EC50 ranges — each matches the cited
  abstract or full text.
- **Checked and *not* a defect.** The row for PMID:34144038 says GPR17-G136S "loses cAMP,
  Ca2+, and β-arrestin signaling". The Results section reports a ~400-fold potency shift
  with efficacy preserved, which looks like an overstatement — but the paper's own
  abstract says "GPR17-G136S lost the capacity for agonist-mediated cAMP, Ca2+, and
  β-arrestin signaling", so Affinage reproduced its source faithfully. The tension is
  inside the paper.
- **Defect filed: the molecular-activity grounding.** It offers `GO:0060089` molecular
  transducer activity (a distant ancestor of the right term) and `GO:0098772` molecular
  function regulator activity, and omits `GO:0004930` G protein-coupled receptor activity
  — the actual activity, which the narrative's own first sentence asserts. `GO:0098772` is
  the branch for enzyme and channel regulators; nothing in the record supports it for this
  receptor. Recorded as an AFFINAGE source defect.
- **Not imported, recorded here instead.** The localization grounding lists Golgi
  apparatus and endosome beside plasma membrane without distinguishing steady-state
  residence from biosynthetic transit (Golgi, in rodent cortex) and
  agonist-driven internalization (endosome, in transfected cells). Neither was added as a
  row. The pathway grounding is three Reactome top-level pathways, too coarse to use.
- **Species precision.** The record writes "monocyte cell surfaces" and "macrophages" for
  what the source gives as human peripheral blood monocytes and mouse bone-marrow-derived
  macrophages. An omission rather than an error, but it is the kind that propagates.

## Open questions

1. Should this gene have experimental annotations at all? There is direct human evidence —
   surface localization by three methods, constitutive and agonist-driven Gi signalling in
   three cell backgrounds, a 3.02 Å structure with Gi bound, and nine characterized missense
   variants — and GOA carries not one experimental row. The batch policy is to cite that
   evidence on the existing rows rather than duplicate it, which is what was done, but a
   curator could make IDA rows for `GO:0004930`, `GO:0005886` and `GO:0007193` from
   PMID:36105372, PMID:34144038 and PMID:24150254.
2. `GO:0007193` adenylate cyclase-inhibiting G protein-coupled receptor signaling pathway
   is the term the evidence most obviously supports and the gene does not carry it. It was
   deliberately **not** proposed as a NEW row, because CLAUDE.md flatly rejects a NEW term
   that is a descendant of one the gene already carries, and it is a child of the accepted
   `GO:0007186`; and it could not be reached by MODIFY either, because no existing row's own
   evidence (a PANTHER node, an InterPro signature, a 1996 sequence paper) reaches the Gi
   arm. Should the rule bend for a coupling term, or should a curator add the row directly?
3. How should constitutive activity be annotated? `GO:0004930` requires "combining with an
   extracellular signal and transmitting the signal across the membrane"; GPR17's
   extracellular signal is its own ECL2. The project's GPCR policy (`projects/GPCR.md`) says constitutive-activity
   evidence counts for keeping `GO:0004930`, which is what was done, but GO has no way to say
   that a receptor is its own agonist.
4. Will RGD repoint the rat `GO:0033612` row to `GO:0120283`, carrying the mouse ISO and
   human IEA copies with it? `RGD:2062` is rat Grk2, confirmed above from the UniProt
   cross-references in both directions; does anything in the paper's full text, which was
   not read here, bear on the choice of term?
5. Twenty years of mouse genetics on myelination are uncurated in GO for every species,
   while the only oligodendrocyte row in the family descends from a rat IEP. Is this a
   known backlog at MGI/GO_Central, and is `GO:0048715` or `GO:0048709` the term MGI would
   use for the knockout and transgenic phenotypes?
6. Does the GPR17–CysLT1R suppression work by heterodimer formation at the membrane
   (Maekawa) or partly by reduced CysLT1R surface delivery (Qi), and does the same
   mechanism explain the CXCR2 and CXCR4 heterodimers?
7. UniProt's `DE RecName` and CC FUNCTION still assert the dual uracil-nucleotide/CysLT
   specificity. Would UniProt move it to a CAUTION note, as it has for other contested
   deorphanizations?

## Validation

`uv run --no-sync ai-gene-review validate --verbose genes/human/GPR17/GPR17-ai-review.yaml`
— see the final report for the outcome and for the warnings that are expected in this
environment (no PANTHER tree extract; two Reactome ids with no cached entry).
