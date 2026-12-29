# APOA1 (human, P02647) curation notes

## Provenance and method

No deep-research provider keys were available for this session, so no
`-deep-research-<provider>.md` file exists. The literature search was done
manually (2026-11-23) with PubMed (queries: "apolipoprotein A-I ABCA1 JAK2
STAT3"; "Janus kinase 2 modulates the apolipoprotein interactions with ABCA1")
plus the abstracts/full texts of every PMID cited in the GOA file, cached under
`publications/`. Most cached papers are abstract-only; full text was available
for PMID:23726972, PMID:21481393 and the interactome screens.

## Biology summary

- APOA1 encodes the 267-residue preproprotein of apolipoprotein A-I, the major
  protein of plasma HDL, made by liver and small intestine and secreted
  [file:human/APOA1/APOA1-uniprot.txt "Major protein of plasma HDL, also found in
  chylomicrons. Synthesized in the liver and small intestine."].
- Core roles: reverse cholesterol transport by accepting cellular phospholipid
  and cholesterol through ABCA1 and acting as LCAT cofactor
  [file:human/APOA1/APOA1-uniprot.txt "Participates in the reverse transport of
  cholesterol from tissues to the liver for excretion by promoting cholesterol
  efflux from tissues and by acting as a cofactor for the lecithin cholesterol
  acyltransferase (LCAT)."].
- ABCA1-dependent lipid efflux to apoA-I: [PMID:11162594 "ApoA-I and all of the
  other exchangeable apolipoproteins tested (apoA-II, apoA-IV, apoC-I, apoC-II,
  apoC-III, apoE) showed greater than a threefold increase in cholesterol and
  phospholipid efflux from ABCAI-GFP transfected cells compared to control
  cells."]; [PMID:14703508 "ABCA1-mediated free cholesterol and phospholipid
  efflux to apolipoprotein A-I (apoA-I) were tightly coupled to each other both
  temporally and after treatment with ABCA1 inhibitors."].
- LCAT cofactor: [PMID:4335615 "A protein cofactor of lecithin:cholesterol
  acyltransferase."] (abstract-only record; activation of LCAT by apoA-I is
  textbook biochemistry).
- HDL reconstitution: [PMID:190223 "The two types incorporated all of the lipid
  constituents of native HDL and contained 2 and 3 mol of apo A-I,
  respectively."].
- SR-BI ligand on HDL: [PMID:10764676 "free apoAI,
  palmitoyl-oleoyl-phosphatidylcholine (POPC)-AI, and HDL are good ligands for
  human SR-BI"].
- Human genetics: L178P heterozygotes have ~50% apoA-I and low HDL-C
  [PMID:15464323 "Heterozygotes exhibited lower plasma levels of apoA-I (-50%; p
  < 0.0001) and high-density lipoprotein cholesterol (-63%; p < 0.0001)."].
- ABCA1 protein stabilization by apoA-I: [PMID:16210729 "In contrast, apoA-I and
  peptides stabilized ABCA1 protein even in the absence of an active JAK2"]; the
  same for ABCA7 [PMID:20495215 "apoA-I and apoA-II stabilize ABCA7 against
  degradation"].
- Amyloid: apoA-I itself forms amyloid (AApoAI amyloidosis)
  [PMID:27992182 "In the presence of heparin, the rate and thioflavin T
  responsiveness of the aggregates formed at pH 4 increase and short
  amyloid-like fibrils are observed"].

## Ligand verdict: apoA-I-mediated signaling pathway (GO:0038027)

Question (LIGANDS_IN_SIGNALING section 3, category A): does APOA1 do work in
the signaling step as ligand, or is it only necessary?

Evidence that apoA-I is the initiating ligand, with ABCA1 as its receptor:

1. ApoA-I binding to ABCA1 stimulates JAK2 autophosphorylation
   [PMID:14668333 "Acute incubation of ABCA1-expressing cells with apoA-I had no
   effect on ABCA1 phosphorylation but stimulated JAK2 autophosphorylation."].
2. ApoA-I activates Cdc42/PAK1/JNK through ABCA1; abolished in Tangier
   fibroblasts and with glyburide [PMID:16443932 "We conclude that ABCA1
   transduces signals from apoA-I by complexing and activating Cdc42 and
   downstream kinases and, therefore, acts as a full apoA-I receptor."].
3. ApoA-I/ABCA1 activates JAK2-STAT3 via STAT3 docking sites on ABCA1, and this
   is separable from lipid transport [PMID:19783654 "Here we show that the
   ABCA1-mediated activation of JAK2 also activates STAT3, which is independent
   of the lipid transport function of ABCA1."]; [PMID:26989082 "We showed that
   activation of STAT3 by the interaction of apoA-I/ABCA1 without cholesterol
   efflux could significantly decrease proinflammatory cytokine expression in
   macrophages."].
4. In human THP-1 macrophages, apoA-I induces tristetraprolin via JAK2/STAT3,
   and blocking the apoA-I/ABCA1 interaction abolishes it [PMID:21339300 "When
   blocking interaction of apoA-I with ATP-binding membrane cassette transporter
   A1 (ABCA1), a major receptor for apoA-I in macrophages, it would almost
   totally abolish the effect of apoA-I on tristetraprolin expression."].

Participation test: the step is ligand binding to the receptor. ApoA-I is the
extracellular protein that binds ABCA1 and triggers the intracellular cascade;
the pathway is named after it, and the GO definition begins with "apolipoprotein
A-I binding to its receptor". This is the ligand role GO assigns to every other
receptor ligand (receptor ligand activity is part_of signal transduction), not
mere necessity or substrate status. The STAT3 branch is separable from lipid
efflux (point 3), so apoA-I is not only the lipid acceptor whose removal
abolishes a downstream readout. Verdict: **yes, APOA1 acts as the receptor
ligand**; NEW involved_in GO:0038027 (IDA, PMID:19783654) is proposed, the GPCR
row from PMID:16443932 is MODIFIED to GO:0038027 (ABCA1 is not a GPCR), and the
receptor-specific binding rows (GO:0034190, GO:0034191, GO:0005102) are MODIFIED
to receptor ligand activity (GO:0048018) per LIGANDS_IN_SIGNALING decision 4.

Caveats: much of the downstream work comes from two groups (Oram/Tang and
C.-K. Tang); several papers use apoA-I mimetic peptides; much is in mouse
macrophages or BHK cells with purified human apoA-I. The role is a secondary,
anti-inflammatory facet; lipid efflux and LCAT activation remain the core.

Comparator: ABCA1 already carries GO:0038027 (IEA, GO_REF:0000108 from
apolipoprotein A-I receptor activity), and ligands in other modules carry their
pathway term (project section 1), so the NEW row follows the established
ligand convention.

## Wrong-gene annotations: PMID:23726972 (apolipoprotein(a), LPA)

Eight UniProt rows (2014-07-30) cite Riches et al. 2013, "Apolipoprotein(a) acts
as a chemorepellent to human vascular smooth muscle cells via integrin alphaVbeta3
and RhoA/ROCK-mediated mechanisms". The cached full text studies recombinant
apo(a), the LPA gene product (UniProtKB:P08519); apoA-I is not mentioned
anywhere in the full text. The rows (chemorepellent activity, negative
chemotaxis, integrin-mediated signaling, positive regulation of Rho signal
transduction, stress fiber assembly, substrate adhesion-dependent cell
spreading, NOT TGF-beta receptor signaling, NOT ERK1/2 cascade) belong to LPA;
QuickGO (queried 2026-11-23) shows none of them on P08519. Recorded as
WRONG_GENE_PRODUCT, CONFIRMED, REPOINT to UniProtKB:P08519.

## Other notable decisions

- GO:0034205 amyloid-beta formation (DisProt, PMID:27992182): the GO term
  comment restricts it to APP cleavage and points to GO:1990000 amyloid fibril
  formation; the paper is on apoA-I's own amyloid. MODIFY to GO:1990000.
- GO:0006656 phosphatidylcholine biosynthetic process (PMID:4335615): LCAT
  consumes phosphatidylcholine (transfers an acyl chain to cholesterol), so a
  cofactor of LCAT is not part of PC biosynthesis. REMOVE.
- Protein oxidation / peptidyl-methionine modification (PMID:12576517): apoA-I
  is the substrate of oxidation, not a participant. MARK_AS_OVER_ANNOTATED.
- Cytosol (Reactome chylomicron reactions): apoA-I is a secreted protein made in
  the secretory pathway; REMOVE.
- Generic protein binding rows: REMOVE per protein-binding policy; the
  informative interactions (ABCA1, LCAT, SR-BI) are captured by other rows.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

APOA1 carried 33 substantive negatives — 11 `REMOVE`, 22 `MARK`. Most of them were right, and the
work was finding the receipts for them, raising three that were understated and reversing two.

### Eight rows from a paper about a different apolipoprotein

Rows #100, #102, #151, #168, #174, #176, #187 and #200 — TGF-β receptor signaling, integrin-mediated
signaling, positive regulation of Rho signal transduction, chemorepellent activity, negative
chemotaxis, positive regulation of stress fiber assembly, the ERK1/ERK2 cascade and positive
regulation of substrate adhesion-dependent cell spreading — are **eight UniProt IDA rows made from
one paper**, [PMID:23726972] *"Apolipoprotein(a) acts as a chemorepellent to human vascular smooth
muscle cells"*.

The full text is cached, so this could be settled rather than suspected. It contains **zero**
occurrences of `apoA-I`, `apolipoprotein A-I` or `APOA1`, and **62** of
apo(a)/apolipoprotein(a)/Lp(a). The paper states: *"In this study we used in vitro methods to reveal
novel, but potentially adverse effects of recombinant human apo(a) on vascular SMC motility."*
Apolipoprotein(a) is the LPA gene product, a plasminogen-like protein unrelated to apoA-I beyond the
informal `apo` prefix. Because the whole text was read, no unread part can overturn the claim — this
is the confident tier under the project's wrong-gene rules. `CONFIRMED` `WRONG_GENE_PRODUCT`,
`REPOINT` to LPA (P08519), cause `SYMBOL_COLLISION`.

LPA currently carries **none** of the eight terms, so these are moves, not deletions.

### Three negatives were understated

**`GO:0018158` protein oxidation and `GO:0018206` peptidyl-methionine modification (#111, #112),
MARK → REMOVE.** The reason — apoA-I is the substrate of oxidation, not the agent — is right, and a
comparator query shows GO's convention is unambiguous. In human, `GO:0018158` is held by **LOX,
LOXL2** (three rows), **LOXL3** and **SUMF1**, and `GO:0018206` by **NAA60** and **PDF**: lysyl
oxidases, the formylglycine-generating enzyme, an N-terminal acetyltransferase, peptide deformylase.
Every holder performs the modification. The sole exceptions are APOA1 and APOA2, both from
[PMID:12576517] in a single UniProt event — *"Met residues in apoA-I and apoA-II become selectively
and consecutively oxidized"* — so the correction spans two genes. `CONFIRMED`, `DELETE_ROW`.

**`GO:0071402` cellular response to lipoprotein particle (#191), MARK → REMOVE.** [PMID:27477018]
*"identified a set of lipoprotein particles (including LDL) and apolipoproteins (including CLU/APOJ
and APOE) as ligands of TREM2"*. The responder is the TREM2-expressing microglial cell. The
comparator query returns a clean positive: the term's other human holders are ABCA1, ABCG1, SCARB1,
CD36, CD81, LDLR, TLR4, TLR6, AKT1, MYD88, SYK and TREM2 — receptors and responding-cell signalling
machinery. The only exceptions are APOA1, APOA2, APOB and APOE, all four from this one paper. The
ligand side of the same experiment is already correctly on this gene as `GO:0048018` receptor ligand
activity and `GO:0005102` signaling receptor binding, and **TREM2 already carries `GO:0071402` from
this reference**, so nothing is lost.

### Two were wrong

**`GO:0032489` regulation of Cdc42 protein signal transduction (#118) → KEEP_AS_NON_CORE.** Marked
because the signalling happens in the target cell. That is how every extracellular ligand works, and
GO annotates a ligand to the processes its receptor engagement regulates — which is what a
*regulation* term is for. [PMID:16443932] is titled *"Apolipoprotein A-I activates Cdc42 signaling
through the ABCA1 transporter"* and shows activation of Cdc42, PAK-1 and p54JNK, **abolished in
Tangier-disease fibroblasts lacking ABCA1**, potentiated by LXR/RXR-driven ABCA1 induction, lost in
ATPase-dead and C-terminally truncated ABCA1, with Cdc42 co-immunoprecipitating with ABCA1 only in
apoA-I-exposed cells. BHF-UCL made it as an IDA.

This project's own curation already agreed: `modules/apoa1_abca1_signaling.yaml` models the apoA-I →
ABCA1 step and names *"JAK2, STAT3, Cdc42, PAK1, JNK, SOCS3, tristetraprolin"* as its downstream
effectors from this same paper, and the ABCA1 review accepts `GO:0034188` apolipoprotein A-I receptor
activity (IDA, PMID:16443932). The APOA1 review was marking as an over-annotation the ligand half of
a mechanism the module curates as real. (The module and the PTHR18976 family review were re-checked
after this edit: 44 quotes, 0 failures — neither quotes the prose that changed.)

**`GO:0034362` low-density lipoprotein particle (#137) → KEEP_AS_NON_CORE.** Marked on the premise
that apoA-I is essentially absent from LDL and the family node is driven by apoE/apoB. The comparator
query refutes the premise: **APOA4** (IBA), **APOA5** (IDA), **APOC2** (IDA + nine IEA), **APOM**
(IDA) and **APOE** (four IDA) all carry it. GO accepts the minor presence of the exchangeable
apolipoproteins in LDL, and LDL proteomics detects apoA-I.

The tree does show a granularity concern, recorded rather than used to overrule: the IBD sits at
`PTN004504672`, *"a duplication node after Bilateria before Euteleostomi, with 94 leaves in 20 species
and 6 subfamilies"*, and of four seeds only one is a one-to-one ortholog against three paralogs.
Against that, one seed shares apoA-I's own branch and the nearest, rat Apoa1, joins it at
Euarchontoglires.

*A dissolved inference, recorded because it looked convincing.* I first found that rat Apoa1
(P04639) carries `GO:0034362` by an ARUK-UCL **IDA** and read that as independent experimental
grounding for the node. The IDA cites [PMID:9211985] — *"Association of human, rat, and rabbit
**apolipoprotein E** with beta-amyloid"*. An apoE paper. The row may itself be mis-attributed. The
conclusion survives on the comparator evidence alone, but not on that.

### Reactome's compartments, in Reactome's own words

Seventeen location rows (#81–#97) are Reactome TAS, and all were marked or removed for "transit, not
residence" reasons that the cached models now back verbatim:

- **Cytosol (#87, #88), `REMOVE`.** ApoA-I has a cleaved signal peptide (`FT SIGNAL 1..18`) and
  UniProt records `SUBCELLULAR LOCATION: Secreted.` — it enters the ER co-translationally and never
  sees the cytosol. Both rows come from events that stage chylomicron secretion through a *cytosolic
  chylomicron* entity; #87 is literally **"Cytosolic CMs translocate to extracellular region"**, whose
  own summary says the particles *"are secreted from intestinal cells"*. The compartment belongs to
  Reactome's modelling of the secretion step and propagates a false CC to every apolipoprotein in the
  particle. `CONFIRMED` `WRONG_TERM` to Reactome.
- **ER lumen (#84–#86), `MARK`.** R-HSA-174741 is chylomicron assembly, which *"takes place in the
  lumen of the endoplasmic reticulum"*; R-HSA-8952289 has apoA-I as a substrate of the secretory
  kinase FAM20C. Real presence, but transit — `projects/ORGANELLES.md` rule 7 requires a soluble
  signal-peptide protein shown to be *retained* for a `GO:0005788` row.
- **Plasma membrane (#89–#97), `MARK`.** Reactome calls apoA-I extracellular in its own summaries:
  *"ABCA1 associated with the plasma membrane binds **extracellular** apolipoprotein A-I (APOA1)"*,
  *"**Extracellular** apoA-I protein binds to the CUBN (cubilin) subunit"*, *"An **extracellular**
  spherical HDL particle binds to the plasma membrance-associated SR-BI receptor"*. The row records
  the reaction's compartment, not the ligand's.
- **Early endosome (#81–#83), `MARK`.** Chylomicron-remnant retinyl-ester handling in hepatocytes.
  R-HSA-2404140's summary is the receipt: the esters *"dissociate from chylomicron-associated
  proteins (CR)"* in the very event that supplies the endosomal compartment.

(In passing: R-HSA-382553's display name misspells the entity as "Apo1A". Not worth a defect entry.)

### `GO:0042157` lipoprotein metabolic process (#152)

GO defines this over *"any conjugated, water-soluble protein in which the **covalently** attached
nonprotein group consists of a lipid or lipids"* — the bacterial-lipoprotein sense, not the plasma
particle. ApoA-I binds lipid through amphipathic helices and carries no covalent lipid. The mapping is
family-wide, not specific to this gene: **APOE, APOA2 and APOC3** all carry it from the same
InterPro2GO reference `GO_REF:0000002`. Kept as an over-annotation rather than removed because GO's
own usage diverges from the definition — UniProt has made an **IDA** row for APOE — so this is an
ontology/mapping question to raise upstream (`CHECK` to InterPro), not one to settle by deleting one
gene's row.

### `GO:0006656` phosphatidylcholine biosynthetic process (#98)

`REMOVE` stands. [PMID:4335615] is *"A protein cofactor of lecithin:cholesterol acyltransferase."* —
the enzyme's name gives the direction: lecithin is the acyl **donor**, and the reaction consumes PC to
give cholesteryl ester plus lysoPC. I considered `MODIFY` to `GO:0046470 phosphatidylcholine metabolic
process` as a lateral correction and rejected it: the review already ACCEPTs `GO:0060228`
phosphatidylcholine-sterol O-acyltransferase activator activity (a core function) and `GO:0034375`
high-density lipoprotein particle remodeling, so the broad metabolic term would add nothing.

### Outcome

50 `KEEP_AS_NON_CORE` (+2), 37 `REMOVE` (+3), 17 `MARK` (−5), with 17 source defects where these rows
previously carried almost no supporting text. `just validate` goes from 3 warnings to 2 (the UV
baseline): the `missing_tree_evidence` warning on #137 clears because the row is now kept. 219 quotes
verify.
