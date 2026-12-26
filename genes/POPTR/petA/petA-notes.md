# petA notes

- Reviewed GOA against `petA-uniprot.txt` and `petA-goa.tsv`.
- Core interpretation: Cytochrome f, a heme-binding cytochrome b6-f subunit that mediates electron transfer between photosystem II and photosystem I.
- Main evidence source: [file:POPTR/petA/petA-uniprot.txt].

## Re-review, 2026-12-25

Re-reviewed alongside `genes/POPTR/ycf4`, `genes/MISSI/petA` and `genes/MISSI/ycf4`
as part of a re-review of PANTHER family PTHR33288.

### What changed and why

- **`GO:0015979` photosynthesis: `ACCEPT` → `MODIFY` → `GO:0009767` photosynthetic
  electron transport chain.** `GO:0015979` has no ancestors beyond metabolic and
  cellular process, so by itself it does not say which part of photosynthesis — light
  reaction or carbon fixation, which photosystem, operating the machinery or building
  it. The bar for `MODIFY` is *this row's own evidence*, and that bar is met: the row
  comes from UniRule UR000098211, whose own curated function statement says the complex
  "mediates electron transfer between photosystem II (PSII) and photosystem I (PSI),
  cyclic electron flow around PSI" — a description of the electron transport chain
  specifically, not of photosynthesis in general. Confirmed via QuickGO that
  `GO:0009767` has `GO:0015979` among its ancestors (`part_of`), so this is a
  refinement and not a lateral move.
  This also aligns the Populus review with `genes/MISSI/petA`, whose `core_functions`
  already used `GO:0009767` while the Populus one used the broad term — a disagreement
  between the two species on evidence that is in fact shared (the same HAMAP rule,
  MF_00610).
- **`GO:0005506` iron ion binding: `KEEP_AS_NON_CORE` retained, evidence corrected.**
  The previous support quoted "Binds 1 heme group covalently", which supports *heme*
  binding, not iron binding. Replaced with the feature-table axial-ligand entries, which
  name Fe explicitly. Worth being clear why this is not a granularity case: heme binding
  sits under tetrapyrrole binding and iron ion binding under transition metal ion
  binding, so neither entails the other, and the protein genuinely supplies both axial
  ligands to the metal itself — the α-amino group of Tyr36, the first residue of the
  mature chain, and His60. Two separate true claims; the heme one is more informative,
  so the iron one is kept as non-core rather than removed or marked over-annotated.
- **`GO:0042651` thylakoid membrane: `MODIFY` retained, reasoning rewritten.** The old
  reason was one sentence ("Use the specific chloroplast thylakoid membrane location"),
  which does not meet the `MODIFY` bar. The honest argument has to confront that this
  row's evidence is InterPro signature IPR002325, which also matches *cyanobacterial*
  cytochrome f — the family really does span both, as PTHR33288's member list shows
  (Prochlorococcus and Synechococcus petA among the members). That is why the mapping
  stops at the taxon-neutral term. What resolves it is the row's own organismal context:
  the annotation is on a *Populus trichocarpa* protein encoded in the chloroplast
  genome, and an angiosperm has no thylakoids other than plastid thylakoids. Also noted
  that `thylakoid membrane` is a respectably specific term and is deliberately *not*
  treated as `TOO_GENERAL` the way bare `membrane` is.
- **`GO:0009512` cytochrome b6f complex (`NEW`): `evidence_type` `IEA` → `ISS`, and
  `qualifier: part_of` added.** `IEA` was wrong for an annotation this review proposes;
  the support is a family-level inference from characterised cytochrome f proteins.
- **`GO:0009535` chloroplast thylakoid membrane: `ACCEPT` retained**, with the reason
  now stating explicitly that plastids are outside the root-organelle policy, so
  ordinary rules apply, and why no deeper term is available (below).
- Dropped `file:POPTR/petA/petA-goa.tsv` from `references`; added `reference_review` to
  every reference; rewrote `description` to describe the protein rather than restate the
  annotation set.

### Topology: why the lumen term is not added

This matters for petA more than for most proteins, and plastids being outside the
root-organelle policy means there is no "add the sub-compartment" instruction to lean on.
Cytochrome f is a **single-pass** membrane protein: `SIGNAL 1..35` is cleaved,
`TRANSMEM 286..306` anchors the C-terminus, and the large domain spanning roughly 36–285
— the one carrying the covalently bound c-type heme via the `C56-x-x-C59-H60` motif, with
Tyr36's α-amino group as the other axial ligand — hangs in the **thylakoid lumen**, where
it reduces plastocyanin.

So the functionally decisive compartment is the lumen, but `GO:0009543` chloroplast
thylakoid lumen would be a *false* claim about an integral membrane protein, not a
refinement of `GO:0009535`. GO offers no chloroplast-specific "lumenal side of thylakoid
membrane" term to move to. `GO:0009535` already names both organelle and membrane, which
is as far as the evidence can be taken, so the sidedness is recorded in `reason` and here
rather than forced into a component term.

### Family assignment (see `interpro/panther/PTHR33288/PTHR33288-review.yaml`)

PTHR33288 contains exactly two subfamilies — SF10 (cytochrome f, this gene) and SF4
(Ycf4) — which share no domain, fold or signature. The cross-reference on this entry is
not an error: PANTHER's own classification, member list and reference tree all place
petA and ycf4 together. No PAINT node-level annotation exists for the family, so nothing
propagates from it and none of this gene's GOA rows come from it.
