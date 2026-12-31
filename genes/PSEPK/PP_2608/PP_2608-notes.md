# PP_2608 (Q88JP1, RifI2) — curation notes

## Why this file exists

The batch's OpenScientist deep-research job for PP_2608 was still `RUNNING` when the
review was written, so unlike its siblings in this batch there is no
`PP_2608-deep-research-asta.md`. This file records the provenance actually used, so
the review is self-documenting if that job lands late.

## Sources used

1. `genes/PSEPK/PP_2608/PP_2608-goa.tsv` — 5 annotations, all IEA
   (`GO_REF:0000118` TreeGrafter, `GO_REF:0000120` combined IEA). No experimental
   GO annotation exists for this protein.
2. `genes/PSEPK/PP_2608/PP_2608-uniprot.txt` — the UniProt record, including the
   PDB:4K28 structure cross-reference and its ligand features.
3. `publications/PMID_23142411.md` — the primary characterization paper. **Note:
   `full_text_available: false`; this is the abstract only.**

## Key evidence

The protein is RifI2, a divergent member of the shikimate dehydrogenase (SDH)
structural family, kinetically distinct from the canonical biosynthetic AroE:

- [source: PMID:23142411 "RifI2 exhibits much lower activity using shikimate as a substrate than AroE, and a strong preference for NAD(+) instead of NADP(+) as a cofactor."]
- [source: PMID:23142411 "Moreover, the enzyme has only trace activity using quinate, unlike YdiB."] — so it is not the quinate-catabolic family member either.
- [source: PMID:23142411 "Here, we have determined the crystal structure of an SDH homolog belonging to the RifI class, a group of enzymes with proposed roles in antibiotic biosynthesis."]
- [source: file:PSEPK/PP_2608/PP_2608-uniprot.txt "X-RAY CRYSTALLOGRAPHY (2.15 ANGSTROMS) IN COMPLEX WITH MN(2+) AND NAD(+)."] — PDB:4K28.

## Curation reasoning

- **Cofactor corrected, not removed.** `GO:0004764` shikimate 3-dehydrogenase (NADP+)
  is MODIFY → `GO:0052734` (NAD+): the shikimate substrate component is measured, the
  NADP-specific cofactor is contradicted by the kinetics and by the NAD(+)-bound
  structure.
- **`GO:0009423` chorismate biosynthetic process → REMOVE.** The paper establishes no
  physiological pathway role, and KT2440 separately encodes canonical AroE-family
  candidates (PP_0074, PP_2406, PP_3002, PP_3768), so the pathway assignment is a
  paralog-level inference.
- **`GO:0019632` shikimate metabolic process → MARK_AS_OVER_ANNOTATED, not REMOVE.**
  Revised on review feedback. `GO:0019632` is defined direction-neutrally ("The
  chemical reactions and pathways involving shikimate", verified in GO via OLS) and
  carries none of the biosynthetic commitment that makes the `GO:0009423` removal
  correct. Removing it while accepting `GO:0052734` as the core molecular function
  would be internally inconsistent — accepting "acts on shikimate" as the MF and
  denying it as a process. `MARK_AS_OVER_ANNOTATED` records the real problem instead:
  the only measured turnover is low-efficiency and in vitro, and the physiological
  direction is unresolved.

## Open questions

- Physiological substrate is unknown — low shikimate, trace quinate activity.
- Whether the three Mn(2+) sites in 4K28 (`FT BINDING` 34/155/166,
  `ECO:0007829|PDB:4K28`) are a functional metal site or crystallization-derived. The
  cached abstract does not mention metal, SDH-family dehydrogenases are not classically
  metal-dependent, and GOA carries no metal-binding annotation — so no metal-binding
  term is proposed here. Raised as a `suggested_question` instead.

---

## Re-review, 2026-12-25

PP_2608 was re-reviewed together with the other three PTHR21089 P. putida reviews
that had no history record (PP_0074, PP_2406, PP_3768). The actions were all kept;
what changed is the reasoning behind the `GO:0009423` removal, plus one new source
defect.

### What was wrong with the previous `GO:0009423` reason

It said P. putida "encodes multiple canonical AroE-family candidates (PP_0074,
PP_2406, PP_3002, PP_3768)". Only PP_0074 is AroE-class. Reading the UniProt records
and the PANTHER 19.0 tree side by side separates the five paralogs cleanly:

| locus | accession | class evidence |
|---|---|---|
| PP_0074 | Q88RQ5 | AroE. `DR NCBIfam; TIGR00507; aroE` (equivalog HMM), all three AroE Pfam domains (PF08501+PF01488+PF18317), PDB 4OMU "shikimate dehydrogenase (AroE) from Pseudomonas putida", PE 1 |
| PP_2406 | Q88K85 | unplaced. No TIGR00507, PF08501 only, HAMAP CAUTION, CATH FunFam "Quinate/shikimate dehydrogenase" |
| PP_3002 | Q88IJ7 | Ael1 (PDB 3PWZ, [PMID:21846128]) |
| PP_2608 | Q88JP1 | RifI (PDB 4K28, [PMID:23142411]) |
| PP_3768 | Q88GF6 | SDH-L. `DR PANTHER; PTHR21089:SF9; SHIKIMATE DEHYDROGENASE-LIKE PROTEIN HI_0607` |

So the pathway step has a dedicated enzyme in this organism, and the removal can be
stated as that rather than as "one of several candidates".

### The phylogeny does *not* support the removal, and the reason now says so

The row is a TreeGrafter propagation citing PANTHER node PTN001078614. Reading the
release-pinned PANTHER 19.0 tree, that node sits inside PTN000472536, the Eubacteria
clade whose MRCA is the common ancestor of the two PAINT chorismate seeds (E. coli
AroE P15770, A. aeolicus AroE O67049). PP_2608 is therefore *inside* the clade the
seeds span, which is an argument for the row, not against it. The removal stands on
different ground: this protein itself was purified, assayed and crystallised, and
direct characterisation of the target outranks a phylogenetic inference about it. The
adverse fact is now quoted in the row's `supported_by` and answered in `reason`,
as the IBA-review guidance requires even though these rows are IEA rather than IBA.

Also worth recording: PP_2608's graft node PTN001078614 and PP_2406's graft node
PTN002721176 are sister children of PTN002721177, so PP_2406 is PP_2608's closest
relative among the KT2440 paralogs in this tree. That did not change PP_2406's
actions, because PTN002721177 also contains the reviewed sole AroE enzymes of
*Helicobacter pylori* (P56119) and *Geobacter sulfurreducens* (Q74D29); the clade
carries real AroE function and cannot be read as RifI-class as a whole. See the
PTHR21089 family review notes.

### New source defect

`reference_review.source_defects` on the UniProt reference now carries a
`WRONG_STATEMENT` against the entry's only CC comment:

> `CC -!- PATHWAY: Metabolic intermediate biosynthesis; chorismate biosynthesis;
> chorismate from D-erythrose 4-phosphate and phosphoenolpyruvate: step 4/7.
> {ECO:0000256|ARBA:ARBA00004871}.`

An ARBA-derived assignment of Q88JP1 to chorismate biosynthesis step 4/7 conflicts
with the entry's own cited reference, which shows NAD(+) preference where step 4 is
the NADPH-linked reduction. `requested_change: CHECK` and `confidence: PROBABLE`,
not a deletion request, because only the abstract of PMID:23142411 is cached here.
`cause: OVER_PROPAGATION`.

### Unchanged

- `GO:0004764` MODIFY to `GO:0052734` (NAD+). Checked against the GO snapshot:
  GO:0052734 is live, not obsolete, defined as "Catalysis of the reaction: shikimate
  + NAD+ = 3-dehydroshikimate + NADH + H+", and carries no EC cross-reference, so the
  `ec_class_conflict` check has nothing to compare against on an entry that itself
  declares no EC.
- `GO:0019632` MARK_AS_OVER_ANNOTATED (real but low-efficiency in vitro activity of
  unknown relevance — the middle promiscuous-activity tier).
- `GO:0050661` MODIFY to `GO:0051287` (NAD binding), on the 4K28 NAD(+)-bound
  structure.
- `GO:0005829` cytosol ACCEPT. P. putida is a prokaryote, so the cytoplasm policy runs
  the other way: the compartment is the informative localisation contrast and the row
  is kept normally.
- The Mn(2+) question stays a `suggested_question`. Worth noting as context that the
  SDH-L paper tested Zn(2+), Ca(2+), Mg(2+) and Mn(2+) on HI0607 and found no rate
  enhancement, and that EDTA had no effect [source: PMID:15735308 "EDTA did not affect the reaction rate, indicating that there is no divalent metal dependence on the reaction mechanism."]. That is a different protein and a different class, so it does not
  settle the 4K28 sites, but it is consistent with the suspicion that they are
  crystallisation-derived.
