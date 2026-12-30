---
title: "Where the ARO→GO mapping should live, and how it tracks ARO releases"
---

# Where the ARO→GO mapping should live, and how it tracks ARO releases

A short options note for a call with the CARD team. Part of the
[Antimicrobial Resistance project](../ANTIMICROBIAL_RESISTANCE.md); the mapping itself is
[`aro2go.sssom.yaml`](aro2go.sssom.yaml) and its curator view is [aro2go.html](aro2go.html).

## Where things stand

- The mapping is an SSSOM mapping set: 46 GO rows and 20 recorded GO gaps over CARD 4.0.2. With
  propagation it gives a GO term to 342 of the 595 families in CARD's *AMR Gene Family* category,
  records a GO gap for 23 more, and lists the other 230 with a reason
  ([coverage report](FAMILY_COVERAGE.md)).
- Release sync already works here as a check, not yet as a schedule. The mapping is pinned to one
  CARD release (`aro_release.yaml`). `just check-aro-latest` fetches CARD's newest release and fails
  when CARD has released past the pin, on label drift, on ids missing from the release, and on any AMR
  gene family that is neither mapped nor triaged. That check is how the two relabellings the CARD
  team pointed out (ARO:3000560, ARO:3000202) would have been caught. It also
  found that 18 ids listed as AMR gene families in `aro_categories.tsv` are absent from the
  `aro.obo` of the same release.
- Applying the mapping to UniProt's 4,182 CARD-cross-referenced entries gives 1,784 candidate GO
  annotations ([annotation-gain report](ANNOTATION_GAIN.md)). Nothing has been sent to GO.

## Two routes into GO: Rhea for enzymes, aro2go for everything

Most CARD enzymes already reach GO without aro2go. UniProt curates Rhea reactions (and EC numbers) on
the entries, and GO's `rhea2go`/`ec2go` turn them into molecular-function annotations, as they do for
MphA/B. Measured on 2026-12-14 (`just rhea-coverage`; UniProt 2026_04, GO rhea2go `releases/2026-07-26`):

- 3,441 of the 4,182 CARD-cross-referenced entries (82%) have a Rhea reaction, and for 3,385 (81%)
  every reaction maps to a GO term.
- 52 Rhea reactions on CARD entries have no GO term, led by aadA spectinomycin adenylylation
  (RHEA:63228, 16 entries), Rmt G1405 methylation (RHEA:42772, 11), Cfr (RHEA:42632, 6), the
  GTP-dependent Mph reactions, Tet(X) and the tetracycline destructases, Rox/Iri, MCR-1/2, KamB/NpmA,
  Sat and Knt. Tet(X) Q06DK7 has RHEA:50004 and EC 1.14.13.231 and still gets only the generic
  monooxygenase term. Each now has a drafted GO term request (or an xref request on an existing term)
  that names the Rhea reaction ([GO_TERM_REQUESTS.md](GO_TERM_REQUESTS.md)); a new GO term with the Rhea
  xref closes the gap for every UniProt entry that already has the reaction.
- 741 entries (18%) have no Rhea reaction, 622 of them unreviewed. Most are not enzymes (efflux pumps,
  Qnr, Tet ribosomal protection proteins, regulators). The enzymes among them carry partial EC numbers
  (FosB, Erm, AAC(2'), Vat, VanY, EptA, MyrA, the MBLs and AAC(6') variants). Some of these are
  UniProt-side gaps: AAC(2')-Ic lacks the EC 2.3.1.59 / RHEA:24516 that GO's `GO:0047921` already
  carries.
- A Rhea reaction on an entry does not guarantee the annotation: 418 of the aro2go candidates are terms
  the entry's own Rhea or EC already gives through rhea2go/ec2go but that UniProt does not show (mostly
  unreviewed beta-lactamases with RHEA:20401).

aro2go is kept complete even where it repeats rhea2go, because it is the only route for what Rhea
cannot express: non-enzymatic mechanisms (efflux, target protection, reduced permeability), every
biological-process term (it gives a BP to 4,176 entries; rhea2go and ec2go give MF only), and enzymes
without a Rhea reaction. It gives a molecular-function term that rhea2go/ec2go do not entail to 343
entries: the only MF for 289, a more specific MF for 36, and a different MF for 18. Those 18 are worth
checking in both directions. ARO files ugd, ArnA and PmrF under "pmr phosphoethanolamine transferase",
so they inherit a PEtN-transferase term, and erm(32) (RlmAII, Q9S1M6) sits under the Erm A2058 family
while Rhea says it methylates G748. In the other direction, Rhea gives D-Ala-D-Lac/D-Ser ligases the
generic D-Ala-D-Ala ligase reaction.

## Question 1: where the curated mapping lives

| Option | For | Against |
|---|---|---|
| **A. In the ARO repository** (an SSSOM file released with ARO) | The subject side changes only when ARO changes, so the people who rename, split and obsolete ARO terms keep the mapping in step in the same release. CARD's curators know the family membership questions (FosA vs FosB, ddl variants under Van ligase) better than anyone. The mapping is versioned and cited with the ARO release. | CARD takes on watching GO for obsoletions and merges, and reviewing GO-side changes it did not ask for. |
| **B. In GO, next to the other external2go mappings** (ec2go, interpro2go, rhea2go, …) | GO already distributes these files and the annotation pipelines know how to read them. GO editors maintain the object side and would make the new terms. | GO editors would have to track ARO releases and family membership, which they do not curate. The external2go format carries no confidence, justification or no-match rows, which this mapping depends on. |
| **C. Stay in ai-gene-review** | Fastest to change; the checks, coverage report and gain report already run here. | Neither community owns it, nothing downstream reads it, and its future depends on this project. |

## Question 2: keeping it in step with ARO (and GO) releases

Whichever repository hosts the file, the same three checks should run there on every ARO release
and on a schedule against GO:

1. **ARO drift**: every subject id is live in the new release and its label matches. This is
   `just check-aro-latest` today, comparing CARD's newest release against the pin (`aro_release.yaml`).
2. **Coverage**: every AMR gene family is mapped, covered by a mapped ancestor, recorded as a GO gap,
   or listed with a reason. New families then show up as a failing check, not as silent gaps.
3. **GO drift**: every object id is live and its label matches, and gap rows are re-tested when GO
   adds terms. This is how the D-Ala-D-Lac gap closed in this round (GO:0160220 now exists).

Each release of the mapping records the ARO release it was checked against
(`subject_source_version`) and the GO release (`object_source_version`).

## Question 3: how propagated annotations would reach GO

| Route | What it involves |
|---|---|
| **0. Rhea2GO, which already runs** | For enzymes, the fastest route is the one that exists: UniProt curates the Rhea reaction, GO adds a term with that Rhea xref, and the existing Rhea2GO pipeline annotates every entry carrying the reaction. This needs only the GO term requests and, for entries without a reaction, Rhea curation at UniProt. It cannot carry mechanisms, processes, or non-enzymes. |
| **I. An IEA pipeline at UniProt-GOA with its own GO_REF**, like InterPro2GO or Rhea2GO | UniProt already cross-references CARD on these entries, so the join is deterministic. GOA would need to agree to run it and to which predicates and confidence levels to use (for example, `enables` rows at ≥0.85 only). Where an entry's Rhea already gives the same or a more specific MF, the aro2go row is redundant but harmless; GOA's own redundancy filtering would drop it. |
| **II. Through PAN-GO / PAINT** | The mapping could inform which PANTHER nodes carry AMR activities, but PAINT works from experimental annotations of family members, not from external mappings, so this is evidence for curators, not a pipeline. |
| **III. CARD submits annotations itself** (a GAF from CARD as a contributing group) | Most control for CARD, but makes CARD a GO annotation provider, with GAF production and evidence-code obligations. |

## Recommendation

**Routes 0 and I together, with option A.** Enzyme activities should reach GO through Rhea: file the GO
term requests with their Rhea xrefs, and ask UniProt to curate Rhea reactions on the reviewed enzymes that
lack them. Alongside that, keep the canonical SSSOM file in the ARO repository, released with each
ARO release, with the three checks above running in that repository's CI. Ask GO to take the
released file as an external mapping and ask UniProt-GOA to apply it through an IEA pipeline with
its own GO_REF, starting with the `enables` rows at confidence ≥0.85 and leaving `related match`
rows as curator leads. aro2go stays complete, including rows that repeat rhea2go, because it is the
only route for non-enzymatic mechanisms, biological-process terms and entries without a Rhea reaction. The ARO side changes most often, and route I reuses the machinery GO already
runs for InterPro2GO and Rhea2GO. Until CARD is ready to take the file, ai-gene-review keeps
maintaining it with the same checks, and the handover is moving the file and its check script.

## For the call

- Would CARD host the file in the ARO repository, and who would review GO-side changes?
- Should the mapping cover individual determinants (for example Tet(A)-type MFS pumps to
  `GO:0015520`) or stay at family level?
- The 18 AMR gene family ids absent from `aro.obo`, and CrcB under the MATE family node (ARO
  describes it as a Camphor Resistance Protein family member): are these known?
- ARO:3001298 'TlrA-like 23S rRNA methyltransferase' sits under the G748 N1-methyltransferase node,
  but the published tlrA of *S. fradiae* is ermSF (A2058), and its member EmtA methylates G2470
  (PMID:11580839). Should the node be renamed, and EmtA moved?
- Would CARD co-sign the GO term requests in [GO_TERM_REQUESTS.md](GO_TERM_REQUESTS.md), including the
  ten added from the Rhea analysis?
- The CARD-reviewed row ARO:3004112 → `GO:0043838` points at the EptB outer-Kdo term; MCR and EptA
  modify lipid A phosphates (EC 2.7.8.43). We have drafted a lipid A term and flagged the row.
- ugd, ArnA and PmrF are `is_a` "pmr phosphoethanolamine transferase" in ARO, but they are
  aminoarabinose-pathway enzymes; should they move? And erm(32) (RlmAII) under Erm-like A2058
  methyltransferases, when its Rhea reaction is G748 N1-methylation?
