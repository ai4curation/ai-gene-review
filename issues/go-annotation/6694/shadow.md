# Shadow log: go-annotation 6694

Eukaryotic COQ7 annotated to prokaryotic GO:0008682 instead of GO:0160224.

Worker: claude-opus-5. Blinding: PARTIAL, thread read as of 2026-12-10T00:50Z
(one comment, pointing at the related ontology ticket for taxon constraints, and
assignment events; no curator has given a verdict yet). Work done 2026-12-10.

## What the repository already said

Before changing anything I recorded what this repo had concluded about the
subject. It holds reviews of five members of the family and one relative:

| Review | Prior conclusion on the two terms |
|---|---|
| `genes/human/COQ7` | GO:0160224 ACCEPT throughout; no GO:0008682 row. Already right. |
| `genes/worm/clk-1` | GO:0160224 ACCEPT; no GO:0008682 row. Already right. |
| `genes/yeast/CAT5` | GO:0008682 ACCEPT (two EXP, one IEA, two RCA) **and core function**; GO:0160224 KEEP_AS_NON_CORE. |
| `genes/SCHPO/coq7` | GO:0008682 ACCEPT (EXP and IEA) *alongside* GO:0160224 ACCEPT; core function GO:0160224. |
| `genes/PSEAE/PA0655` | GO:0008682 ACCEPT (bacterial, correct) **and** GO:0160224 IBA ACCEPT. |
| `interpro/panther/PTHR11237` | PTN004246703 GO:0160224 IBD assessed SOUND. |

So the repo had the human and worm calls right and the two fungal calls wrong in
the way the issue describes — the yeast review went furthest, making the
prokaryotic reaction the gene's core molecular function. I read these before
concluding (`saw_prior_work: true`).

The CAT5 review had not missed the question: it stated it explicitly ("Whether
yeast Coq7p uses NADH directly or a reduced quinol substrate has not been
tested") and resolved it the other way, treating GO:0008682 as the
experimentally grounded term and GO:0160224 as an alternative description of the
same step. That reading is what I disagree with, and the disagreement is the
substance of this shadow work.

## What I read

- Both GO terms and their parents, from OLS. They are leaf terms with **no
  common informative ancestor**: GO:0008682's reaction is
  `DMQ quinol + donor-H2 + O2 = 3-demethylubiquinol + acceptor + H2O`;
  GO:0160224's is `DMQ quinone + NADH + O2 = 3-demethylubiquinone + NAD+ + H2O`.
  GO:0160224 sits under GO:0016709, GO:0008682 beside it under GO:0016705. They
  are not a general and a specific term for one step; they are two reactions
  with different substrates and different donors.
- `PMID:23445365` (full text), the only in-vitro characterisation of a
  eukaryotic Coq7: *"The binding of DMQn (n = 0 or 2) to GB1-hCLK-1 mediates
  reduction of the diiron center by nicotinamide adenine dinucleotide (NADH) and
  initiates O2 activation for subsequent DMQ hydroxylation."* The substrate binds
  as the quinone and gates NADH reduction of the di-iron centre, with no separate
  reductase.
- `PMID:19002377` (abstract) and `PMID:23940037` (full text), the two papers
  behind UniProt's EXP rows on yeast P41735. Neither contains a DMQ hydroxylase
  assay. The first measures Q6/DMQ6 ratios and *COQ7* mRNA through growth; the
  second assays Ptc7p phosphatase activity, Coq7p phosphorylation and
  dephosphorylation, respiratory-chain activities and whole-cell quinone content.
- `PMID:18808426` (abstract), behind the *S. pombe* EXP row: a deletion-mutant
  comparison, with DMQ10 accumulating instead of CoQ10. No purified enzyme.
- The UniProt records. Human Q99807 carries **only** EC 1.14.13.253, with
  `ECO:0000269|PubMed:23445365`. Yeast P41735 and *S. pombe* O74826 carry **both**
  reactions, with EC 1.14.99.60 as the RecName EC from HAMAP-Rule MF_03194 and
  EC 1.14.13.253 only as an AltName. *P. aeruginosa* Q9I5R6 carries only
  EC 1.14.99.60, with `ECO:0000269|PubMed:11435415`.
- The PANTHER tree, via `just phylo PSEAE PA0655` and the family's
  `PTHR11237-tree-nodes.yaml`.

## Diagnosis

**The issue is right, and its reading of the evidence is right.** The driver is
HAMAP-Rule MF_03194's EC assignment: it is scoped to Eukaryota and still assigns
EC 1.14.99.60, so every eukaryotic COQ7 entry carries the prokaryotic reaction
and the EC-to-GO mapping turns that into GO:0008682. UniProt has corrected the
human entry and not the others.

Two things I can add to what the issue says.

**1. The experimental tags on yeast P41735's EC 1.14.99.60 are not just
unchecked — they are unsupported by the papers they cite.** The issue inferred
from the titles that the yeast, *S. pombe* and *Arabidopsis* references are in
vivo or genetic studies. That is correct, and for `PMID:23940037` I can say so
from the full text: there is no DMQ hydroxylase assay in it at all. So the
`ECO:0000269|PubMed:19002377, ECO:0000269|PubMed:23940037` tags on
`EC=1.14.99.60` support DMQ hydroxylation but not the quinol reaction, and the
fix on P41735 is not only "the rule assigned the wrong EC" but also "two
experimental tags are attached to a reaction neither paper measured".

**2. The mirror-image error exists and the issue does not mention it: the
eukaryotic term propagates into bacteria.** The issue's table records the IBA
rows to GO:0008682 (six, all bacterial UbiF, correctly) but not the IBA rows to
GO:0160224. PAINT places the GO:0160224 IBD at PTN004246703, which is the
PTHR11237 **family root** — a horizontal-transfer node whose two branches are
Eukaryota (52 leaves) and Gammaproteobacteria (3 leaves). All four seeds (fly,
mouse, *S. pombe*, human) sit in the eukaryotic branch, with their common
ancestor three steps below the node. So the eukaryote-specific NADH/quinone
reaction descends into the three gammaproteobacterial members, including
*P. aeruginosa* Q9I5R6 — whose only EC is 1.14.99.60 with experimental evidence,
and which the issue itself lists as correctly annotated to GO:0008682. The
phylo extract puts it plainly: *"their common ancestor is PTN000132978, a
speciation node at Opisthokonts, covering 47 leaves, 3 steps below the PAINT
node; PA0655 is outside that clade"*, and *"By the tree the seeds are 4 xenologs
of PA0655"*. This matters for the issue's own request 3 (check the PANTHER and
TreeGrafter mappings) and for the planned taxon constraints: a eukaryote-only
constraint on GO:0160224 would flag these rows.

On the question the issue raises in its caveat — whether a fungal or plant Coq7
might run the quinol reaction — I found nothing supporting it either. No fungal
or plant Coq7 has been assayed in purified form. MetaCyc/YeastPathways writes
the yeast reaction in the quinol series (`PWY3O-19`, `PWY3O-862`, cited by SGD's
two RCA rows), but the whole eukaryotic Q pathway is written that way in MetaCyc,
which is a drafting convention for the pathway rather than a measurement of this
enzyme's substrate. So for a eukaryotic Coq7 the supported reaction is the one
the single assayed eukaryotic enzyme performs, assigned by orthology.

## What I changed

Four files. Each changed row says "Revised 2026-12-10" and what it was.

`genes/yeast/CAT5/CAT5-ai-review.yaml`
- Two EXP rows (`PMID:19002377`, `PMID:23940037`) and two SGD RCA rows on
  GO:0008682: ACCEPT → **MODIFY** to GO:0160224.
- The GO:0008682 IEA row (RHEA:50908/EC:1.14.99.60): ACCEPT → **REMOVE**, with a
  `source_defects` entry asking UniProt to repoint it, naming MF_03194 as the
  root cause.
- GO:0160224 IBA and IEA rows: KEEP_AS_NON_CORE → **ACCEPT**.
- GO:0016709 (NAD(P)H donor grouping class): KEEP_AS_NON_CORE → **TOO_GENERAL**;
  its stated reason was already the TOO_GENERAL one, and GO:0160224 now entails it.
- Two GO:0004497 MODIFY rows: replacement repointed from GO:0008682 to GO:0160224.
- `core_functions.molecular_function`: GO:0008682 → GO:0160224, and the
  description now says the reaction is assigned by orthology to human COQ7.

`genes/SCHPO/coq7/coq7-ai-review.yaml`
- GO:0008682 EXP (`PMID:18808426`): ACCEPT → **MODIFY** to GO:0160224, with a
  `source_defects` entry. PomBase's IMP row from the same paper is already on
  GO:0160224, so the correct row exists on the gene.
- GO:0008682 IEA: ACCEPT → **REMOVE**.
- Core function was already GO:0160224; unchanged.

`genes/PSEAE/PA0655/PA0655-ai-review.yaml`
- GO:0160224 IBA: ACCEPT → **REMOVE**, with the tree evidence, the EC on Q9I5R6,
  `root_cause: PROPAGATION_BAD` and failure modes LINEAGE_OR_TAXON_MISMATCH and
  WRONG_ORTHOLOG_OR_PARALOG. The bacterial GO:0008682 rows stay as they were.
- Added the generated `PA0655-phylo.yaml`.

`interpro/panther/PTHR11237/PTHR11237-review.yaml`
- PTN004246703 GO:0160224: SOUND → **TOO_DEEP**, `proposed_action: MOVE_IBD` to
  **PTN000132977** (Eukaryota), quoting the node's tree summary. The earlier
  assessment's reason — "every reviewed recipient retains this IBA" — was true of
  the four eukaryotes it checked and is exactly how the other branch was missed.
- We ask for the Eukaryota node rather than the strict seed MRCA PTN000132978
  (Opisthokonts) because the eukaryote/prokaryote split is what the EC and GO
  term pair encodes, and non-opisthokont eukaryotes (plant, protist COQ7) have no
  biochemistry of their own. Either node stops the bacterial propagation; the
  choice between them is a curator's call.
- The GO:0160224 and GO:0008682 term assessments gained member exceptions in both
  directions: Q9I5R6 excepted from the eukaryotic reaction, P41735 and O74826
  from the prokaryotic one.
- Replaced the two incoming quotes of CAT5 review prose that my edits invalidated
  with the primary paper and the UniProt records.

Unchanged after checking: `genes/human/COQ7`, `genes/worm/clk-1` (already only
GO:0160224), `genes/ECOLI/ubiF` and `genes/PSEPK/coq7` (bacterial, GO:0008682
correct). No module asserts GO:0008682 for a eukaryotic Coq7.

## What remains

- *Arabidopsis* EMB2421 (F4I987, TAIR IGI from `PMID:34626646`) is in the issue's
  table but not in this repository, and the publication is not cached. Our verdict
  for plants is the same as for fungi by the same reasoning, but we reviewed no
  plant gene.
- The HAMAP rule itself (MF_03194) has no review here. A rule review would be the
  natural work product for the issue's request 1; this run covered the
  annotations and the PAINT node instead.
- The upstream spreadsheet of annotations was not consulted; the per-gene work
  here is scoped to the members this repository already reviews.
- We did not check whether the GO:0008682 IEA rows from EC2GO (GO_REF:0000003)
  and TreeGrafter (GO_REF:0000118) behave as the issue's counts say; the two
  fungal reviews carry the combined-IEA (GO_REF:0000120) form of the row.
