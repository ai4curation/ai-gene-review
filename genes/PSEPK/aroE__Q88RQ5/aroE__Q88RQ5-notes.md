# aroE / PP_0074 (Q88RQ5) — curation notes

## Why this file exists

Created during the 2026-12-25 re-review of the four PTHR21089 *P. putida* gene reviews
that had no history record. The batch's Asta deep-research job for this gene returned
nothing usable (see below), so this file records the provenance actually used.

## Sources used

1. `genes/PSEPK/aroE__Q88RQ5/aroE__Q88RQ5-goa.tsv` — 6 annotations, all IEA. No
   experimental GO annotation exists for this protein, and there are **no IBA rows**, so
   `just phylo PSEPK aroE__Q88RQ5` writes nothing ("no IBA rows; nothing written") and
   there is no `-phylo.yaml` to cite. Family-level tree evidence is cited from
   `interpro/panther/PTHR21089/PTHR21089-tree-nodes.yaml` instead.
2. `genes/PSEPK/aroE__Q88RQ5/aroE__Q88RQ5-uniprot.txt` — the UniProt record.
3. `interpro/panther/PTHR21089/` — family review, PAINT slice, tree nodes, member inventory.
4. `publications/PMID_41029715.md` (full text), `PMID_25524738.md` (abstract).
5. The release-pinned PANTHER 19.0 tree in `.cache/panther_release/` for the TreeGrafter
   graft points (not a committed file; recorded as prose, never cited as `supporting_text`).

The Asta file `aroE__Q88RQ5-deep-research-asta.md` is retrieval-only and its twenty papers
are about database and bioinformatics infrastructure (LIPID MAPS, avian immunome databases
and the like) — none concerns this protein, the shikimate dehydrogenase family or
*P. putida*. It is recorded in `references` with `relevance: NONE` so the null result is on
the record, and it is deliberately not cited by any annotation. The validator's
"No annotations reference available deep research files" warning is therefore expected and
should not be silenced by manufacturing a citation.

## Key evidence: this is the AroE-class paralog of KT2440

KT2440 has five PTHR21089 proteins. Four independent lines agree that PP_0074 is the one
that is AroE:

- `DR NCBIfam; TIGR00507; aroE; 1.` — NCBI's **equivalog-level** HMM for *aroE*, not a
  broad family signature. None of the other four paralogs matches it.
- Complete AroE domain architecture: `PF08501` (shikimate-binding N-terminal) +
  `PF01488` (quinate/shikimate 5-dehydrogenase) + `PF18317` (SDH C-terminal). PP_2406,
  PP_2608 and PP_3768 carry only PF08501.
- `DR PDB; 4OMU; X-ray; 1.65 A; A/B=1-274.`, deposited as "Crystal structure of shikimate
  dehydrogenase (AroE) from Pseudomonas putida". `PE 1: Evidence at protein level`.
- Tree position. The GOA TreeGrafter rows cite PANTHER node PTN002326172, which in the
  PANTHER 19.0 tree is the leaf of the **reviewed *P. aeruginosa* AroE P43904**, inside the
  Gammaproteobacteria AroE clade PTN000472516 that also holds *E. coli* AroE P15770 — one of
  the two seeds of the PAINT chorismate IBD. PP_0074 is thus squarely inside the clade that
  assertion was meant for.

Note the HAMAP `CC CAUTION: Lacks conserved residue(s) required for the propagation of
feature annotation.` on this record. It is on the PP_2406 and PP_3002 records too, so it
does not single this paralog out; the catalytic lysine the rule names (ACT_SITE 64) is
present, and the NADP-discriminating basic residues of the 150..155 binding stretch are
there. It is recorded but not treated as a reason to doubt the class assignment, which
rests on the equivalog HMM and the structure rather than on rule-propagated features.

## Changes made in the re-review

| row | before | after |
|---|---|---|
| `GO:0004764` | ACCEPT, "consistent with InterPro/HAMAP evidence" | ACCEPT, with the equivalog-HMM / domain-architecture / structure / tree argument and real UniProt quotes |
| `GO:0005829` cytosol | ACCEPT | ACCEPT (unchanged; reason now states the prokaryote exception explicitly) |
| `GO:0009423` | ACCEPT | ACCEPT (unchanged; reason now ties it to the seeds' clade) |
| `GO:0016491` | MARK_AS_OVER_ANNOTATED | **TOO_GENERAL** |
| `GO:0019632` | KEEP_AS_NON_CORE, "less precise than chorismate biosynthetic process" | KEEP_AS_NON_CORE, reason corrected |
| `GO:0050661` | ACCEPT | ACCEPT (unchanged; reason now contrasts with PP_2608's NAD preference) |

Two of those need justifying.

**`GO:0016491` → TOO_GENERAL.** The previous `MARK_AS_OVER_ANNOTATED` says the annotation
overstates the protein's activity; in fact it understates it, and the enum's
`TOO_GENERAL` — "true of the gene but uninformative, because a more specific term asserted
elsewhere in this review already entails it" — is exactly the case. Confirmed against the
GO snapshot that `GO:0016491` is on the `rdfs:subClassOf` ancestor path of `GO:0004764`.
Not MODIFY: under the 2026-11-14 maintainer ruling the bar for MODIFY is *this row's own
evidence*, and this row's evidence is a generic ARBA oxidoreductase association
(`ARBA:ARBA00028747`), which supports only the general term. The sibling PP_3002 review
already uses TOO_GENERAL for the identical row, so this also brings the paralogs into line.

**`GO:0019632` reason.** The previous reason, "less precise than chorismate biosynthetic
process", is ontologically wrong: checked against the GO snapshot, `GO:0019632` is **not**
on the ancestor path of `GO:0009423`. GO defines it as "The chemical reactions and pathways
involving shikimate", a direction-neutral chemistry-level claim that stands beside the
pathway claim rather than above it. So it is not a general/specific pair MODIFY could
resolve. The action is unchanged; only the reason is.

## What was not changed, and why

`PMID:41029715` (pABA engineering) was cited in `core_functions.supported_by` with no quote
in the previous revision. It over-expresses "aroE ... amplified from genomic DNA of
P. putida KT2440" and finds the step flux-controlling, but **no `PP_` locus tag appears
anywhere in the full text**, so it cannot identify which paralog was cloned. It is kept in
`references` with a finding and a `reference_review` saying so, and removed from
`supported_by`.

## Open questions

- Whether PP_0074 alone carries the biosynthetic flux. Nothing here is a deletion
  experiment; the class assignment says which paralog *is* AroE, not that the others
  contribute nothing.
