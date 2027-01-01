# LGALS1 (human, UniProt P09382) — review notes

Reviewed 2026-12-23. Status DRAFT. All 49 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Galectin-1, a homodimeric beta-galactoside-binding lectin with two carbohydrate recognition domains,
exported from the cytosol without a signal peptide by the TMED10 route and acting in the extracellular
matrix and on cell surfaces
[source: file:human/LGALS1/LGALS1-uniprot.txt "Lectin that binds beta-galactoside and a wide array of complex carbohydrates."]
[source: PMID:32272059 "Many cytosolic proteins lacking a signal peptide, called leaderless cargoes, are secreted through unconventional secretion."].
It kills activated T cells
[source: PMID:12730878 "Moreover, hrGAL-1 led to the appearance of apoptotic mononuclear cells in colon tissue when administered in vivo and induced selective apoptosis of TNBS-activated lamina propria T cells in vitro."]
and suppresses Th17 differentiation as the ligand of CD69
[source: PMID:24752896 "Pulldown followed by mass spectrometry analyses of CD69-binding moieties on DCs identified galectin-1 as a CD69 counterreceptor."].

## Sources and limits

- `LGALS1-uniprot.txt`: FUNCTION, SUBUNIT, INTERACTION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY.
- Cached publications for all 30 GOA PMIDs. Full text is cached for PMID:23533145, PMID:24752896 and
  PMID:32296183-style datasets; most others are abstract-only, which each `reference_review` states.
  `publications/PMID_10369126.md` was hidden by the sparse checkout and was restored with
  `git show HEAD:publications/PMID_10369126.md` for validation.
- Reactome R-HSA-8952289 read with `git show` (reactome/ is outside the sparse checkout), so it is not
  quoted; its title was filled from the cached display name ("FAM20C phosphorylates FAM20C substrates").
- QuickGO: term records for GO:0030246/GO:0030395, GO:0048018/GO:0030546, GO:0042803; and two
  reference-level queries, `annotation/search?reference=PMID:21670307` and the LGALS9 (O00182) rows for
  PMID:16116184 and PMID:21670307. These settled the two galectin-9-paper rows: the same references are
  annotated across LGALS9, LGALS1, LGALS3, P4HB and ITGB3, which is the pattern of a paper comparing
  galectins, so the curator is deferred to and no wrong-gene or wrong-reference defect is asserted.
- UniProt REST not needed for partner names; all were in the INTERACTION and SUBUNIT blocks except
  Q9UGT4 (SUSD2), named in SUBUNIT.
- No PANTHER/phylo extract (PANTHER data unreachable); neither IBA row is overruled.
- No provider deep research.

## Decisions

- Core: lactose binding (lattice-forming lectin; laminin and surface glycoproteins), receptor ligand
  activity for CD69 with negative regulation of Th17 commitment, and induction of activated T-cell
  apoptosis with negative regulation of the inflammatory response; extracellular region, extracellular
  matrix and cell surface.
- The 15 bare `GO:0005515` rows REMOVE under the protein-binding policy, partners named (PTPRC/CD45,
  SUSD2, KDR, CD6, ALCAM, PECAM1, ITGA3, APOE, CALR, DLST, NEK7).
- `GO:0050729` positive regulation of inflammatory response MODIFY to `GO:0050728` negative regulation.
  This is a sign correction: the paper it cites reports that galectin-1 suppresses TNBS colitis. A
  `WRONG_TERM` source defect against UniProt (REPOINT, PROBABLE) is recorded on the row; the claim rests
  on the abstract, which states the direction in three places, and the full text was not read.
- `GO:0005886` plasma membrane MODIFY to `GO:0009986` cell surface (lateral): galectin-1 has no
  membrane anchor and is held on the outer face by the glycoproteins it binds.
- The three `GO:0005737` cytoplasm rows TOO_GENERAL under the cytoplasm policy (the located_in cytosol
  row entails them); the cytosol row itself is KEEP_AS_NON_CORE, since the lectin acts outside the cell.
- `GO:0030246` carbohydrate binding and `GO:0042981` regulation of apoptotic process TOO_GENERAL against
  the specific terms kept here.
- MARK_AS_OVER_ANNOTATED: `GO:0003723` RNA binding (mRNA interactome capture of an abundant cytosolic
  protein), `GO:0006915` apoptotic process (induced during apoptosis is not participating in it),
  `GO:0043123` positive regulation of canonical NF-kappaB (HEK293 cDNA overexpression reporter screen),
  `GO:0070062` extracellular exosome (abundant secreted protein in a vesicle proteome) and `GO:0005788`
  ER lumen (a leaderless cargo enters the route at the ERGIC; transit is not residence).
- The NOT row `GO:2001200` is kept (ACCEPT), negation respected.
- One source defect recorded (the GO:0050729 direction). The Reactome ER-lumen placement is recorded as
  a DISPUTED reference_review note and a suggested question rather than as a defect, since the
  phosphorylation may happen after the protein reaches the secretory compartment.
