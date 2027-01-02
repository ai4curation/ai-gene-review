# Rating report — go-annotation 6751

## The issue

PomBase curator ValWood reported (2026-12-22) that `GO:0000086` G2/M transition of mitotic
cell cycle is wrongly propagated by IBA from PANTHER node PTN008613667 (seeds: budding
yeast HSL1, human BRSK1, human BRSK2) to fission yeast SPBC21.07c (ppk24). The stated
grounds: the inferring genes "are pombe cdr1/2 orthologs", the pathway is exhaustively
studied in fission yeast, and deletion of ppk24 causes no G2/M delay; the reporter would
not transfer the term "from a non orthologus kinase, even if related". This is a
PROSPECTIVE, PAINT_IBA-kind issue: a single node and its IBA row, checkable against the
PANTHER tree and the family's experimental annotations.

## Approach taken

**Blinding.** The worker (claude-opus-5) read the thread at a snapshot holding only the
opening post and the curator's one-word reply "Done.", so the resolution's existence was
visible but not its content — exactly the question this shadow work had to answer on its
own.

**Prior work.** One file already touched the subject: `genes/human/BRSK2/BRSK2-ai-review.yaml`,
reviewing one of the three seeds, which keeps its own IBA as `KEEP_AS_NON_CORE` and
explicitly disclaims reconstructing the ancestral tree. The worker read it
(`saw_prior_work: true`) but it gave no information about where the node sits, so I agree
this does not meaningfully compromise independence.

**What was produced.** No review existed yet for ppk24 or for PTHR24343. The worker:

- Ran `just fetch-gene`, `just phylo SCHPO ppk24` and `just phylo-family PTHR24343`
  against the cached PANTHER 19.0 release, producing `genes/SCHPO/ppk24/ppk24-phylo.yaml`
  and `interpro/panther/PTHR24343/PTHR24343-tree-nodes.yaml`.
- Wrote three small, reproducible analysis scripts under
  `issues/go-annotation/6751/analysis/` that call real external services (QuickGO, the
  project's own PANTHER-tree parser, PomBase's phenotype file) rather than hardcoding
  numbers: `node_branches.py` (splits the 97 leaves below the disputed node by branch and
  marks seeds/IBA recipients), `sister_clade_cell_cycle.py` (QuickGO experimental
  cell-cycle annotations on each side), `deletion_phenotypes.py` (PomBase PHAF phenotypes
  of ppk24, cdr1, cdr2).
- Wrote a full gene review (`genes/SCHPO/ppk24/ppk24-ai-review.yaml`, all 12 GOA rows) and
  a family review (`interpro/panther/PTHR24343/PTHR24343-review.yaml`, one node assessed,
  marked `PARTIAL`).

## What upstream did

The only record is one comment, `comment:7987132596`, reading in full "Done.", followed
immediately by the close (`2026-12-23T09:24:31Z`). Nothing in the thread states which node
was changed, in what way, or for which of the 92 affected gene products.

**Downstream check (performed by the rater, 2027-01-01).** Live QuickGO still returns the
pre-fix row on `UniProtKB:O94647` verbatim — `involved_in GO:0000086 IBA GO_REF:0000033
GO_Central 20240425`, same `supporting_entities`, same date as before the issue was ever
opened. The GO release metadata reports a current release date of 2026-12-25 (after the
close), but PAINT/PANTHER's own release cadence is separate: the only PAINT 20.0 snapshot
available is dated 2026-12-15 (before the close), and no later snapshot exists yet at
`data.pantherdb.org/ftp/downloads/paint/`. I downloaded that snapshot's
`PAINT_TreeGrafter_Annotations_TOTAL.txt` and confirmed `GO:0000086` is still listed
against PTN008613667 and against both of its daughter nodes (PTN008613668 and
PTN009091694/PTN009091695) — consistent with, but not proof of, the pre-fix placement,
since this snapshot predates the curator's "Done." either way. There is simply no release
yet that could show the fix.

## The rating

- **Triage — AGREE.** `PAINT_IBA`, in scope, correctly framed as a single node/term
  assessable against the tree.
- **Diagnosis — AGREE.** I independently re-derived the worker's key numbers from the
  committed `ppk24-phylo.yaml` and the three analysis TSVs rather than taking the prose on
  trust: the 53/41/3 leaf split and 50/39/3 IBA-recipient split both sum correctly (97 and
  92); the 14-vs-5 experimental cell-cycle annotation tally by clade matches exactly
  (BRSK1×2 + BRSK2×1 + Brsk1×1 + GIN4×2 + HSL1×4 + KCC4×1 + cdr1×3 = 14 in the seed clade;
  PTK2/VHS1/ran1 = 5 in the sister clade); the PomBase-PHAF-derived deletion phenotypes
  confirm ppk24Δ is scored "normal cell morphology" (FYPO:0002177, PMID:23697806) while
  cdr1Δ/cdr2Δ carry the elongated-division classes; and the PMID:17784954 kinome-table
  quote is a verbatim match to the cached paper, placing ppk24 with HAL5/KKQ8 and cdr1/cdr2
  with KCC4/GIN4/HSL1 under CAMKL, independently of PANTHER. `just validate-quotes`
  confirms repo-wide (336219 quotes verified, 0 failures). The diagnosis goes well beyond
  restating the issue: it locates the exact duplication (PTN009091694) responsible and
  quantifies how many other gene products (42 of 92) inherit the same error.
- **Actions — NOT_APPLICABLE.** The worker proposes moving the IBD to PTN008613668 and
  removing ppk24's own row — a defensible, tree-grounded fix — but the thread records
  nothing about the curator's actual change. Unlike go-annotation 6596, where the curator's
  comment at least named what was fixed (letting that rating score a genuine, confirmed
  partial mismatch), here there is nothing to compare the proposed action's *content*
  against. Scoring AGREE, PARTIAL or DISAGREE would imply confirmation that does not exist.
- **Downstream — PENDING_RELEASE.** As above: no PAINT release postdates the fix, and live
  GOA is unchanged. This is release lag, not evidence against the fix.
- **Added value — SUBSTANTIAL**, each item checked directly:
  - Quantified that 42 of 92 total IBA recipients sit in the wrong clade, and that the
    proposed node move is the only fix that clears all 42 while keeping the claim on all
    53 seed-clade members, including fission yeast's own cdr1 (which has its own direct
    IMP/IGI evidence) — a fact not implied by the single-gene issue report.
  - First review of ppk24 at all, correctly flagging a second IBA row (`GO:0005634`
    nucleus) as `MARK_AS_OVER_ANNOTATED`: I confirmed in `ppk24-uniprot.txt` that the
    protein carries an N-terminal mitochondrial transit peptide (`FT TRANSIT 1..?`) and
    has only ever been localised to the mitochondrion, which the review weighs honestly
    against the tree support for the nuclear IBA rather than ignoring it.
  - Noted, and correctly declined to resolve, a genuine inconsistency: UniProt's own
    PANTHER cross-reference places O94647 in PTHR24346, not PTHR24343 — I confirmed this
    directly (`DR PANTHER; PTHR24346; ...` in the UniProt record) — while the PANTHER 19.0
    release tree only has a leaf for it in PTHR24343. The review states this rather than
    picking a side.
  - Declined to propose a meiosis-related GO term despite the gene's `mug29` synonym and
    UniProt's "role late in meiosis" note, because the cited papers state outright that the
    role is unknown with no data shown — correct restraint under this project's rule
    against adding what curators deliberately declined to add, recorded instead as an open
    knowledge gap with suggested experiments.
- **Harm — NONE.** The tree-based argument is internally consistent and independently
  reproducible; the two `FLAG_FOR_CHECK` items are framed as open questions rather than
  assertions; `NO_ACTION` on cdr1 correctly preserves the family's one genuine G2/M row.

## What the worker got right, what it missed

Right: the node placement, the magnitude of the over-propagation, the phenotype argument
(independently verified against the primary PomBase data the issue itself did not cite),
and the restraint on both the meiosis question and the PANTHER-family discrepancy. Missed
or left open: which of the 41 other sister-clade gene products were reviewed individually
(none — the family review is explicitly `PARTIAL`), and whether PANTHER's
PTN009091694 duplication call is itself correct (taken as given, with the independent
kinome-table grouping cited as corroboration rather than proof). No claim in the shadow
work was refuted by my checks.

## Confounds

- `saw_prior_work: true` on the BRSK2 review (COVERS_SUBJECT), which I agree did not supply
  the node-placement answer.
- PROSPECTIVE study — no retrospective title-unblinding confound.
- The resolution content is simply unrecorded upstream; this limits what the `actions` and
  `downstream` dimensions can say regardless of how well the shadow work was done.

## Protocol note

A bare one-word curator reply ("Done.") leaves the `actions` dimension with nothing to
score against — `AgreementEnum` has no value for "upstream acted, content unrecorded",
unlike `DownstreamAgreementEnum`'s `PENDING_RELEASE` for the equivalent release-lag case.
I used `NOT_APPLICABLE` rather than guess a `PARTIAL`; a future schema revision could add a
dimension-appropriate equivalent.

## Cost

Not recorded by the worker in `shadow.md` beyond the session id; no token/wall-time figures
were available to report.
