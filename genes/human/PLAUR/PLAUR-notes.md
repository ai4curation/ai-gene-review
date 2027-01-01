# PLAUR (urokinase plasminogen activator receptor, uPAR / CD87) — curation notes

Human PLAUR, UniProtKB:Q03405. Fibrinolysis-surfaces batch of the RGD_PATHWAY_ONTOLOGY
campaign. This is the receptor half of the mechanism whose protease half was reviewed as
PLAU in PR #9649.

## Deep research

None. `--provider perplexity` is unavailable project-wide, `asta` returned off-topic
retrieval for the whole previous batch, and `openscientist` failed outright for this batch
("All providers failed"). The research below is by hand; no `-deep-research-*` file exists
for this gene.

## Core functions: two, not one

uPAR is [source: file:human/PLAUR/PLAUR-uniprot.txt "FUNCTION: GPI-anchored receptor that recruits and activates the"]
urokinase-type plasminogen activator. Its three LU/Ly-6 domains form a cone whose central
cavity binds uPA's growth-factor domain, and receptor-bound uPA generates plasmin next to
the membrane — the localisation that makes urokinase pericellular rather than circulating,
and which the PLAU review treated as that gene's defining property.

The second function is independent of proteolysis entirely, and the evidence for it is
unusually clean. A complete alanine scan of the receptor found that
[source: PMID:17548516 "Remarkably, the molecular defect of all of these mutants was a specific reduction in integrin-independent cell binding to vitronectin."], concluding that
[source: PMID:17548516 "A direct uPAR-vitronectin interaction is thus both required and sufficient to initiate downstream changes in cell morphology, migration, and signal transduction."]
Both arms are stated together in [source: PMID:28849762 "uPAR mediates degradation of the extracellular matrix through protease recruitment and enhances cell adhesion, migration and signaling through vitronectin binding and interactions with integrins."]

That same paper corroborates the previous batch from the other direction: it reports that a
membrane-tethered PAI-1, which shares uPAR's binding site in vitronectin, replicates
uPAR-induced changes — the competition for vitronectin that the SERPINE1 review described as
PAI-1's protease-independent arm.

## The GPI anchor has no GO term, and that is the finding

uPAR carries `GO:0019898` **extrinsic component of membrane** (TAS, PINC, PMID:8049431).
That term is defined as the component "loosely bound to one of its surfaces, but not
integrated into the hydrophobic region" — which is precisely what a GPI anchor is not. The
lipid moiety inserts into the outer leaflet, which is why uPAR is released by a
GPI-specific phospholipase C rather than by salt washes; UniProt records the anchor with
experimental support, [source: file:human/PLAUR/PLAUR-uniprot.txt "Lipid-anchor, GPI-anchor"].

The obvious fix is to repoint the row to an anchored-component term. **There isn't one.** I
checked both candidates live rather than writing an id from memory:

- `GO:0046658` anchored component of plasma membrane — **obsolete**
- `GO:0031225` anchored component of membrane — **obsolete**, `replaced_by` empty,
  `consider` empty

GO has retired the whole branch without a replacement, so there is no cellular-component
term that says "attached to the membrane by a covalent lipid anchor". What the field did
instead is visible in the comparator check, which returns positive hit counts (27, 24, 32)
and so can be trusted:

| GPI-anchored protein | attachment terms carried |
|---|---|
| THY1 (P04216) | `GO:0009897` external side of plasma membrane |
| PRNP (P04156) | `GO:0009897` **and** `GO:0019898` extrinsic component of membrane |
| CD55 (P08174) | neither |

So PLAUR's `GO:0019898` is not idiosyncratic — PRNP has it too — but the convention that
survived the obsoletion is `GO:0009897`, which PLAUR already carries. The row is therefore
`MODIFY`ed to `GO:0009897`, the replacement the project's guidance prefers because the gene
already asserts it, and the ontology gap is raised as a `suggested_questions` entry rather
than absorbed silently. Three GPI-anchored proteins annotated three different ways is the
symptom worth reporting upstream.

## ER rows record where the anchor is built

`GO:0005789` endoplasmic reticulum membrane (TAS ×2) and `GO:0005788` ER lumen (TAS) come
from two Reactome events, which I read rather than inferring from the term:

- `R-HSA-162836` — "uPAR precursor + acyl-GPI -> uPAR-acyl-GPI + uPAR propeptide"
- `R-HSA-162729` — "uPAR-acyl-GPI + H2O -> uPAR + long-chain fatty acid"

These are the transamidase and deacylation steps that build and remodel the GPI anchor on
the ER membrane — the route every GPI-anchored protein takes to the surface. Under the
project's organelle policy, for the ER transit is not residence, so all three rows are
marked over-annotated. Reactome has modelled the chemistry correctly; the defect is only in
reading a biosynthetic step as a location of function.

## An Expression of Concern, and a sign I chose not to correct

Four rows — `GO:0043066`, `GO:2001243`, `GO:0090200` and `GO:0001934` — all rest on a single
reference, PMID:22984561, which reports apoptosis induced by uPAR knockdown in
medulloblastoma. Two problems:

1. **The sign of `GO:0090200` is inverted.** If knocking the receptor down *releases*
   cytochrome c, the receptor normally *restrains* that release, so the supported direction
   is negative regulation. The same curation group drew two correctly directed rows from the
   same paper (negative regulation of apoptotic process, and of intrinsic apoptotic
   signalling), so the row is inconsistent with its own siblings.
2. **The paper now carries an Expression of Concern** (PLoS One, 2025 Jul 15;20(7):e0328377).

Normally finding 1 would be a straightforward `MODIFY` sign correction, as applied to PLG's
`GO:0043536` in the previous batch. I have deliberately not done that here. Re-signing the
row would assert a positive claim about cytochrome c release on the authority of a paper
whose reliability is formally questioned, and this review should not put that into the
corpus. The row is marked over-annotated instead, with the Expression of Concern recorded
in the reference's `reference_review`, which leaves it visibly doubtful without
manufacturing a replacement assertion. The two correctly directed rows are kept as
non-core with the same caveat.

## Other rows

- `GO:0008047` enzyme activator activity (IDA) is accepted as a genuine second statement of
  the mechanism rather than a vague restatement of the receptor term. I checked that
  `GO:0030377` is **not** a descendant of `GO:0008047`, so the two rows make different
  claims — what uPAR binds, and what binding does to it — and the project's own
  `modules/fibrinolysis.yaml` models this gene's molecular function as enzyme activator
  activity on uPA.
- `GO:0038023` signaling receptor activity and `GO:0007165` signal transduction are both
  marked too general on checked entailments (`GO:0030377` and `GO:0038195` respectively are
  descendants). Worth noting that uPAR is a strange signalling receptor: with no
  transmembrane or cytoplasmic region it transduces nothing itself and acts only through
  lateral partners, which is raised as a second suggested question.
- `GO:0016020` membrane is the textbook `TOO_GENERAL` case — which membrane? — with both
  `GO:0005886` and `GO:0009897` asserted here.
- The four ComplexPortal NAS rows are **kept**. The previous batch raised a `CHECK` query
  against ComplexPortal for propagating an *inhibitory* complex's process terms onto the
  enzyme it inhibits; these come from the *activating* uPA–uPAR pairing, where uPAR does the
  work, so they need no query. This is the other side of the distinction that query was about.
- `GO:0005576` extracellular region (IEA, ISS) is kept as non-core: it describes the soluble
  isoform 2, which lacks the anchor and circulates as a clinical marker.
