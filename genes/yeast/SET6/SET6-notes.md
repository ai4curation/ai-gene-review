# SET6 (YPL165C / UniProt Q12529) — research notes

Research journal for the GO-annotation review of *Saccharomyces cerevisiae* SET6.
Provenance recorded inline as `[PMID:xxxxx "verbatim quote"]` or `[file:... ]` for the
local bioinformatics analysis.

## One-line summary

SET6 is a **dark** budding-yeast SET-domain protein: a **putative, likely catalytically
competent protein-lysine methyltransferase of the SMYD subfamily** whose **substrate,
in-vivo activity, and biological role are all unknown**. It is the paralog of the
characterized SMYD enzyme Set5.

## What is KNOWN

### Domain architecture / family
- UniProt (Q12529) names it "Potential protein lysine methyltransferase SET6", EC 2.1.1.-,
  373 aa, with a SET domain (residues ~12–338) and assigns it to the "class V-like
  SAM-binding methyltransferase superfamily". PE level 3 ("Inferred from homology"). The
  only experimental FUNCTION note is chemogenomic (see below); there is no methyltransferase
  assay.
- InterPro/PANTHER place SET6 in PANTHER family PTHR12197 ("HISTONE-LYSINE
  N-METHYLTRANSFERASE SMYD"), subfamily SF294 ("POTENTIAL PROTEIN LYSINE METHYLTRANSFERASE
  SET6"); CDD cd20071 SET_SMYD (from the UniProt DR lines). So the family-level signal is
  clearly **SMYD-type SET domain**.
- SET6 and its paralog Set5 are the two yeast SMYD proteins:
  [PMID:31685550 "Saccharomyces cerevisiae contains two SMYD proteins, Set5 and" ... "which
  share structural elements with the mammalian SMYD enzymes."] and
  [PMID:31642774 "Set5, and another member of this sub-group, Set6, are homologous to the
  mammalian SMYD proteins [6], which have been reported to have both histone and non-histone
  targets."].

### Catalytic competence (bioinformatics, this review)
- Local reproducible analysis (`file:yeast/SET6/SET6-bioinformatics/RESULTS.md`) shows the
  SET domain is present and near-complete (hmmsearch vs Pfam PF00856, domain E=6.3e-14,
  residues 23–337, split-SET/SMYD architecture) and, critically, that the invariant
  catalytic/SAM-binding residues are **intact**: the "NHSC" pocket (Asn303-His304-Ser305-
  Cys306) and the C-terminal catalytic Tyr337 are conserved, exactly as in the active
  enzymes Set1/Set2/Set5/SMYD2/SMYD3. In contrast, the two yeast SET proteins that are
  reported to be catalytically dead — **Set3 and Set4** — have the Asn-His replaced by
  Arg-Arg. On primary sequence SET6 therefore groups with the **active** methyltransferases,
  not with the pseudoenzymes. This independently reproduces the literature assertion below.
- SET-domain-restricted identity ranks Set5 first (closest yeast relative), consistent with
  the SMYD ortholog-pair literature.
- SET6 is Cys-rich (17 Cys, 4.6%) in three clusters (an N-terminal CxxC, an internal-insert
  cluster, and a C-terminal post-SET C-x-C...C), the expected SMYD-family zinc-knot/post-SET
  metal-binding architecture — consistent with the RCA zinc-ion-binding annotation.
  A separate canonical MYND zinc finger could not be confirmed (SET6 is 373 aa, shorter than
  Set5 at 526 aa).

### Literature: likely-active but substrate unknown
- The most authoritative statement is from the near-complete yeast methylation-network
  paper: of the yeast SET/7βS/SPOUT methyltransferases, only five are predicted to target
  proteins [PMID:37252976 "Only five methyltransferases are predicted to target proteins:
  Set3, Set4, Set6, Mtf1, and YNL092W."], and of the three plausibly-active ones **Set6 is
  singled out as the most likely genuine protein methyltransferase**: [PMID:37252976 "Of
  these three putative methyltransferases, the most likely protein methyltransferase is
  Set6, as the SET domain invariably methylates proteins."]. The Set3/Set4 contrast is
  explicit: [PMID:37252976 "This is because Set3 and Set4 appear to lack methyltransferase
  activity due to amino acid substitutions at key AdoMet-binding residues"].
- Same paper: SET domain enzymes are protein (not RNA/DNA/metabolite) methyltransferases:
  [PMID:37252976 "SET domain enzymes invariably methylate proteins"].
- Whatever Set6 methylates is not yet identified: [PMID:37252976 "If they are in fact
  protein methyltransferases, they are most likely to target as-yet undiscovered methylation
  sites"]. In Table 2 of that paper Set6 is listed as a putative protein/SET methyltransferase
  with **no assigned substrate and no disqualifying "Notes"** (unlike Set3/Set4, which carry
  active-site-substitution notes).

### The one experimental phenotype
- SET6 (YPL165C) appears in a chemogenomic (heterozygous-deletion) screen: it is "Involved
  in resistance to compounds that target ergosterol biosynthesis, including fenpropimorph,
  dyclonine, and alverine citrate" (UniProt FUNCTION, ECO:0000269|PubMed:14718668). UniProt
  itself hedges that, because deletion has no growth effect absent the compounds, SET6 "is
  more likely to be involved in compound availability" rather than in ergosterol biosynthesis
  per se. The primary paper [PMID:14718668] is a genome-wide small-molecule/deletion screen
  ("alverine citrate"); it is a fitness-profiling readout, not a molecular-function assay, so
  it does not establish a methyltransferase activity, substrate, or a defined biological
  process for SET6.

## What is NOT known (the knowledge gaps)

1. **Substrate** — no protein (histone or non-histone) methylation site attributable to SET6
   has ever been identified. The generic "histone methyltransferase" call is an
   IBA/family-transfer inference from a mixed SMYD donor set; Set5 acts on H4K5, H4K8,
   and H4K12 [PMID:31642774 "Set1, Set2, and Set5 are known to catalyze methylation
   at H3K4, H3K36 and H4K5, K8, and K12, respectively"] and mammalian SMYD proteins
   have both histone and non-histone targets, so a histone-specific MF is not defensible
   for SET6 itself.
2. **In-vivo (or in-vitro) activity** — SET6 has never been shown to transfer a methyl group
   to anything; competence is inferred only from sequence-conserved active-site residues.
   "Motif conservation is necessary but not sufficient for activity"
   (`file:yeast/SET6/SET6-bioinformatics/RESULTS.md`).
3. **Biological role** — deletion has no standalone growth phenotype; the only phenotype is
   drug-conditional fitness of uncertain mechanism. Subcellular localization is unmeasured:
   [PMID:31642774 "While the subcellular localization of Set6 is not yet known, Set5 is found
   in both the nucleus and cytoplasm [19], suggesting it is also likely to have non-histone
   substrates."]. The nucleus annotation is IBA family-transfer, not measured for SET6.

## Annotation-by-annotation reasoning (GOA, 7 annotations)

| # | Term | Evid | Ref | Decision | Rationale |
|---|------|------|-----|----------|-----------|
| 1 | GO:0016279 protein-lysine N-methyltransferase activity | IBA | GO_REF:0000033 | ACCEPT | Best-supported MF: intact SET/SMYD active site + literature calling Set6 the most-likely genuine protein KMT. Putative, but this is the safest core-function call. |
| 2 | GO:0042054 histone methyltransferase activity | IBA | GO_REF:0000033 | MARK_AS_OVER_ANNOTATED | Over-specific substrate class. Set5 supports the source-side histone call, but no histone substrate has been shown for Set6. The lysine-KMT MF (#1) is the defensible level. |
| 3 | GO:0005634 nucleus | IBA | GO_REF:0000033 | KEEP_AS_NON_CORE | Plausible by SMYD family transfer, but Set6 localization is explicitly unmeasured; keep as non-core, low confidence. |
| 4 | GO:0006338 chromatin remodeling | IEA (from GO:0042054) | GO_REF:0000108 | REMOVE | Inter-ontology inference chained off the over-annotated histone-MTase term (#2); no evidence Set6 remodels chromatin. Falls with its MF premise. |
| 5 | GO:0008270 zinc ion binding | RCA | PMID:30358795 | KEEP_AS_NON_CORE | Computational (zinc-proteome) prediction, corroborated by the Cys-rich SMYD zinc-knot/post-SET architecture in the bioinformatics analysis. Structural, non-core. |
| 6 | GO:0005575 cellular_component (root) | ND | GO_REF:0000015 | ACCEPT | Root/ND placeholder; accept as-is per GO convention. |
| 7 | GO:0008150 biological_process (root) | ND | GO_REF:0000015 | ACCEPT | Root/ND placeholder; accept as-is per GO convention. |

## Reference triage

- PMID:37252976 (Hamey & Wilkins, PNAS 2023, near-complete yeast methylation network) —
  HIGH; full text; directly adjudicates Set6 as the most-likely genuine yeast protein KMT
  with unknown substrate. VERIFIED.
- PMID:31642774 (Jethmalani & Green, review) — HIGH; SMYD homology, histone/non-histone
  substrate range, unmeasured localization. VERIFIED (full text).
- PMID:31685550 (Jaiswal et al., Set5 SMYD paper) — MEDIUM; establishes Set5/Set6 as the two
  yeast SMYDs (context/paralog). VERIFIED (abstract).
- PMID:30358795 (Wang et al., yeast zinc proteome) — MEDIUM; source of the RCA zinc-binding
  annotation. VERIFIED (abstract; this is the RCA support).
- PMID:14718668 (Giaever et al., chemogenomic profiling) — LOW; source of the only phenotype
  (drug-conditional fitness); does not define molecular function. VERIFIED (abstract).
- file:yeast/SET6/SET6-bioinformatics/RESULTS.md — HIGH; reproducible SET-domain integrity /
  SMYD-family / zinc-architecture analysis.
- GO_REF:0000015 / 0000033 / 0000108 — pipeline references (ND / IBA / inter-ontology IEA).

## Deep research

`just deep-research-falcon yeast SET6 --fallback perplexity-lite` was attempted but timed
out (no report produced); per project policy no fabricated deep-research file was written.
These notes are the manual research journal instead.

## 2026-09-29 IBA re-review

- Re-read the GOA IBA rows against `interpro/panther/PTHR12197/PTHR12197-paint.tsv`.
  All three PAINT rows descend from `PANTHER:PTN008534456`.
- Added explicit `propagation_review` metadata to the accepted
  `GO:0016279 protein-lysine N-methyltransferase activity` IBA and the non-core
  `GO:0005634 nucleus` IBA. The already-reviewed `GO:0042054 histone methyltransferase
  activity` over-propagation was left as a substrate-scoping problem on the same PTN node.
- Promoted the broad lysine-methyltransferase IBA from `KEEP_AS_NON_CORE` to `ACCEPT`
  because it is the only plausible SET6 enzymatic activity and the broad, family-consistent
  term avoids the unsupported histone-specific substrate. It remains explicitly putative in
  the summary, reason, and knowledge gaps.
- Removed structural `GO:0008270 zinc ion binding` from `core_functions`. It is retained as
  a non-core RCA annotation, but its role is to support the SMYD fold rather than to define a
  standalone evolved activity.
- Searched PubMed for 2023-2026 `SET6`/`YPL165C`/`Set6` yeast papers and found no newer
  direct SET6 publication beyond the already-cached Hamey and Wilkins 2023 methylation-network
  synthesis.

## 2026-10-01 current-GOA refresh

- Refreshed UniProt/GOA for SET6. The live GOA snapshot still has seven rows and still
  carries three IBAs at `PANTHER:PTN008534456`: broad `GO:0016279` lysine KMT,
  over-specific `GO:0042054` histone methyltransferase, and non-core `GO:0005634`
  nucleus.
- Re-read the cached PAINT row and current web/PubMed-facing results for
  `SET6`/`YPL165C`/`Set6`; no newer direct SET6 activity, substrate, or localization paper
  superseded the 2023 Hamey/Wilkins synthesis.
- Kept the existing biological calls intact, added current `supporting_entities` from live
  GOA, normalized the accepted broad-KMT and non-core nucleus IBA `source_entities` to the
  PTN node, and kept extant Set5 and SMYD donors in `supporting_entities`.

## 2026-10-05 reviewer follow-up

- Restored Set5/YHR207C as an explicit `SUPPORTS_SOURCE_BUT_NOT_TARGET` source for
  the over-specific `GO:0042054 histone methyltransferase activity` IBA, and relabeled
  the PTN008534456 histone source the same way rather than `NOT_RELEVANT`.
- Reworded the histone-MTase rationale away from "parent" terminology because
  `GO:0016279 protein-lysine N-methyltransferase activity` is the broader lysine-KMT
  term, not a strict parent of every histone methyltransferase.
- Reclassified the `GO:0006338 chromatin remodeling` IEA propagation failure as a
  circular/redundant evidence chain from the over-specific `GO:0042054` MF premise.

## 2026-11-25 validation fix

- Corrected the `taxon.label` from `Saccharomyces cerevisiae` to
  `Saccharomyces cerevisiae S288C`, the label NCBITaxon:559292 actually carries
  (checked against NCBITaxon via OLS). This was a blocking `just validate`
  error; nothing else in the review changed.
- Still open: `just validate` warns that both ND rows (`GO:0005575` and
  `GO:0008150`, `GO_REF:0000015`) are ACCEPTed without evidence that the
  literature was searched, and neither carries a `review.nd_case`. Per
  `projects/NO_DATA.md` the aspect-specific case and any matching BIOLOGY
  knowledge gap are a curation judgement for a gene this dark, so they are
  left for the reviewer rather than guessed at here.

## ND literature-search citations (2026-11-06)

- existing_annotations[6], GO:0008150 biological_process (ND, GO_REF:0000015), ACCEPT: the ND may be stale. These notes cite PMID:14718668, a chemogenomic heterozygous-deletion screen that UniProt curates (ECO:0000269) as SET6 being "Involved in resistance to compounds that target ergosterol biosynthesis, including fenpropimorph, dyclonine, and alverine citrate". That is a loss-of-function phenotype for this gene product in S. cerevisiae tied to a drug response, so a curator should decide whether it supports a BP annotation. UniProt itself suggests the effect may reflect compound availability. The review action was left unchanged.

## 2026-11-25 merge with main

- Merged `main` into this branch to clear merge conflicts. In `SET6-ai-review.yaml`
  all four conflicts were the same prose on both sides, with `main` additionally
  carrying the 2026-11-06 ND citation pass, so `main`'s side was taken in each
  case: the reflowed `description`, the reflowed bioinformatics `review_notes`
  plus the `file:yeast/SET6/SET6-notes.md` reference entry, the `GO:0005575` ND
  `supported_by` quote from these notes, and the `GO:0008150` ND possibly-stale
  flag. Nothing from this branch's review was dropped.
- This supersedes the "Still open" bullet above: the cellular-component ND now
  cites the recorded literature search, and the biological-process ND carries the
  possibly-stale flag from the 2026-11-06 pass. Choosing `review.nd_case` values
  remains a reviewer judgement and is still untouched here.
- The project tracking files under `projects/IBA_REVIEW/rereview-2026-09-20/`
  conflicted only because this branch's copies predate later waves. `main`'s newer
  copies were kept and this branch's SET6 contribution re-applied: the SET6 row in
  `progress.tsv`, the matching `reviewed`/`unreviewed` counts in `progress.json`,
  and the SET6 entry in `source-preservation-check.json` (same `baseline_commit`
  on both sides).

## 2026-12-09 shepherd follow-up

Closes the one blocking item from the 2026-11-25 review: `status: COMPLETE` was
incompatible with a `GO:0008150` ND row whose own `reason` said "A curator should
check it before this ACCEPT stands", which was also the file's last `just validate`
warning (`nd_policy`: ND ACCEPTed without evidence that the literature was searched).

- **`GO:0008150` (BP) ND.** Adjudicated the one candidate the 2026-11-06 pass raised
  instead of deferring it. PMID:14718668 is a genome-wide chemogenomic screen whose
  readout is inhibition of proliferation across heterozygous deletion strains, so it
  assigns no process to SET6, and UniProt's own curation of the hit notes the effect
  may reflect compound availability. Drug-conditional fitness of uncertain mechanism
  is a phenotype, not a biological process the gene product performs, so no literature
  on SET6 in *S. cerevisiae* identifies a BP and the ND follows the evidence-code
  guideline. Set `nd_case: TRUE_GAP` and cited both the paper and the notes' BP-aspect
  search result in `supported_by`. The `ACCEPT` is unchanged; what changed is that it
  now rests on a stated judgement rather than on an open question.
- **`GO:0005575` (CC) ND.** Same judgement one aspect over, as the reviewer noted.
  Set `nd_case: TRUE_GAP` and added PMID:31642774 beside the existing notes quote —
  that paper states Set6's localization is not yet known, and the `GO:0005634` nucleus
  row this review keeps is an IBA family transfer rather than a measurement on SET6.
- **Split the bundled knowledge gap** so each ND has a matching `dark_aspect`, which
  is what `nd_case: TRUE_GAP` requires. The old `knowledge_gaps[2]` covered "the
  biological role and subcellular localization" under a single `BP_DARK`; these are
  two independent unknowns closed by different experiments, so they are now a
  `BP_DARK` gap (phenotypic profiling) and a `CC_DARK` gap (tagging plus
  fractionation), each pointing at the ND row that records it. Both were already
  `gap_kind: [BIOLOGY]` and remain so — localization here is unmeasured, not merely
  uncurated, so it passes the wet-lab test.

No action changed, so the sidecar's action tally (ACCEPT 3 / KEEP_AS_NON_CORE 2 /
MARK_AS_OVER_ANNOTATED 1 / REMOVE 1) still reconciles; the sidecar records only the
IBA rows, so the ND rows have nothing to mirror there. `just validate yeast SET6`
now passes with no warnings, so `status: COMPLETE` is supportable.
