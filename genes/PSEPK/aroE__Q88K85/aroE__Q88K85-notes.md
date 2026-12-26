# aroE / PP_2406 (Q88K85) — curation notes

## Why this file exists

Created during the 2026-12-25 re-review of the four PTHR21089 *P. putida* gene reviews
that had no history record. The Asta deep-research file for this gene is retrieval-only
and returned nothing on target, so this file records the provenance actually used.

## Sources used

1. `genes/PSEPK/aroE__Q88K85/aroE__Q88K85-goa.tsv` — 6 annotations, all IEA; no
   experimental GO annotation and **no IBA rows**, so `just phylo PSEPK aroE__Q88K85`
   writes nothing and there is no `-phylo.yaml`. Family-level tree evidence is cited from
   `interpro/panther/PTHR21089/PTHR21089-tree-nodes.yaml`.
2. `genes/PSEPK/aroE__Q88K85/aroE__Q88K85-uniprot.txt`.
3. `interpro/panther/PTHR21089/` and the release-pinned PANTHER 19.0 tree in
   `.cache/panther_release/`.
4. `publications/PMID_21846128.md`, `PMID_25524738.md` (both abstract-only),
   `PMID_41029715.md` (full text).

`aroE__Q88K85-deep-research-asta.md` returned twenty papers about database and
bioinformatics infrastructure, none about this protein, the family or *P. putida*. It is
listed in `references` with `relevance: NONE` and cited by no annotation; the validator's
deep-research warning is expected.

## The question this review turns on

Is PP_2406 the biosynthetic shikimate dehydrogenase of KT2440, or an aroE-like paralog of
some other role? UniProt names it `aroE` and HAMAP applied the AroE rule MF_00222, which is
why the previous revision took chorismate biosynthesis as a **core** process. Five
observations say the rule match is the weakest kind of evidence for that:

1. **No equivalog signature.** PP_0074 matches `TIGR00507` (`aroE`), NCBI's equivalog-level
   HMM. PP_2406 does not; its NCBIfam hits are the broader `PRK00258.3-3` and `PRK12549.1`.
2. **Truncated AroE architecture.** PP_2406 has `PF08501` only. PP_0074 adds `PF01488` and
   `PF18317`, and carries `IPR011342` (Shikimate_DH) and `IPR041121` (SDH_C), none of which
   PP_2406 has.
3. **HAMAP's own caution**: `CC CAUTION: Lacks conserved residue(s) required for the
   propagation of feature annotation.` (The same caution sits on PP_0074 and PP_3002, so it
   is corroborating rather than decisive.) **It is not about the catalytic dyad.** The record
   does not say which residues HAMAP is unhappy about, so it was checked directly against the
   sequence with `ai-gene-review sequence-read residues`:

   ```
   $ uv run ai-gene-review sequence-read residues PSEPK aroE__Q88K85 K74 D110
   - Residue 74 of UniProtKB:Q88K85 (sequence version 1) is K; claimed K: matches the
     sequence. UniProt features: DOMAIN 10-97 (Shikimate dehydrogenase substrate binding
     N-terminal); ACT_SITE 74 (Proton acceptor).
   - Residue 110 of UniProtKB:Q88K85 (sequence version 1) is D; claimed D: matches the
     sequence. UniProt features: BINDING 110.
   ```

   Both halves of the lysine-aspartate pair that [PMID:21846128] reports as invariant across
   the family are present: Lys74, which HAMAP itself annotates as the proton acceptor, and
   Asp110, which carries a shikimate `BINDING` feature. The equivalent pair in PP_0074 is
   Lys64 / Asp101, checked the same way. So whatever the caution refers to, it is not the
   catalytic machinery the `GO:0004764` ACCEPT rests on, and the caution supports no
   pseudoenzyme reading of this paralog. Recorded here rather than in the review because a
   sequence read never justifies an annotation action on its own; it closes a possible
   objection rather than establishing anything new.
4. **CATH functional family**: `DR FunFam; 3.40.50.720:FF:000086; Quinate/shikimate
   dehydrogenase; 1.`, whereas PP_0074's two FunFams are both named "Shikimate dehydrogenase
   (NADP(+))".
5. **Gene neighbourhood.** PP_2406 lies immediately beside `PP_2407`, which is **aroQ2**, a
   reviewed Swiss-Prot type II 3-dehydroquinate dehydratase (`genes/PSEPK/aroQ2/`). A
   dehydroquinase/dehydrogenase pair is the arrangement of the shikimate pathway *and* of
   quinate/shikimate catabolism running the other way. `PP_3002`/`PP_3003` form the same
   pair. The module already records this.

There is also an automatic (ARBA) pathway line on the record placing it in the quinate route
of 3,4-dihydroxybenzoate biosynthesis (`CC PATHWAY: Aromatic compound metabolism;
3,4-dihydroxybenzoate biosynthesis; 3-dehydroquinate from D-quinate (NAD(+) route).
{ECO:0000256|ARBA:ARBA00060613}`), absent from the PP_0074 record. It is discussed in the
chorismate row's `reason` but deliberately **not** quoted as `supported_by`: ARBA-only text
is an unvetted prediction, and citing one prediction to argue against another is circular.

## Tree position, and why it is not pushed further than it goes

The GOA TreeGrafter rows cite PANTHER node PTN002721176. In the PANTHER 19.0 tree that is
the leaf of **Q9I6P4, *P. aeruginosa* `aroE` PA0244** — a second, unreviewed *aroE*-named
entry distinct from the reviewed *P. aeruginosa* AroE P43904 that PP_0074 grafts onto. Both
*Pseudomonas* copies therefore have counterparts in *P. aeruginosa*, on opposite sides of
the duplication PTN002721169: PP_0074 in the AroE subtree PTN007685418 (with *E. coli* AroE,
a PAINT chorismate seed), PP_2406 in PTN002721177. PP_2608/RifI2's graft node PTN001078614
is a sister child of PTN002721177, so PP_2406 is RifI2's closest relative among the KT2440
paralogs.

**That last point is suggestive and was not allowed to decide anything.** PTN002721177 also
contains the reviewed *sole* AroE enzymes of *Helicobacter pylori* (P56119) and *Geobacter
sulfurreducens* (Q74D29) — organisms with one copy, where the enzyme must be biosynthetic.
The clade therefore carries genuine AroE function, and the "duplication" at PTN002721169
implies losses across proteobacterial classes that may be a reconciliation artefact. So the
tree is recorded as a reason **not to call PP_2406 the organism's AroE**, not as evidence
that it is RifI-class or catabolic. These graft points come from the release-pinned PANTHER
sqlite, not from a committed file, so they appear in prose only and are never cited as
`supporting_text`.

## Changes made

| row | before | after |
|---|---|---|
| `GO:0004764` | ACCEPT | ACCEPT (kept; reason rebuilt on the family's shared catalytic dyad) |
| `GO:0005829` cytosol | ACCEPT | ACCEPT (prokaryote exception stated) |
| `GO:0009423` | **ACCEPT** (core) | **KEEP_AS_NON_CORE** |
| `GO:0016491` | MARK_AS_OVER_ANNOTATED | **TOO_GENERAL** |
| `GO:0019632` | KEEP_AS_NON_CORE, "less precise than chorismate biosynthetic process" | KEEP_AS_NON_CORE, reason corrected |
| `GO:0050661` | ACCEPT | ACCEPT (caveat added: cofactor is rule-propagated, not measured) |
| `core_functions` | `directly_involved_in: GO:0009423` | removed; molecular function only |

**Why KEEP_AS_NON_CORE and not REMOVE or MARK_AS_OVER_ANNOTATED.** PP_2406 *is* inside the
clade the PAINT chorismate seeds span, it has the catalytic machinery, and a contribution to
the biosynthetic step is plausible; nothing contradicts the term. What the evidence does not
support is treating it as the gene's core process when a paralog with equivalog-level
evidence and a solved AroE structure exists in the same genome. That is the definition of
`KEEP_AS_NON_CORE`. It also matches how the already-revisited sibling review of the
Ael1-class PP_3002 handles the identical row.

**`GO:0016491` → TOO_GENERAL** and **the `GO:0019632` reason**: same reasoning as for
PP_0074; see `aroE__Q88RQ5-notes.md`. Briefly, `GO:0016491` is a verified ancestor of
`GO:0004764` so the term is uninformative rather than over-reaching, and `GO:0019632` is
verified *not* to be an ancestor of `GO:0009423`, so "less precise than" was wrong.

**`PMID:41029715`** was dropped from `core_functions.supported_by` (where it had no quote):
its full text contains no `PP_` locus tag and so cannot say which paralog was cloned. It is
kept in `references` with that finding recorded.

## Open questions

- Direction and cofactor. Both are rule-propagated here. The nearest characterised paralog,
  PP_2608/RifI2, prefers NAD(+); PP_3768's class is strictly NADP(+)-dependent. PP_2406's own
  preference has never been measured.
- Whether the PP_2406/PP_2407 pair is a catabolic unit. The arrangement suggests it; no
  expression, deletion or growth data was found either way.
