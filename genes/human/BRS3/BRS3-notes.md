# BRS3 (P32247) — research notes

Human bombesin receptor subtype-3, UniProtKB:P32247, 399 aa, 44411 Da (read off the
`SQ` line of `BRS3-uniprot.txt`, entry version 196, 04-NOV-2026). X-linked
(`PE 1: Evidence at protein level`). Seven predicted transmembrane helices, an
extracellular N-terminus (1..41) and a cytoplasmic tail (334..399), a
Cys120–Cys203 disulfide, N-glycosylation at Asn10 and Asn18 and S-palmitoylation
at Cys347. All residue identities below were checked against the entry's own
sequence, not copied from an abstract.

## What the GOA file contains

`BRS3-goa.tsv` has 17 annotation rows over 12 distinct GO terms, and **not one
experimental evidence code**. By code: 3 IBA, 8 IEA, 1 NAS, 5 TAS. By reference:
6 rows from InterPro2GO (`GO_REF:0000002`), 3 from PAINT (`GO_REF:0000033`), 1
from the UniProt subcellular-location mapping (`GO_REF:0000044`), 1 from the GOC
term-to-term inference (`GO_REF:0000108`), 1 TAS from PMID:8383682 and 5 rows
(1 NAS + 4 TAS) from PMID:9367152. Rows per term: GO:0005886 ×3, GO:0016020 ×2,
GO:0007186 ×2, GO:0004946 ×2, and one row each for the remaining eight terms
(3+2+2+2+8 = 17). No two rows are byte-identical, so there is no duplicate
assertion to collapse.

There are **no Reactome rows on this gene** in GOA, so no `reactome/R-*.md` entry
had to be judged against a row. UniProt cross-references two Reactome pathways
(R-HSA-375276 Peptide ligand-binding receptors, R-HSA-416476 G alpha (q)
signalling events); only `reactome/R-HSA-416476.md` is in the local cache and it
is a generic Gq summary that does not name BRS3. Neither is cited in the review.

The mouse orthologue is in the same state: QuickGO returns **12 rows for
UniProtKB:O54798 (mouse Brs3), all IEA/IBA/ISO and none experimental**, despite
thirty years of mouse knockout and chemogenetic work. That is a curation gap, not
a knowledge gap.

## The central fact: placental BRS3 is a genuine orphan

The gene is named for a family whose ligand it does not bind.

- PMID:9367152 (Ohki-Hamazaki 1997, *Nature*; the mouse `Brs3` knockout) says it
  plainly: "determination of its function has been difficult as a result of its
  low affinity for bombesin and its lack of an identified natural ligand".
- PMID:9593699 (Ryan 1998, *JBC*; human BRS-3 in transfected BALB 3T3 and
  NCI-H1299 cells): "None of nine naturally occurring Bn peptides or three
  synthetic Bn analogues reported to activate hBRS-3 did so with high affinity."
- PMID:9765358 (Ryan 1998, *JPET*; **native** hBRS-3 in the human lung cancer
  lines NCI-N417 and NCI-H720): "No naturally occurring Bn-related peptides bound
  or activated the hBRS-3 with high affinity."
- PMID:30840614 (Tang 2019, *PLoS Biol*; full text cached) measured it
  directly: GRP binds non-placental BRS3 with IC50 0.14–0.17 nM but "no binding
  was detected in placental mammals (hBRS3, mBRS3, and aBRS3)", and "The BRS3s in
  placental mammals have apparently lost this activity because of their inability
  to bind those ligands (Ki > 1,000 nM)."

So the two GOA rows for GO:0004946 bombesin receptor activity and the one row for
GO:0031989 bombesin receptor signaling pathway assert, for the human protein,
exactly what four independent studies say is false. Both terms are defined on
bombesin itself ("Combining with bombesin to initiate a change in cell activity";
"A G protein-coupled receptor signaling pathway initiated by a bombesin binding
to its receptor", QuickGO, verbatim). All three rows are removed in the review.

The GO:0004946 TAS row traces to PMID:8383682 (Fathi 1993), whose abstract does
assert "Expression of BRS-3 cDNA in Xenopus oocytes encodes a functional receptor
that is specifically activated by BN-like peptides." The TAS is therefore a
faithful author statement; the statement has simply been superseded. That is why
the review removes the row and files a `WRONG_TERM`/`DELETE_ROW` defect against
PINC rather than a wrong-reference claim.

The two IEA rows come from **InterPro IPR001560 "Bombesin receptor type 3"**,
which the live InterPro API gives as a 434-protein family mapped to GO:0004946,
GO:0031989 and GO:0016020. The signature is BRS3-specific, so the mapping hands
the family's ligand to the one member that lost it. It is not simply wrong: the
non-placental orthologues in the same signature do bind the peptides
(PMID:28500250 chicken and spotted gar BRS3 "could be potently activated by GRP
and NMB"; PMID:30840614 above), and the amphibian SF6 member BB4 is a
high-affinity [Phe13]-bombesin receptor. InterPro2GO mappings are meant to hold
for every member, so the ask is to repoint to GO:0004930 / GO:0007186 or to
taxon-restrict; two defects are filed against INTERPRO accordingly.
IPR001556 "Bombesin receptor-like" (2919 proteins → GO:0008528, GO:0007186,
GO:0016020) and IPR000276 "G protein-coupled receptor, rhodopsin-like"
(527769 proteins → GO:0004930, GO:0007186, GO:0016020) are correct as mapped.

## What the human receptor demonstrably does

**Ligand-independent G protein coupling.** PMID:20065020 (Gbahou 2010): "The BB3
receptor was found to signal with 12% ligand-independent activity". PMID:30840614
(Results, full text) confirmed by GTPγ35S incorporation "that placental
mammalian BRS3 coupled with Gs, Gq, and G12 and that nonplacental BRS3 coupled
with Gq", and the Gq-selective inhibitor YM 254890 "confirmed the constitutive
activity of BRS3 receptors in three placental mammals (hBRS3, mBRS3, and aBRS3)
via Gq signaling". PMID:41132856 (2025 cryo-EM, full text) solved the human
BRS3–Gq complex "in both unliganded and active states" and reports that "The
pre-activated conformation of the unliganded hBRS3–Gq complex provides a
structural basis for the constitutive Gq signaling activity observed in placental
mammals" (PDB 9K07, 9LWP, 9M0J; the entry also lists 8Y51, 8Y52 and 8Y53, which
this paper does not claim and which were not traced here).

This is the reason GO:0004930 stays. `projects/GPCR.md` (the recurring-questions
list) states the rule for exactly this case: for orphan receptors, keep
GO:0004930 only with evidence of G protein coupling, and constitutive-activity
evidence counts. BRS3 has both constitutive-activity evidence and a structure of
the receptor–Gq complex.

**Phospholipase C, inositol phosphates and cytosolic calcium.** In
hBRS-3-transfected cells the high-affinity synthetic agonist
[D-Phe6,beta-Ala11,Phe13,Nle14]Bn-(6-14) "stimulated a 4-9-fold increase in
[3H]inositol phosphate formation in both cell lines under conditions where it
caused no stimulation in untransfected cells" and "a 2-3-fold increase in
[Ca2+]i" (PMID:9593699). In cells carrying the **native** receptor the same
agonist gave "a concentration-dependent release of [3H]inositol phosphate
(EC50 = 25 nM) and intracellular calcium (EC50 = 14 nM); the increases in
intracellular calcium were primarily from intracellular stores" (PMID:9765358).
Neither paper found any coupling to adenylate cyclase.

**No endogenous peptide, but synthetic peptide agonists work.** This is the
distinction the review draws between GO:0008528 (kept as non-core: the receptor
does combine with a peptide and signal through a G protein, but the only peptides
that do it are synthetic bombesin(6-14) analogues) and GO:0004946 (removed: the
peptide the term names is not bound).

**Binding pocket.** The agonist epitope sits at the interface of TM-III, TM-VI
and TM-VII, with Leu123, Tyr291 and Arg316 essential (PMID:20065020); antagonist
selectivity is set by His107 in EC1 and Arg127 in TM3 (PMID:27346274). Each of
those residues was checked against the entry's sequence: L123, Y291, R316, H107
and R127 are all as reported, and they fall in the predicted TM3 (122..143), TM6
(273..293), TM7 (314..333) and the extracellular loop at 104..121.

**A paper-internal inconsistency worth recording.** PMID:30840614's abstract
gives the three placental substitutions as "Q127R, P205S, and R294H" while its
own Introduction gives them as "R127Q, S205P, and H294R". The human sequence has
Arg127, Ser205 and His294, so the abstract's direction (ancestral → placental) is
the correct one and the Introduction is reversed. PMID:27346274 independently
corroborates Arg127 in the human receptor: the R127Q mutant loses 400-fold in
Bantag-1 affinity. Recorded in that reference's `reference_review`, not as a
source defect, since it is a manuscript error and not a database record.

## Physiology: real, and almost entirely rodent

Three TAS rows (GO:0006006 glucose metabolic process, GO:0008217 regulation of
blood pressure, GO:0008343 adult feeding behavior) rest on PMID:9367152, which is
a **mouse** knockout study: "Mice lacking functional BRS-3 developed a mild
obesity, associated with hypertension and impairment of glucose metabolism" and
"They also exhibited reduced metabolic rate, increased feeding efficiency and
subsequent hyperphagia." Nothing in it is a human experiment. The later circuit
work is also mouse: photostimulation of dorsomedial-hypothalamic Brs3 neurons
"increased heart rate (HR) by 109 ± 15 bpm (p = 0.006), mean arterial blood
pressure (MAP) by 10.2 ± 3.4 mmHg (p = 0.047)", and inhibition of
paraventricular Brs3 neurons "increased food intake by 69 ± 16%"
(PMID:30349101); receptor expression in glutamatergic neurons is necessary and
sufficient for the metabolic phenotype ("Brs3 deletion in Vglut2-Cre neurons
caused the null phenotype", PMID:29107299).

The blood-pressure and feeding rows are kept as non-core with the species stated
in the reason. The glucose row is marked over-annotated: GO:0006006 is "The
chemical reactions and pathways involving glucose" (QuickGO, verbatim), and a
cell-surface receptor catalyses none of them. The knockout establishes that the
receptor is **required for** normal glucose handling, which under CLAUDE.md's
participation test is necessity, not participation. A `WRONG_TERM`/`CHECK` defect
asks PINC to consider GO:0010906 regulation of glucose metabolic process (live,
35 human annotations at the exact term) instead.

## Human evidence that GOA does not carry at all

- **Cytosolic calcium.** The agonist-evoked calcium rise above, in cells
  expressing the native human receptor. Added as a NEW IDA row for GO:0007204
  positive regulation of cytosolic calcium ion concentration. Comparator check
  (QuickGO by term id, which returns positives: 213 human annotations at the
  exact term, 269 including descendants) shows this is the ordinary term for
  Gq-coupled GPCRs — AGTR1, CCKBR and CALCR all carry it by IDA — and this
  repository already has it as a `core_function` for LPAR1 and LPAR2.
- **Insulin secretion.** PMID:21878513: "BRS-3 agonists also increased GSIS in
  human islets"; the effect is phospholipase C dependent ("completely blocked by
  U73122"), lost in knockout islets ("Bag-1 also enhanced GSIS in islets isolated
  from wild-type, but not Brs3 knockout mice", mouse) and reduced by siRNA or the
  antagonist Bantag-1 in 832/3 cells (rat insulinoma). Added as a NEW IDA row for
  GO:0032024 positive regulation of insulin secretion (93 human annotations at
  the exact term, 144 including descendants), which is what the same-role islet
  GPCRs FFAR1 and GIPR carry. The narrower GO:0035774 was considered and rejected:
  its 51-annotation human cohort is beta-cell exocytotic and metabolic machinery
  with no receptor in it.

Neither NEW term is an is_a/part_of ancestor or descendant of any of the 12 terms
already on the gene; every pair was checked in QuickGO
(`ontology/go/terms/<id>/ancestors?relations=is_a,part_of`), in both directions.

## Things deliberately not added

- **GO:0007200 phospholipase C-activating G protein-coupled receptor signaling
  pathway.** This is the term the evidence most directly supports and the term
  both paralogues carry (GRPR by ISS `GO_REF:0000024`, NMBR by TAS PMID:7838118,
  from QuickGO). It is nevertheless **not** proposed here, because it is an is_a
  descendant of GO:0007186, which this gene already carries and which the review
  accepts, and CLAUDE.md rejects a NEW term that is an ancestor or descendant of
  one the gene already carries. Raised in `suggested_questions` instead.
- **GO:0045725 positive regulation of glycogen biosynthetic process.**
  PMID:24220502 shows, in primary myocytes from normal, obese and type 2 diabetic
  subjects, that the agonist "produced a dose-response stimulation of glycogen
  synthase a activity and glycogen synthesis". The comparator check argues
  against the row rather than for it: all 19 human annotations at the exact term
  are insulin/IGF-axis components (AKT1, AKT2, INSR, IRS1, IRS2, GCK, PPP1
  subunits) and hormones (INS, IGF1, PTH), with no GPCR among them. Treated as a
  convention rather than a gap, per CLAUDE.md; recorded here and in
  `suggested_questions`.
- **GO:0001659 temperature homeostasis.** Thermoregulation is the best-documented
  Brs3 phenotype, but every experiment is rodent and mouse Brs3 carries no such
  annotation to transfer from (12 rows, listed above). Raised as a question
  rather than asserted by ISS on a human entry.
- **GO:0046326 positive regulation of D-glucose import across plasma membrane.** The
  Affinage record attributes glucose-transport and GLUT-4-translocation data to
  PMID:24220502, which would support this term, but the cached entry for that paper is
  abstract-only and its abstract contains neither claim, so there is nothing here to
  cite. Raised as a question.
- **GO:0005515 protein binding.** Not in GOA, and not proposed. UniProt records
  "Interacts with C6orf89. {ECO:0000269|PubMed:21857995}"; the cited paper's
  full text supports it only as "By use of bacterial two-hybrid technology, we
  found a new protein interaction with BRS-3", with the characterisation work
  done on the partner. Bare protein binding is uninformative in any case.

## PANTHER / PAINT

`just phylo` could not be run (data.pantherdb.org is blocked here), so there is
no `BRS3-phylo.yaml` and no node summary to quote from one. The repository's own
family review and PAINT export cover the same ground, and all three of this
gene's IBA rows are addressed there:

- `interpro/panther/PTHR45695/PTHR45695-paint.tsv` carries the three IBD rows.
  Compared item by item with the GOA `WITH/FROM` columns, the seed lists are
  identical apart from GOA additionally listing the node id itself, and the
  extract's dates match the GOA `DATE` column exactly in all three cases
  (GO:0005886 20260530, GO:0008188 20220118, GO:0007186 20210601), so the extract
  neither post-dates nor revises these rows.
- `PTHR45695-review.yaml` assesses all three nodes **SOUND**, and says of the
  neuropeptide-receptor assertion that "BRS3 is an orphan receptor, not one shown
  to have lost neuropeptide binding, and the amphibian SF6 member BB4 is a
  high-affinity [Phe13]-bombesin receptor, so the inherited term on mammalian
  BRS3 is an untested phylogenetic inference rather than a contradicted one."
  The review agrees and keeps GO:0008188 as non-core rather than removing it.

Note that PAINT also asserts GO:0004930 at PTN001203169 (snapshot 20200810) but
BRS3 carries no IBA row for it — consistent with GOA's redundancy filter, since
the gene's GO:0008188 IBA is a descendant of GO:0004930 (QuickGO ancestors of
GO:0008188 include GO:0008528 and GO:0004930).

## Affinage record

`BRS3-deep-research-affinage.md` is accurate on the central biology — it states
the orphan status, the loss of NMB/GRP affinity, the constitutive Gs/Gq/G12
signalling and the retained activation of non-placental orthologues — and its
dated findings match the abstracts that could be checked, including the 12%
constitutive activity and the TM-III/VI/VII epitope with Leu123, Tyr291 and
Arg316. Three defects were filed and none of its GO grounding was imported:

1. `molecular_activity` is grounded at GO:0060089 molecular transducer activity,
   a distant ancestor; the receptor's own activity term is GO:0004930, which the
   record's own narrative (Gq/Gs/G12 coupling, the BRS3–Gq cryo-EM structure)
   supports.
2. `partners` lists a bare "BRAP". Human **BRAP** is a different gene (NCBI Gene
   8315, "BRCA1 associated protein"); the BRS-3 interactor is C6orf89 (NCBI Gene
   221477), which carries "BRAP" only as an alias. Checked at NCBI Gene, as the
   batch-8 alias lesson requires. A machine reading the partner list would pick
   the wrong protein.
3. The 1993 finding is listed at High confidence as a receptor "specifically
   activated by bombesin-like peptides", with no note that later work on the
   human receptor found no naturally occurring bombesin-like peptide binds or
   activates it with high affinity — a claim the record's own narrative makes
   elsewhere.

One Affinage claim could **not** be verified and is not called a defect: its
PMID:24220502 row adds glucose-transport stimulation blocked by wortmannin and
PD98059, and GLUT-4 translocation to the plasma membrane. The cached entry for
that paper is abstract-only (`full_text_available: false`) and the abstract
contains none of it. It may well be in the full text, so it is recorded as
unverified rather than wrong, and nothing in the review rests on it.

## UniProt record

The feature table, topology and PTM block are sound and were used above. The
`CC FUNCTION` block, however, still opens with "Role in sperm cell division,
maturation, or function.", with no evidence code — a speculation carried over
from the 1993 cloning paper's observation that "BRS-3 mRNA expression in rat
tissues is limited to secondary spermatocytes in testis" (PMID:8383682). No
sperm function has been established in the thirty-three years since, the receptor's
documented physiology is energy homeostasis, thermoregulation and islet function,
and HPA calls the human expression "Tissue enriched (epididymis)". An
`OUTDATED_STATEMENT`/`CHECK` defect is filed against UniProtKB:P32247. The second
sentence of the block, on G protein coupling to a phosphatidylinositol-calcium
second messenger system, is correct and is kept.

## Open questions

Collected in the review's `suggested_questions`: whether this gene should carry
experimental rows at all (neither the human nor the mouse entry has one); how GO
should express a receptor whose established activity is ligand-independent, when
GO:0004930 is defined as "Combining with an extracellular signal"; whether
GO:0004946 and GO:0031989 should be retained for the non-placental orthologues
with the InterPro mapping taxon-restricted; and whether the PLC pathway, glycogen
and thermoregulation terms above should be curated despite the reasons given here
for not asserting them.
