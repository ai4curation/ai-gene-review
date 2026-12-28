# dpy-31 notes

## 2026-11-20

- Seeded the review with `just fetch-gene worm dpy-31`; this fetched the
  reviewed UniProtKB P98060 record, the GOA rows, and the full text of PMID:
  15579684.
- `just deep-research-falcon worm dpy-31 --fallback perplexity-lite` could not
  run because neither provider was configured in this checkout. No provider
  deep-research file was written; manual evidence notes are kept here.
- `just mod-description-deep-research worm dpy-31` fetched the WormBase
  hand-written gene description as
  `dpy-31-deep-research-wormbase.md`. Its main claims trace back to Novelli et
  al. 2004: DPY-31 is a BMP-1/tolloid-family astacin zinc metalloprotease,
  dpy-31 mutants have defective collagenous cuticles and embryonic/larval
  lethality, and genetic suppressors in the SQT-3 C terminus implicate DPY-31
  in C-terminal procollagen processing [PMID:15579684].
- `just paint-losses worm dpy-31` reported no IRD or IKR loss on the P98060
  lineage, so there is no PAINT loss to reconcile for the DPY-31
  metalloendopeptidase or extracellular-region IBA rows.
- The abstract-only Stepek, McCormack and Page paper extends the C. elegans
  pathway to parasite orthologs: Haemonchus contortus dpy-31 rescues the C.
  elegans dpy-31 body-form defect, and recombinant H. contortus and Brugia
  malayi DPY-31 enzymes process C. elegans SQT-3 at the correct C-terminal
  procollagen processing site [PMID:19883650].
- Curation decision: accept the metalloendopeptidase, zinc-binding,
  extracellular, molting-cycle and cuticle-development rows as the direct DPY-31
  biology; keep the broad `proteolysis` process as non-core; mark generic
  `metallopeptidase activity` as too general beside the accepted
  `metalloendopeptidase activity` rows.

## 2026-12-03 (weekly compliance pass)

- Re-reviewed the file against the compliance report (weighted compliance was
  55.1, the lowest of any worm gene). No annotation action changed; the gaps were
  all missing justification and provenance structure.
- Added `review.reason` to all nine GOA rows. Three of these needed a real
  judgement to be written down rather than restated:
  - `GO:0006508` proteolysis stays `KEEP_AS_NON_CORE`, not `TOO_GENERAL`: the
    specific process terms this review asserts (`GO:0042338`, `GO:0018996`) are
    cuticle/molting terms that do **not** sit under proteolysis, so they do not
    entail it and cannot make it redundant. It is peripheral, not imprecise.
  - `GO:0008237` metallopeptidase activity stays `TOO_GENERAL`: it *is* the
    direct parent of the accepted `GO:0004222`, so here the term really is
    entailed.
  - `GO:0005576` extracellular region stays `ACCEPT` rather than `MODIFY`. The
    specific child would be the cuticle itself, `GO:0060102` cuticular
    extracellular matrix, and nothing in the evidence places DPY-31 in the
    cuticle as opposed to the hypodermal secretory pathway or the pericellular
    space, so this row's own evidence does not reach a descendant.
- Proposed one `NEW` row: `GO:0010171` body morphogenesis (IMP,
  PMID:15579684). Reasoning recorded on the row; the two checks that mattered:
  - **Participation.** The cuticle is the structure that generates and holds
    body shape, and DPY-31 supplies the proteolytic maturation step without
    which its collagen cannot assemble, so the gene product does structural work
    of the process rather than merely being required for it.
  - **Comparator check**, run by term id against QuickGO (123 C. elegans
    annotations returned, so the query can produce a positive): other enzymes of
    the *same* cuticle-collagen maturation pathway do carry body-morphogenesis
    terms — pdi-3 `GO:0010171` IGI [PMID:12424233], and dpy-11, bli-3 and cpz-1
    the child `GO:0040032` post-embryonic body morphogenesis by IMP. A positive
    same-role result, so the absence on dpy-31 is a gap rather than a convention.
  - An earlier attempt to query by `geneProductId` returned an empty result set
    with no error. That is the malformed-query signature CLAUDE.md warns about,
    not a finding; the term-id query above is the one the conclusion rests on.
  - `GO:0010171` rather than `GO:0010172`/`GO:0040032` because the dpy-31
    phenotype spans both windows: embryos retract after completing elongation,
    and viable adults are Dpy. Checked against the QuickGO ancestor set for
    `GO:0042338` that `GO:0010171` is neither an ancestor nor a descendant of
    the process terms already on the gene, so it is not redundant.
- Extracted `findings` for PMID:15579684 (11), PMID:19883650 (4), the UniProt
  record (4) and the WormBase description (2). Two carry caveats worth keeping:
  - Stepek et al. report DPY-31 "in the gut and secretory system", which is
    broader than the hypodermal/amphid-socket/rectal/vulval pattern Novelli et
    al. report. The cached record is abstract-only so the assay is not visible;
    recorded as a finding with the discrepancy noted, not used as evidence, and
    raised as a `suggested_questions` entry.
  - The WormBase description attributes the SQT-3 processing role to "genetic and
    immunofluorescence studies". Novelli et al. used a promoter-GFP reporter and
    a COL-19::GFP transgene, not DPY-31 immunofluorescence. Not recorded as a
    `source_defect`: the provenance wording is loose rather than the claim being
    wrong, and the claim itself is correct.
- Added two `knowledge_gaps` on the first core function, both genuine wet-lab
  unknowns admitted by the authors (the unidentified alternative procollagen
  C-proteinase behind the sqt-3(sup) suppression; whether DPY-31 cleaves
  collagen itself or matures the protease that does), plus four
  `suggested_questions` and four `suggested_experiments`.
- Added `reference_section_type` to every `supporting_text`, and
  `record_section` to the UniProt quotes. `just backfill-record-sections
  genes/worm/dpy-31` reports 0 mismatched and 0 unplaceable, so the hand-written
  sections agree with the cited file.
- `just validate worm dpy-31` passes. Weighted compliance 55.10 -> 97.04; the
  only remaining gaps are `findings` on the four GO_REF references, which make
  no gene-specific statements to extract.
