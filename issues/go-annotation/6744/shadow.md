# Shadow log — go-annotation 6744

**Issue:** PAINT issue: PTN000325201 (PTHR13219) — human TMEM94 and orthologs carry
`GO:0015444` P-type magnesium transporter activity; the source annotation
(PMID:38513662) is said to be seriously disputed (PMID:38879951), and the issue's
author asks whether the parent `GO:0015095` magnesium ion transmembrane transporter
activity would be better.

**Study:** PROSPECTIVE (open upstream). **Blinding:** BLIND — the thread held no
comments at the snapshot time 2026-12-21T19:47:15Z, only the author's own assign
and label events, so the opening post is all there was to read. The `PAINT
annotation` label was visible; for a prospective issue that is the sanctioned
label hint.

**Worker:** claude-opus-5, 2026-12-21.

## Prior work in this repository

None on the subject. There is no `genes/human/TMEM94/` review (the folder was
created by this run), no `interpro/panther/PTHR13219/PTHR13219-review.yaml`, and
no gene review anywhere in the corpus carries `GO:0015444`. `TMEM94` appears in
`projects/CLINGEN_MENDELIAN.md` only as an unticked planned gene, which concludes
nothing about the claim at issue. So no `prior_work` entry was warranted and
`saw_prior_work` is false.

## What I read

- `genes/human/TMEM94/TMEM94-goa.tsv` and `TMEM94-uniprot.txt`, freshly fetched.
- `interpro/panther/PTHR13219/PTHR13219-paint.tsv` (the committed PAINT slice).
- `publications/PMID_38513662.md` — the source paper. **Abstract only**; full text
  is not cached and PMC did not yield it.
- `publications/PMID_38879951.md` — the commentary named in the issue. Fetched
  during this run; it is a correspondence piece with **no PubMed abstract**, so
  only the title is cached. Nothing in this review rests on its text.
- `publications/PMID_40461468.md` — **fetched during this run, full text cached.**
  See below; this is the paper that decides the question and it is not cited in
  the issue.
- QuickGO for the parentage of `GO:0015444` and `GO:0160176`; OLS for the two
  terms' definitions.
- `projects/HUMAN_PROTEIN_ATLAS/data/subcellular_location.tsv` for the HPA row.

## Diagnosis

**The issue's reading is right, and its proposed fix is right as far as it goes.**
`GO:0015444` is defined by a reaction equation — "ATP + H2O + Mg2+(out) = ADP +
phosphate + Mg2+(in)" — so it asserts phosphoenzyme-coupled ATP hydrolysis, and
nothing in PMID:38513662 measured any of it. That paper's P-type architecture
claim is explicitly predictive ("Conventional and AlphaFold2 predictions suggest
that ERMA…"), and the annotation promoted the prediction into an asserted
mechanism. `GO:0015095` is a direct `is_a` parent of `GO:0015444` (the other being
`GO:0015662` P-type ion transporter activity), so dropping to it removes exactly
the mechanistic claim and keeps the transport claim. That is the right shape of
fix.

**One source annotation, three propagation routes.** Every magnesium-related row
on Q12767 descends from PMID:38513662: the PAINT IBD at `PTN000325201` is seeded
by exactly `MGI:MGI:1919197` and `UniProtKB:Q12767` (the human protein under
dispute is itself one of the two seeds — expected, and a marker of experimental
grounding on the target rather than circularity), and the Ensembl Compara IEAs and
the UniProt ISS transfer from mouse `UniProtKB:Q7TSH8`. The node therefore
inherits the term problem rather than independently supporting it: correcting the
source and the node together clears all five `GO:0015444`-bearing rows across the
two species. The PAINT slice shows three IBDs at that node — `GO:0005789`,
`GO:0015444` and `GO:0160176`, dated 20241120 — and only the middle one needs
changing. PAINT prunes per annotation, so this is one change request, not three.

**The sequence record already pointed the same way.** UniProt records the motif at
417-422 as `DKQGIL`, not the canonical P-type phosphorylation motif DKTGT; the
`GMN` motif at 1351-1353 is the selectivity signature of the CorA/Mrs2 *channel*
family, not of any P-type ATPase; and the only signatures on the entry are
`IPR023298` (P-type ATPase transmembrane-domain *superfamily*, from Gene3D and
SUPFAM) plus the family-specific `IPR039720`. There is no HAD-like hydrolase or
E1-E2 ATPase domain match, which every bona fide P-type ATPase carries.

**The evidence the issue does not cite.** PMID:40461468 (*Cell Discovery* 2025,
full text now cached) solved full-length human TMEM94 at 2.45-3.24 Å in six
conditions chosen to trap Post-Albers intermediates, and tested the hypothesis
directly:

- [source: PMID:40461468 "In addition, no detectable ATPase activity was observed for TMEM94, in contrast to the positive control SERCA2b, which exhibited obvious ATPase activity."]
- [source: PMID:40461468 "Comparison of the CTD1 with the A domain of sarco/endoplasmic reticulum calcium ATPase (SERCA) reveals the absence of the crucial dephosphorylation motif TGES in CTD1."]
- [source: PMID:40461468 "we did not observe nucleotides surrounding the previously proposed phosphorylation site D4175, even at a higher AMPPCP concentration"]
- [source: PMID:40461468 "all six structures exhibit a nearly identical conformation, with the mean RMSD value relative to the Condition 5 structure being ~0.49 Å"]

This turns the issue's "seriously disputed" into "experimentally refuted" for the
P-type claim, and makes the case for the fix much stronger than the bioinformatic
objection alone does.

**It also undercuts the proposed replacement.** The same paper found no magnesium
anywhere: [source: PMID:40461468 "even under extremely high Mg2+ conditions, no discernible density corresponding to Mg2+ was observed in the vicinity of the GMN motif, the Y1132 residue (Fig. 1k, l), or any other resolved regions of TMEM94"]
and [source: PMID:40461468 "Notably, the MST binding assay indicates that no interaction between TMEM94 and Mg2+ was detected."] The cytoplasmic entry route into the
transmembrane domain is positively charged, so [source: PMID:40461468 "these features exhibit a preference for entry of anion rather than cation, in contrast to the recent identification of TMEM94 as a Mg2+ transporter"], and a
phosphatidic-acid-like lipid occupies the canonical substrate cavity. So
`GO:0015095`, which the issue proposes, asserts magnesium transport by this
protein — and nobody has detected it binding magnesium, let alone moving it.

**Why I still land on `GO:0015095` rather than removal.** The structural work was
on detergent-solubilised protein and its own authors decline to close the
question: [source: PMID:40461468 "However, we cannot rule out the possibility that TMEM94 undergoes autoinhibition under detergent micelle conditions or that essential factors may be missing during protein purification."] and [source: PMID:40461468 "Therefore, whether TMEM94 can function as a P-type Mg2+ ATPase remains to be further validated."] Meanwhile the cellular requirement stands untouched: ER
magnesium refilling needs TMEM94 in human iPSC-cardiomyocytes and in mouse
cardiomyocytes. So the honest position is the parent term plus a flag, not a `NOT`
and not a bare removal. The distinction that organises the whole review is that
the **process** claim ("ER magnesium uptake requires TMEM94") is a necessity
claim and survives, while the **function** claim ("TMEM94 is an ATP-driven
magnesium pump") is a mechanism claim and does not.

**Unrelated finding.** The HPA immunofluorescence row placing TMEM94 in the
nucleoplasm (`GO:0005654`, `GO_REF:0000052`, HPA reliability "Supported") cannot
be reconciled with a glycosylated ten-pass ER membrane protein whose structure has
been solved with its N-linked glycans. Marked over-annotated rather than removed:
it is an experimental row and the off-target-antibody reading is ours, not
tested.

## Dispositions

| Term | Evidence | Action |
|---|---|---|
| `GO:0015444` P-type magnesium transporter activity | IDA, IBA, IEA | `MODIFY` → `GO:0015095` |
| `GO:0160176` Mg2+ transport from cytosol to ER | IMP, IBA, IEA | `ACCEPT` |
| `GO:0005789` endoplasmic reticulum membrane | IDA, IBA, IEA | `ACCEPT` |
| `GO:0010961` intracellular magnesium ion homeostasis | ISS, IEA | `KEEP_AS_NON_CORE` |
| `GO:0005654` nucleoplasm | IDA (HPA) | `MARK_AS_OVER_ANNOTATED` |

A `WRONG_TERM` source defect is recorded on the IDA row against UniProt
(`GO:0015444` → `GO:0015095`, cause `SPECULATION_AS_ASSERTION`, confidence
`PROBABLE`). Confidence is not `CONFIRMED` because the full text of PMID:38513662
is not available here, so an ATPase measurement buried in its figures cannot be
excluded.

## What remains

- **The mouse row was not reviewed.** `MGI:MGI:1919197` / `UniProtKB:Q7TSH8`
  carries the same `GO:0015444` annotation and is the other PAINT seed and the
  donor of the Compara IEAs. Correcting it is part of the same fix and is not done
  here.
- **No family review was written.** `interpro/panther/PTHR13219/` has only cached
  metadata, entries and the PAINT slice. The node-level proposal is recorded in
  `issue.yaml` `proposed_actions` against `PANTHER:PTN000325201` instead of as a
  `PTHR13219-review.yaml` node assessment; a family review would be the fuller
  product.
- **`just phylo` was not run.** The PANTHER release is not cached in this
  checkout, and the actions taken on IBA rows here are all keeping actions
  (`ACCEPT`, `MODIFY`), which do not require the tree extract. The node facts the
  argument uses — which node, which seeds, which terms, what date — come from the
  committed PAINT slice, and the slice records no PAINT loss on the path.
- **The full text of PMID:38513662 should be read** before anyone escalates the
  MF row beyond the parent term.
- **Whether `GO:0015095` itself survives** is the live question, raised here as a
  `FLAG_FOR_CHECK` rather than acted on.
