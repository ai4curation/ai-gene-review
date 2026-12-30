# GH2 (growth hormone variant / placental growth hormone, hGH-V; UniProt P01242)

## Inputs consulted

- `GH2-goa.tsv`: 32 rows, none experimental. 8 IBA (GO_REF:0000033), 6 IEA
  (InterPro2GO, ARBA, combined-IEA), 18 TAS (17 Reactome events, 1 PINC row on
  PMID:8943276).
- `GH2-uniprot.txt`: FUNCTION/SUBUNIT/SUBCELLULAR LOCATION comments carry no evidence
  tags. The only ECO:0000269 tag on the entry is the signal peptide, from N-terminal
  sequencing of placental GH (PubMed:2196278).
- `GH2-deep-research-affinage.md` (6 PMIDs; audit below).
- Europe PMC searches on "growth hormone variant", "placental growth hormone", "hGH-V"
  crossed with receptor/binding/STAT5/lactogenic/trophoblast/insulin/IGF/glucose/deletion;
  QuickGO by reference (PMID:8943276) and by term (GO:0060397, GO:1901165); OLS for ids.
- Unreachable here: PANTHER (so no `GH2-phylo.yaml`) and reactome.org. Cached
  `reactome/R-HSA-*.md` summaries exist for 14 of the 16 cited events; ~~read, not quoted~~
  [Superseded: see "Independent review fixes" — the 14 cached summaries are now quoted on the
  rows they bear on and their titles are filled in; only R-HSA-1362485 and R-HSA-982765, which
  have no cached file, remain unread].

## What the gene product is

GH2 sits in the GH/CSH cluster on chromosome 17q23 (GH1, CSHL1, CSH1, GH2, CSH2) and
differs from pituitary GH1 at 13 residues. It is made by the syncytiotrophoblast and
secreted into the maternal circulation, where from mid-gestation it replaces pituitary GH,
which becomes undetectable [source: PMID:3372680 "serum GH levels progressively declined to undetectable levels during the second half of pregnancy"]. Secretion is tonic rather than
pulsatile [source: PMID:2775694 "The 'normal' episodic peak activity of GH in non-pregnant and first trimester pregnant women was dramatically changed into a continuous very stable secretion during late pregnancy."] and the hormone is not detectable in cord serum
[source: PMID:3372680 "cord serum contained high GH levels, but no PGH"], so the gene product acts
on the maternal compartment and locally at the maternal-fetal interface, not on the fetus
directly. Two size forms exist, differing by N-glycosylation [source: PMID:2196278 "the 25K form is shown to be glycosylated, while the 22K form is not"]; UniProt lists four splice isoforms,
including the exon-3 acceptor-site 20 kDa form (isoform 3, VSP_043206) and the
intron-D-retaining GH-V2 (isoform 2).

Identity of placental GH with the GH-V gene product was settled by protein sequencing
[source: PMID:2196278 "Here we provide final evidence that this is indeed the case by sequence analysis of both the 22K and 25K forms."], which is also the only ECO:0000269 evidence on
the UniProt entry (the signal peptide).

Cellular source: immunocytochemistry with an antibody that discriminates placental from
pituitary GH stains the syncytiotrophoblast [source: PMID:2477389 "the syncytiotrophoblast of the placental villi were stained with Mab 5B4"], [source: PMID:2477389 "The results demonstrate that pituitary hGH and placental hGH are expressed uniquely in the pituitary and fetal placenta, respectively."], and both in situ hybridisation studies agree
[source: PMID:2723069 "directly sublocalize hGH-V gene expression to the syncytiotrophoblastic epithelium of the term placenta by in situ cDNA-mRNA histohybridization"],
[source: PMID:8319824 "The hGH-V gene appears expressed in the placental syncytiotrophoblast."].

## Molecular function

**GH receptor binding and agonism (core).** Purified placental GH binds the hepatic GH
receptor [source: PMID:3372680 "Pure PGH, obtained in small quantities by preparative electrophoresis, was found to bind to hepatic GH receptor with an apparent high potency compared to that of pituitary GH"]. Competition binding against both receptor classes
[source: PMID:2335510 "hGH-V was found to displace 125I-ovine prolactin bound to rat liver microsomes (lactogen binding) and to displace 125I-hGH bound to rabbit liver microsomes (somatogen binding)."] shows the hormone is selective for the somatogen (GH) receptor
[source: PMID:2335510 "suggesting significantly greater selectivity by hGH-V in binding to the somatogen receptor"]. Recombinant hormone forms the same 1:2 complex with the human GHR
ectodomain as hGH-N [source: PMID:17010651 "All three purified hGH molecules formed a 1:2 complex with hGH receptor extracellular domain (hGHR-ECD), similar to hGH-N 22K."]. All of this is
receptor binding by the human hormone; note the binding competitions use rabbit and rat
liver membranes, and the stoichiometry work uses the recombinant human ectodomain.

**Receptor-ligand activity and JAK-STAT.** The hormone activates STAT5b in three GHR-bearing
cell systems [source: PMID:12213191 "GH-V activates the STAT5b transcription factor in the IM-9 human lymphocyte and 3T3-F442A preadipocyte cell lines, and in primary porcine smooth muscle cells, which all homologously express GH receptors."], and the response is abolished
by a GH-receptor antagonist [source: PMID:12213191 "Like hGH, signaling by GH-V is inhibited by the GH antagonist (G120K)."]. In primary human extravillous cytotrophoblast, which makes and
responds to the hormone [source: PMID:15718272 "EVCT isolated from first-trimester chorionic villi and cultured on Matrigel secreted hPGH and expressed human GH receptor (hGHR)"], treatment
activates the same cascade [source: PMID:15718272 "the Janus kinase-2/signal transducer and activator of transcription factor-5 signaling pathway was activated in EVCT by hPGH treatment"]. That is the one fully human ligand/receptor/pathway experiment on this gene
product.

**Lactogenic (PRLR) activity: contested, and negative in the homologous assay.** Early work
reported lactogen-receptor binding and Nb2 mitogenesis
[source: PMID:2298178 "Conditioned medium from GC[hGH-V] cells permitted growth of lactogen-dependent Nb2 lymphoma cells in culture."], but quantitatively the lactogenic arm
is weak [source: PMID:1999151 "While the average increase in rat body weight in response to a fixed concentration of hormone was comparable using either hGH-V or hGH-N, the mitotic response of the lactogen-inducible Nb2 cells was significantly less for hGH-V."],
[source: PMID:7749349 "The two variants exert a similar somatogenic effect on rabbit and rat cells, but differ as regards their lactogenic activity in the rat."], and at the human prolactin
receptor it is absent [source: PMID:17010651 "in a homologous lactogenic assay using Baf/3 LP cells stably transfected with hPRLR, the activity of both placental hGHs was nil"],
[source: PMID:19509186 "20-kDa hGH-V had reduced lactogenic (prolactin receptor mediated) activity characteristic of hGH-N as tested in vitro compared with the 20-kDa hGH-N and 22-kDa hGH-N variants"], [source: PMID:40524488 "has previously been shown to promote growth but lacks the diabetogenic and lactogenic activities of human GH"]. This matters for the Reactome TAS
rows: seven of them are prolactin-receptor events.

## Biological process

**Maternal IGF-I.** Across normal and pathological pregnancies, maternal IGF-I tracks
placental GH and not placental lactogen [source: PMID:2360624 "individual IGF-I values exhibited a highly significant positive correlation with placental GH"], [source: PMID:2360624 "no evidence of correlation was found between IGF-I and hPL at any period"], [source: PMID:8238332 "Regardless of pathology and gestational age, IGF-I values correlated with corresponding placental GH but not with hPL values."], and low hormone goes with low IGF-I [source: PMID:8238332 "In women with a fetoplacental unit disorder, low placental GH levels resulted in low IGF-I and in a secondary pituitary GH increase"]. This is correlative human physiology, not perturbation,
so it supports the GH-receptor signalling and hormone-activity claims rather than licensing
a separate IGF-production process row.

**Metabolic actions.** On rat adipose tissue the hormone is indistinguishable from pituitary
GH [source: PMID:1915067 "The three preparations were quite similar in their ability to bind specifically to intact fat cells and were virtually indistinguishable in their ability to increase glucose oxidation (an insulin-like response), induce refractoriness to insulin-like stimulation, and induce lipolysis in the presence of glucocorticoid."],
[source: PMID:1915067 "We conclude that placentally expressed hGH-V has a spectrum of metabolic activity comparable to pituitary hGH-N"]. In vivo (rodent) it reduces fat mass
[source: PMID:19509186 "Both 22-kDa hGH-N and 20-kDa hGH-V significantly reduced total body fat mass compared with control animals"] and in transgenic mice it produces insulin resistance
[source: PMID:14633976 "We recently demonstrated that human placental GH (hPGH) can trigger severe insulin resistance in transgenic (TG) mice."], [source: PMID:14633976 "Insulin-stimulated GLUT-4 translocation to the plasma membrane (PM) was reduced in the TG compared with wild-type (WT) mice"]. Human-side corroboration is indirect: trophoblast ER stress raises GH2 secretion and
tracks gestational insulin resistance [source: PMID:38760159 "ANGPTL4 overexpression in trophoblast cells resulted in endoplasmic reticulum (ER) stress, which stimulated the expression and secretion of growth hormone-variant (GH2) but not human placental lactogen."]. All of these
readouts are effects in the responding tissue, which does the work; the gene product's own
contribution is the ligand step, so they argue for the hormone/receptor rows rather than for
new metabolic process rows on GH2.

**Trophoblast invasion.** The one process the gene product itself drives in a human system:
[source: PMID:15718272 "hPGH stimulated EVCT invasiveness, and this effect was inhibited by a Janus kinase-2 inhibitor."] in an autocrine/paracrine setting where the same cells make the hormone
and carry GHR. GO has `GO:1901165` positive regulation of trophoblast cell migration, whose
human annotations (ACVR1B, AGO2, APELA, C1QBP, SMURF2, SYDE1, VEGFA by IDA/IMP) include
secreted ligands such as APELA and VEGFA, so a secreted hormone in this role is conventional
— the comparator check returns positives, i.e. the query works. Invasion is not migration,
however, and the readout is a Matrigel invasion assay on primary cells; the honest term is
the regulation-of-migration one, proposed here as a `NEW` IDA row rather than a cell
migration term.

**Fetal growth.** Maternal hormone concentration tracks fetal growth rate and birth weight
[source: PMID:14715876 "The change in placental GH during 24.5-37.5 wk gestation was positively associated with fetal growth rate (P = 0.027) and birth weight (P = 0.027)."],
[source: PMID:14715876 "Placental GH levels were detectable in all samples from as early as 5 wk gestation"], and a GH2 coding variant associates with adult height
[source: PMID:24035309 "This is the first study demonstrating a link between a placental gene variant and programming of growth potential in adulthood."]. The deletion case the Affinage record
leans on removes GH2 together with CSH1 and CSH2 [source: PMID:9490304 "We report a pregnancy with complete lack of HPL and the placental variant of the human growth hormone HGH-V."],
[source: PMID:9490304 "The pregnancy resulted in a severely growth-retarded but otherwise normal male baby."] — a single contiguous three-gene deletion in one pregnancy, so it cannot
attribute the growth restriction to GH2, and other hPL-deficient pregnancies with normal
outcomes are on record (PMID:6494092, PMID:484621). No `NEW` growth process row is proposed
from this.

**Nutrient levels.** Placental GH is not glucose-suppressible in vivo
[source: PMID:12063638 "No suppression of PGH was noted at one, two or three hours after a 75 g oral glucose load."], which is the opposite of what the IBA `response to nutrient levels` row
(seeded by pituitary GH orthologs) would predict for the placental paralog. In vitro
glucose does modulate hGH-V transcription in choriocarcinoma cells (PMID:20005926), but that
is regulation of the gene, not an activity of the protein, and would be an IEP-style
inference in any case.

## Reading of the existing annotations

- **IBA rows (8).** PANTHER is unreachable, so no `GH2-phylo.yaml` could be generated; every
  IBA judgement below argues from biology and is flagged as such (the expected
  `missing_tree_evidence` warning on the overruled rows). GH2 is the recent, primate-specific
  paralog of GH1 within PTHR11417; functions placed at a node above the GH1/GH2 duplication
  transfer soundly for the receptor-facing rows (GH receptor binding, hormone activity,
  extracellular region, GH receptor signalling, JAK-STAT) because the human hormone has been
  shown to do exactly these things. The rows that do not transfer are the ones describing
  pituitary-GH organismal physiology: `animal organ development` and `response to nutrient
  levels`.
- **InterPro2GO IEA rows (2).** Somatotropin signatures mapped to hormone activity and GH
  receptor binding: both right, and both independently supported by the human hormone's own
  measurements. Per the maintainer ruling an InterPro row cannot be MODIFYed to a deeper
  term, so the human evidence is cited on the row and the row is accepted. [Superseded wording:
  the ruling does not bar MODIFY on InterPro rows; see Review bot fixes (PR 8534).]
- **ARBA rows (3): cytoplasm, endomembrane system, vesicle.** This is a secreted,
  signal-peptide protein (`FT SIGNAL 1..26`, `CC SUBCELLULAR LOCATION: Secreted.`). Cytoplasm
  is the classic default localisation prediction for a protein that is in fact secreted
  (projects/CYTOPLASM.md rule 6 names exactly this case), and is wrong here rather than
  merely general: the nascent chain is co-translationally translocated and never free in the
  cytosol. Endomembrane system and vesicle describe the secretory route, which every secreted
  protein transits; transit is not residence. All three are over-annotations from machine
  rules, with ARBA cited as their own source; they are marked over-annotated, not removed,
  except cytoplasm, for which the secreted topology is a positive argument against the claim.
- **Reactome TAS rows (18).** 11 extracellular-region rows plus 1 endosome-lumen row come from
  prolactin-receptor events, and 5 extracellular-region rows from growth-hormone-receptor
  events ~~(the SH2B/JAK2 event R-HSA-1675473 was counted on the GHR side)~~ [Superseded: the
  cached summary of R-HSA-1675473 frames that event as prolactin-receptor signalling, so it is
  counted on the PRLR side; see "Independent review fixes"]. The GHR-side rows are right. The
  PRLR-side rows rest on Reactome's
  "prolactin receptor ligands" set, which includes GH; for GH2 specifically the homologous
  human assay gives nil PRLR activity (PMID:17010651), so the extracellular location is still
  true (kept, as the location claim does not depend on which receptor) while the
  `endosome lumen` row — which places the gene product inside an internalised PRLR complex —
  is not supportable and is marked over-annotated, with a CHECK-level source defect.
- **PINC TAS row on PMID:8943276.** The cited paper is the crystal structure of the G120R
  antagonist mutant of *pituitary* hGH with its receptor [source: PMID:8943276 "Human growth hormone binds two receptor molecules and thereby induces signal transduction through receptor dimerization."]. It never mentions hGH-V; QuickGO by reference shows the paper's other rows
  are all on GH1 and GHR (GO:0005131 IPI, GO:0070186, GO:0070195, GO:0004903), i.e. the
  intended subject is GH1. The term (hormone activity) is nonetheless true of GH2, so the row
  is kept and the citation is flagged as a `WRONG_REFERENCE` query at PROBABLE confidence
  (the reference's own `correctness` was ~~`WRONG_IDENTIFIER`~~ [Superseded: now `MISCITED`; see
  "Independent review fixes"]):
  the full text was not read, and a 1996 structure paper could in principle mention the
  variant, so this is a CHECK, not a REPOINT. This is the TAS row the brief warned about —
  it does describe GH1, not GH2.

## Audit of the Affinage record

Accurate on the narrative: placental expression, GHR/JAK-STAT with G120K inhibition, the
20 kDa isoform's retained antilipogenic and reduced diabetogenic/lactogenic activity, the
testis splice variants, and the absence of GH2 from lymphocytes. Problems found:

1. Its GO grounding gives `GO:0060089` molecular transducer activity, which by definition
   covers the signal-*receiving* side; GH2 is the diffusible agonist. `GO:0048018` receptor
   ligand activity is right in direction but shallower than the evidence allows: the gene
   already carries `GO:0005179` hormone activity and `GO:0005131` growth hormone receptor
   binding, which is where the human measurements land. None of its grounding was imported.
2. The deletion claim is overstated. It says hGH-V "is required for normal fetal growth"
   on the strength of PMID:9490304, where GH2 is deleted together with CSH1 and CSH2 in a
   single pregnancy; the design cannot separate the three genes, and there are hPL-deficient
   pregnancies with normal outcomes. Recorded as a source defect (SPECULATION_AS_ASSERTION,
   CHECK).
3. The dated-findings years spot-check correctly (PMID:2460050 1988, PMID:9490304 1998,
   PMID:9820620 1998, PMID:10526257 1999, PMID:12213191 2002, PMID:19509186 2009), so the
   year-column problem seen in an earlier batch does not recur here. Its PMID:12213191 row
   does not state that two of the three cell systems in that study are non-human
   (3T3-F442A mouse preadipocytes, primary porcine smooth muscle), which matters for how
   much human weight the STAT5b result carries.
4. Recall gaps. It cites none of the papers that establish what the protein does: the
   receptor-binding profile (PMID:2335510), the somatogen/lactogen bioactivity comparison
   (PMID:1999151, PMID:7749349), the homologous human PRLR result (PMID:17010651), the human
   trophoblast invasion work (PMID:15718272), the maternal IGF-I series (PMID:2360624,
   PMID:8238332) or the pregnancy physiology (PMID:3372680, PMID:2775694). All were used here.

## Open questions

- Should GH2 carry `GO:0060397` growth hormone receptor signaling pathway via JAK-STAT rather
  than only the parent `GO:0060396`? GH1 carries the child by IDA, and the GH-V STAT5b data
  (PMID:12213191) plus the human trophoblast JAK2/STAT5 data (PMID:15718272) are the same
  kind of evidence. The brief's batch policy forbids a duplicate `NEW` row for a term already
  in GOA, but `GO:0060397` is *not* in GOA for P01242, so it is proposed as a NEW IDA row.
- Is any annotation warranted for the 20 kDa isoform specifically? Its pharmacology differs
  (reduced diabetogenic and lactogenic activity, retained antilipogenic activity), but the
  assays are rodent in vivo and heterologous in vitro, and UniProt isoform 3 is the matching
  accession only by inference from the 45-bp exon-3 deletion.
- Does the hormone have a physiological PRLR role at all? Heterologous assays say weakly yes,
  the human homologous assay says no. The Reactome PRLR rows for P01242 turn on this.

## Independent review fixes

An independent reviewer read this file and `GH2-ai-review.yaml` after the first pass. Their
points and what was done. Where this section and anything above it disagree, this section wins;
the superseded lines above are struck through and marked.

1. **Reactome cache (batch-wide fix).** The first pass read the cached `reactome/R-HSA-*.md`
   summaries but quoted none of them, and 14 `reference_review` entries said the event "was not
   read", which contradicted the `R-HSA-976991` row, where the summary was plainly used. Fixed:
   14 of the 16 cited events have a cached file, and each of those rows now quotes the part of
   its summary that bears on the row, with the quote verbatim from the cached file. The two
   reference titles that read `TODO: Fetch title` for cached events were not among them — both
   `TODO`s belong to the two events with **no** cached file (`R-HSA-1362485`, `R-HSA-982765`),
   so they stay, and the unreachability caveat is kept for those two alone. The 14
   `reference_review` notes now say what the cache gave and what it did not (it gives the event
   prose, not Reactome's participant list, so which accessions the ligand sets resolve to is
   still unread). Reading the cache also changed one judgement: `R-HSA-1675473` "SH2B binds
   JAK2" closes "The relevance of this for PRLR signalling has yet to be demonstrated", so it
   is a prolactin-receptor event, not a growth-hormone-receptor one as the first pass assumed.
   That row's reason, summary, cited evidence and reference note were rewritten accordingly.
2. **The two `WRONG_GENE_PRODUCT` CHECK defects that said the participant list could not be
   read** (`GO:0005576` from `R-HSA-976991`, `GO:0031904` endosome lumen from `R-HSA-1170539`).
   Both events are cached, so the claim was wrong as written. Both defects now quote
   `reactome/R-HSA-976991.md` — the ligands are "prolactin, placental lactogen (PL) and growth
   hormone (GH)", "In non primates, GH is not able to bind the PRLR", and "Human GH binding to
   the PRLR is zinc-dependent (Cunningham et al. 1990)" — which sharpens the query: the growth
   hormone the summary describes is the primate, zinc-dependent PRLR binder, i.e. pituitary GH
   (GH1), and the placental variant is nowhere distinguished from it. The request to Reactome is
   now specific: confirm whether the growth hormone entity in the prolactin receptor ligand set
   is meant to resolve to P01242 as well as P01241, and if so restrict it or record the
   species-matched negative result. What the cache cannot show (the accessions behind the set)
   is what keeps both at CHECK/PROBABLE. The endosome lumen row also quotes its own event
   summary, which names no ligand at all.
3. **Convention for the membership query.** The first pass left the query only on the endosome
   lumen row while seven other rows pointed at it. One convention is now used and stated: the
   membership query is filed on the extracellular region row from `R-HSA-976991`, the event
   where the set is defined, and a second time on the endosome lumen row, because there
   membership changes the location asserted. The other PRLR-derived extracellular region rows
   say in their `reason` that they point to the `R-HSA-976991` query rather than repeating it.
4. **`GO:0005179` hormone activity, PINC TAS on PMID:8943276.** The reference's
   `correctness` was `WRONG_IDENTIFIER`, which asserts as fact what the row's own defect calls
   PROBABLE, and which is the wrong member of the enum: the PMID resolves to the paper PINC
   meant to cite, a real 1996 structure of GH1 with its receptor. The doubt is about the gene it
   was annotated to, not the identifier. Changed to `MISCITED` ("Paper is correctly identified
   but does not actually support the claim it is cited for") and the note reworded to match the
   defect's PROBABLE confidence. The annotation row and its `WRONG_REFERENCE` CHECK defect are
   unchanged.
5. **`core_functions[0].directly_involved_in`** listed both `GO:0060397` (growth hormone
   receptor signaling pathway via JAK-STAT) and `GO:0046427`, which for a receptor agonist is
   the same claim from two angles. `GO:0046427` was dropped from the core-function block; its
   `existing_annotations` row stays `ACCEPT` and now says why it is not repeated there.

Not done: the two uncached Reactome events (`R-HSA-1362485`, `R-HSA-982765`) still have no
title and no quote. reactome.org is unreachable here, a web search returned nothing for either
stable id, and no other file in the repository carries them, so there is nothing verbatim to
quote. Their rows now state plainly that neither the title nor the branch (growth hormone vs
prolactin receptor) could be read, instead of inferring the branch from the stable-id range as
the first pass did.

Remaining warnings on validate: two `missing_tree_evidence` warnings (`GO:0031667`,
`GO:0048513`), unchanged and expected — PANTHER is unreachable, so no `GH2-phylo.yaml` exists
and both overruled IBA rows argue from the biology instead.

## Review bot fixes (PR 8534)

- **Wording of the maintainer ruling corrected** on the GO:0005131 growth hormone receptor
  binding IEA (InterPro2GO) row. The ruling does not say an InterPro2GO row can never be
  MODIFYed; it says a MODIFY needs a deeper term and this row's own evidence for it. For this row
  neither holds: GO:0005131 has no descendants in GO (OLS, 2026-12-16), and the somatotropin
  family signature (IPR034975) identifies the receptor-binding hormone family, which is what the
  term already says. Action unchanged (ACCEPT). The same overstatement ("refining a machine-rule
  row is not available") on the endomembrane system ARBA row was reworded the same way; its action
  (MARK_AS_OVER_ANNOTATED) is unchanged. The hormone activity IEA row's wording ("its evidence
  stops at the family-level term") was already accurate and was left.
- **Reactome titles:** R-HSA-1362485 and R-HSA-982765 have no `reactome/` cache entry and no other
  review gives a title, so they stay TODO.
