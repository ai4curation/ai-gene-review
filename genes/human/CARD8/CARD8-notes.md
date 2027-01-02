# CARD8 (human, Q9Y2G2) — curation notes

Working journal for the GO annotation review of human CARD8 (TUCAN / CARDINAL / NDPP1 / DACAR).
54 GOA rows, all adjudicated. Sources read: `CARD8-uniprot.txt`, `CARD8-goa.tsv`,
`CARD8-phylo.yaml`, `CARD8-deep-research-claude-code.md`, and the cached publications listed at the
end. Sibling reviews consulted for house practice: `genes/human/NLRC4`, `genes/human/NAIP`,
`genes/human/PYCARD`, `genes/human/CASP1`, `genes/human/NOD2`, and
`projects/NLRP3_INFLAMMASOME.md`.

## Reconciling the "negative regulator" and "inflammasome sensor" literatures

CARD8 has two literatures that read as if they were about different proteins, and the review keeps
both because they are both experimental and because the mechanism discovered later explains why
they need not conflict. The older work (2001–2014) reports a restraining protein: CARDINAL
suppresses NF-κB activation driven by TRAIL receptors, RIP, RICK, Bcl10 and TRADD and
co-immunoprecipitates with IKKγ/NEMO [source: PMID:11551959 "Co-immunoprecipitation experiments revealed that CARDINAL interacts with the regulatory subunit of the IkappaB kinase (IKK) complex, IKKgamma (NEMO), providing a molecular basis for CARDINAL function."]; CARD-8 binds caspase-1 and reduces
caspase-1-dependent IL-1β generation in THP-1 cells [source: PMID:11821383 "We demonstrate that CARD-8 interacts physically with caspase-1 and negatively regulates caspase-1-dependent IL-1beta generation in the THP-1 monocytic cell line."]; and CARD8 binds wild-type but not CAPS-mutant NLRP3
and holds it inactive, with siRNA knockdown *raising* IL-1β from primary macrophages
[source: PMID:24517500 "Until specific stimuli activate NLRP3, CARD8 holds NLRP3, and is supposed to prevent activation by subtle stimuli."]. The newer work (2018–2021) reports the opposite sign:
CARD8 is the sensor subunit of its own inflammasome, and deleting it abolishes pyroptosis and IL-1β
release [source: PMID:33542150 "Deletion of CARD8 or CASP1, but not ASC or NLRP3, inhibited HIV-1 protease-mediated pyroptosis and IL-1β secretion"].

The reconciliation turns on the fact that CARD8 exists as **two functionally distinct species, and
the old papers could not tell them apart**. Autoproteolysis inside the FIIND [source: PMID:22087307 "Here, we report that CARD8 and NLRP1 undergo autoproteolytic cleavage at a conserved SF/S motif within the FIIND."] leaves CARD8-NT and CARD8-CT non-covalently associated; that associated form is
inactive and is what a cell contains at rest, and it is also what overexpression supplies in excess.
Free CARD8-CT, which appears only once the N-terminal fragment has been destroyed, is the activating
form, and on its own it is constitutively active [source: PMID:33053349 ", 2018), transfection of the C-terminal UPA-CARD region induced VbP-independent GSDMD cleavage and cell death."]. So the
restraining activities are properties of the intact protein — a CARD that is available to bind
caspase-1, CARD16, CARD18 and NLRP3 without polymerising, and a FIIND that engages IKKγ — while the
activating activity belongs to a fragment the old experiments never generated deliberately and could
not have assayed separately. This is a hypothesis, not a demonstrated switch: nobody has tested
whether non-cleavable S297A CARD8, which can never release CARD8-CT, still restrains NLRP3, and that
is the single experiment that would settle it (recorded in `suggested_experiments`).

Three further points keep the two literatures from being forced into one. First, they differ in
evidential weight, not only in sign: the NF-κB and caspase-9 arms rest on reporter assays and
co-immunoprecipitation under overexpression, whereas the inflammasome arm rests on CRISPR knockouts
in primary human T cells and macrophages, reconstitution from defined components, and two cryo-EM
structures. That is why the review keeps the former as `KEEP_AS_NON_CORE` and the latter as core,
rather than removing either. Second, the directions are not actually contradictory in the cell:
restraining *another* sensor's inflammasome (NLRP3) and activating *its own* are different claims
about different complexes, and CARD8's own pathway does not need NLRP3 at all. Third, isoform
identity matters and is under-reported — much of the older work, including the 2014 NLRP3 study,
used T48 (isoform 1), which self-cleaves less efficiently than the displayed T60 (isoform 5), so the
proportion of intact versus processed protein differed between the two literatures in a direction
that happens to favour the restraining form in the older one. CLAUDE.md's rule against removing an
experimental row because a newer framing exists is doing real work here: the 2002 and 2014 results
are sound observations whose *interpretation* changed, and the review corrects interpretations
(GO:0072559 complex membership, GO:0038187 receptor class) rather than deleting observations.

## Decisions worth recording

### `enables` versus `contributes_to`

No GOA row on this gene carries `contributes_to`; all sixteen molecular-function rows carry
`enables`, so nothing had to be graded on the weaker claim. The substantive question is whether
caspase-1 activation is CARD8's own activity or the assembled complex's, and the answer here is the
molecule's. The isolated C-terminal UPA-CARD fragment transfected alone drives GSDMD cleavage and
death [PMID:33053349], CARD8 plus CASP1 is a sufficient reconstitution in DPP9-knockout cells
[source: PMID:31525884 "We then transiently transfected constructs encoding CARD8 and CASP1 into these cells and found that reintroduction of WT, but not S759A, DPP9 reduced LDH release (Figure 4B)."],
and the filament engages caspase-1 with no adaptor [source: PMID:33420033 "While ASC is a nearly universal adapter that bridges interactions between sensors and the CARD-containing caspase-11,31, CARD8 does not interact with ASC and instead directly engages caspase-132."]. `GO:0140608` therefore sits under
`molecular_function` in `core_functions`, as it does in the sibling NLRC4 and PYCARD reviews, and
nothing is placed in `contributes_to_molecular_function`. No parent/child pairing across the two
slots was created, so the CLEC4E problem is not reproduced.

### GO:0038187 pattern recognition receptor activity

Decided against the term. Its definition requires *combining with* a PAMP, "a structure conserved
among microbial species", and CARD8 combines with nothing it senses: HIV-1 protease cleaves it
between Phe59 and Phe60, and the readout is that cleavage plus the proteasomal loss of the
N-terminal fragment. A retroviral protease is also not a structure conserved among microbial
species. This is guard logic — effector-triggered immunity — not pattern recognition. Both rows are
`MODIFY` to an NTR, `inflammasome sensor activity`, re-proposed from the NLRP3 review with the
definition widened to cover activity exerted on the sensor itself. A check worth recording, because it reversed part of
the drafted argument: human NLRP1 also carries GO:0038187 by IDA, but PMID:33243852 is "Human NLRP1
is a sensor for double-stranded RNA", not a protease paper — NLRP1 binds a conserved microbial
structure and so does satisfy the definition. The node therefore propagates a term that is right for
the seed and wrong for the target, which is a stronger case for refining the CARD8 rows than the
"two curator slips" reading first written here.

### NLRP3 inflammasome versus CARD8 inflammasome

Not accepted as both core. `GO:0072559` is defined as a complex of three named components — NLRP3,
PYCARD and caspase-1 — and CARD8 is not among them, so `part_of` asserts something the class
excludes. The 2004 co-immunoprecipitation is real but shows association with the complex, not
membership of it; CARD8-GFP is excluded from the ASC specks that do recruit pro-caspase-1
[source: PMID:24517500 "Coexpression of ASC induced speck-like aggregates containing procaspase-1-DsRed, but not CARD8-GFP, in the cytoplasm (Figure 3B, lower panel)."]; NLRP3 deletion leaves CARD8-driven
pyroptosis intact; and the mouse assembles a normal NLRP3 inflammasome with no CARD8 gene at all.
Both rows are `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`, because the NLRP3 interaction itself is
independently documented and is kept on the `GO:0032089` and `GO:1900226` rows — the correction is
that the relationship is regulatory, not constitutive. `GO:0140634` CARD8 inflammasome complex is
`ACCEPT` and is the `in_complex` for all three core functions; its PMID:15030775 citation is queried
as a source defect (the class postdates that paper by sixteen years) while the claim stands.

### IBA rows

All seven come from one node, PTN005327833, the root of PTHR46985 — 58 leaves, 20 species, six
subfamilies spanning PYCARD (27 leaves), CARD8 (13), NLRP1 (9) and the rodent Nlrp1b alleles. Family
depth sets the exposure; node placement decides whether it is realised, and both patterns are
present here. Where the seeds converge well below the root the rows are sound: `GO:0140608` and
`GO:0038187` are seeded by NLRP1 and CARD8 together in PTN009205246, four steps below the node, with
CARD8 inside that clade and NLRP1 at 38% identity over 470 columns covering 88% of CARD8. Where a
single ASC-derived function is asserted at the root it is not: `GO:0097193 intrinsic apoptotic
signaling pathway` has one seed (PYCARD), eleven steps below the node, a paralogue at tree distance
3.655 with 28% identity over 91 columns covering 17% of CARD8, with CARD8 neither a seed nor inside
the seed clade — removed. `just paint-losses human CARD8` reports "No IRD or IKR loss on this gene's
lineage", so no kept row argues against a PAINT decision and no withdrawn row is being treated as
current.

### Deliberate validation warnings

Two `inconsistent_review_actions` warnings are expected and were not silenced.

- `GO:0005737` cytoplasm: three `located_in` rows are `TOO_GENERAL` (cytosol is asserted with an
  entailing qualifier) while the `is_active_in` row is `KEEP_AS_NON_CORE`. This split is what the
  cytoplasm policy prescribes — `located_in` cytosol does not make an `is_active_in` cytoplasm row
  redundant — so making the four uniform would break the policy instead.
- `GO:0005634` nucleus: four `located_in` rows are `KEEP_AS_NON_CORE`, the IBA is
  `MARK_AS_OVER_ANNOTATED`. The nuclear pool is real and reproducible across three independent
  methods, but the IBA propagates a nuclear *site of action* from a family root seeded by ASC, and
  no CARD8 activity has ever been placed in the nucleus. Downgrading it to match the others would
  mean keeping a row while arguing against what it asserts.

### Terms checked against a live service

Every term this review authored or proposed as a replacement was checked against the QuickGO
ontology service (not the offline cache, which is known to lag — `GO:0005615` is obsolete there
while `cache/go/terms.csv` still shows it live): `GO:0106137` IkappaB kinase complex binding,
`GO:0089720` caspase binding, `GO:0002020` protease binding, `GO:0042802` identical protein binding
and `GO:0140608`. All resolve and none is obsolete. `GO:0140693` was checked the same way and its
synonyms — "phase separation nucleation activity", "phase separation nucleator activity" — point to
liquid-liquid phase separation. The synonyms alone do not settle the row, though: 32 human genes in
this repository carry `GO:0140693`, and they include NLRP3, NLRP6 and NLRP1 by IDA as well as the
LLPS core (FUS, G3BP1/2, TP53, cGAS, HNRNPA2B1, CAPRIN1, FMR1, SQSTM1, TARDBP) and the Z-disc
myozenins, so the class is not reserved for LLPS proteins and the merged NLRP3 review accepts it as a
core molecular function. What settles the CARD8 row is its own reference: the cached full text of
PMID:33053349 contains no condensate or phase-separation experiment and does not use either word.

### Terms considered for `NEW` and not proposed

- `GO:0070269 pyroptotic inflammatory response`. Describes CARD8's output better than the
  `GO:0006954` row it would sit under, but it is a descendant of a term the gene already carries,
  which makes a `NEW` row redundancy rather than coverage; and the `GO:0006954` row is an IBA whose
  own evidence is a node placement asserting the general process, so it cannot be refined either.
  Raised as a `suggested_questions` entry instead.
- `GO:0009597 detection of virus`. Neither ancestor nor descendant of anything CARD8 carries, so
  non-redundant, and the participation test passes on its face. Not proposed because the comparator
  check came back equivocal. Query run verbatim:
  `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0009597&goUsage=descendants&goUsageRelationships=is_a,part_of&taxonId=9606,10090&limit=100`
  — 14 hits, so the query can return a positive and the negative is not a malformed-query artefact.
  The carriers are nucleic-acid-binding receptors (RIGI IDA, IFIH1 TAS, TLR3 NAS, ZCCHC3 IDA, mouse
  Ncr1 IMP); the nearest same-role comparators — AIM2, NLRP1, CGAS — carry nothing under the term.
  A systematic absence across the sensors most like CARD8 reads as a convention not yet identified
  rather than a gap, so no row was proposed.
- Mouse comparators were not used anywhere. CARD8 has no mouse orthologue, so any cohort drawn from
  mouse is empty for gene-content reasons, not curatorial ones.

## Publications read

Full text in the cache and read: PMID:22087307, PMID:24517500, PMID:31525884, PMID:32051255,
PMID:32840892, PMID:33053349, PMID:33154409, PMID:33420028, PMID:33420033, PMID:33542150,
PMID:34019797. Abstract-only in the cache, so curator-read data were deferred to rather than
re-verified: PMID:11551959, PMID:11821383, PMID:15030775, PMID:28137891. Fetched during this review
with `just fetch-pmid`, four in total: PMID:22087307 and PMID:34019797 (both cited as support or in
prose), then PMID:33243852 and PMID:39229127, each fetched to check a claim rather than to support
one — the first corrected what NLRP1's GO:0038187 row actually rests on, the second showed that a
citation in the deep-research report was not defective after all, so no source defect was raised
against it. One open `full_text_request` remains, on the
`GO:0031665` row, for which experiment in PMID:11821383 bears on lipopolysaccharide-mediated
signalling.
