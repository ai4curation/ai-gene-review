# Gsdmd (mouse, UniProt Q9D8T2) — review notes

Curation journal for `Gsdmd-ai-review.yaml`. Status DRAFT. All 80 GOA rows reviewed, covering 34
distinct GO terms; every row carries its own review block, and all rows sharing a term share a verdict.

## What the gene is

Gasdermin-D, a 487-residue cytosolic protein and the executor of pyroptosis. The full-length protein is
autoinhibited by contacts between its pore-forming N-terminal domain and its C-terminal domain
[source: file:mouse/Gsdmd/Gsdmd-uniprot.txt "The full-length protein before cleavage is inactive"]. Inflammatory
caspases cut it after Asp-276 — caspase-1 downstream of the canonical inflammasomes, caspase-11
downstream of cytosolic LPS, caspase-8 when Yersinia YopJ inactivates TAK1 — which "relieves
autoinhibition and is sufficient to initiate pyroptosis"
[file:mouse/Gsdmd/Gsdmd-uniprot.txt]. The released fragment is directed to the plasma membrane by
S-palmitoylation at Cys-192 [source: PMID:38530158 "S-palmitoylation of GSDMD at Cys191/Cys192 (human/mouse), catalyzed by palmitoyl acyltransferases ZDHHC5 and ZDHHC9 and facilitated by reactive oxygen species (ROS), directly mediated membrane translocation of GSDMD-NT but not full-length GSDMD (GSDMD-FL)."],
binds inner-leaflet phosphoinositides and oligomerises into a ring [source: PMID:27383986 "Here we show that GSDMD-NT oligomerizes in membranes to form pores that are visible by electron microscopy."].

The pore does two things at once. It kills the cell, with lysis executed downstream by ninjurin-1; and
it conducts mature interleukin-1 beta, interleukin-18 and mature caspase-7 out of the cytosol,
selectively, because the negatively charged conduit passes the mature cytokines in preference to their
acidic precursors [source: PMID:33883744 "the pores favour the passage of IL-1β and IL-18 over that of their precursors"]. Cells need not die to secrete this way [source: PMID:29195811 "GSDMD pores were required for IL-1β transport across an intact lipid bilayer"]. The same lipid preference — which includes cardiolipin but
excludes the outer leaflet of a mammalian cell — lets the released fragment kill bacteria directly
[source: PMID:27383986 "Because of its lipid-binding preferences, GSDMD-NT kills from within the cell, but does not harm neighbouring mammalian cells when it is released during pyroptosis."] and lets it perforate
mitochondrial membranes.

A separate, non-pyroptotic branch exists in mouse: caspase-3 or caspase-7 cleavage at Asp-88 destroys
the pore-forming ability and yields a 13 kDa fragment that enters the nucleus of small-intestinal
epithelial cells and coactivates STAT1 to induce CIITA and MHC class II [source: PMID:37327784 "the IEC-accumulated GSDMD cleavage fragment translocates to the nucleus and induces the transcription of CIITA and MHCII molecules, which in turn induces the Tr1 cells in upper small intestine"].

## Sources read

- `Gsdmd-uniprot.txt` (Q9D8T2): four FUNCTION blocks (precursor, N-terminal fragment, nuclear p13, the
  papain-generated p40), ACTIVITY REGULATION, SUBUNIT, five SUBCELLULAR LOCATION blocks, TISSUE
  SPECIFICITY, DEVELOPMENTAL STAGE, two DOMAIN blocks, five PTM blocks, DISRUPTION PHENOTYPE and
  SIMILARITY. The DE, keyword and `DR GO` lines are not cited as support anywhere.
- `publications/PMID_*.md` for all 14 PMIDs cited by GOA rows, restored from git for validation
  (`git cat-file -e HEAD:publications/PMID_<n>.md`, then `git show`, since the sparse checkout hides the
  directory). Full text is cached for 8 of them (26611636, 27383986, 27418190, 29195811, 33883744,
  35705808, 37988464, 38530158); the other 6 are abstract-only, which each `reference_review` states.
- QuickGO REST for the complete current annotation set of human GSDMD (UniProtKB:P57764, 87 rows, read
  2026-12-23), which is what identified the nine MGI-transferred terms with no surviving donor.
- The human ortholog reviews at HEAD (`genes/human/GSDMD`, status COMPLETE, and `GSDME`, `CASP1`,
  `CASP4`, `CASP5`, `PYCARD`, `NLRP3`) for consistency of verdicts on shared terms. Two deliberate
  divergences from the human GSDMD review are recorded below.

## Limits of this review

- **No provider deep research.** There is no `Gsdmd-deep-research-*.md` and none was generated.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Gsdmd` was not run and no
  `Gsdmd-phylo.yaml` exists. No IBA row is overruled, no node placement is asserted, and the two IBA
  rows whose claims are secondary (phosphatidylserine binding, NLRP3 inflammasome complex) are kept as
  non-core on the same footing as the direct rows for those terms rather than marked over-annotated,
  which would need the tree.
- **reactome.org and MGI's website are blocked.** No Reactome event is cited by this gene's GOA rows.
  The MGI gene identifiers in the IBA WITH/FROM lists were not resolved, because no IBA row is
  challenged and nothing in the review turns on which family members seeded a node.
- **Six of the fourteen cited papers are abstract-only in the cache.** No row rests on a quote the cache
  does not contain, and no curator's experimental row is overruled on the strength of an abstract.
- Mouse `Nlrp3` and the `Aim2` genes were reviewed in parallel by another worker; those folders were not
  touched.

## Action summary

| Action | Rows | Terms |
|---|---|---|
| ACCEPT | 56 | 17 |
| KEEP_AS_NON_CORE | 17 | 10 |
| MARK_AS_OVER_ANNOTATED | 4 | 4 |
| TOO_GENERAL | 2 | 2 |
| REMOVE | 1 | 1 |

Evidence codes across the 80 rows: IDA 35, ISO 24, IEA 8, IBA 6, EXP 5, IMP 2. This is an unusually
well-supported gene: 42 of the 80 rows are direct or experimental, and the orthology rows mostly restate
claims that mouse data establish independently. There are no bare `GO:0005515` protein-binding rows on
the mouse gene (the human ortholog has one, which that review handles).

### The calls worth explaining

- **REMOVE (1 row).** `GO:0051604` protein maturation, an MGI orthology transfer, is contradicted by the
  mouse evidence for this very gene: gasdermin-D is required for the secretion but **not** the
  proteolytic maturation of interleukin-1 beta (PMID:26611636), and UniProt records the knockout
  phenotype in the same words — CASP1-mediated IL1B release is impaired while CASP1 autoprocessing and
  IL1B maturation are not. Gasdermin-D is not a protease and matures no protein; it lets the
  already-mature cytokine out, which the cytokine-production and protein-secretion rows carry. The donor
  annotation is also absent from the current human set, so nothing supports the row on either side of
  the transfer. Recorded with a `propagation_review` (`PROPAGATION_BAD`, `ROLE_CONFLATION`).
- **MARK_AS_OVER_ANNOTATED (4 rows, 4 terms).** All four are MGI orthology transfers with no surviving
  donor, and all four conflate being upstream of something with doing it.
  - *Making the ligand is not signalling through its receptor.* `GO:0070498` interleukin-1-mediated
    signaling pathway and `GO:0035655` interleukin-18-mediated signaling pathway. The informative claims,
    positive regulation of the production of each cytokine, are accepted here.
  - *Provoking repair is not repairing.* `GO:0001778` plasma membrane repair: the repair of a gasdermin
    pore is done by caspase-7 and acid sphingomyelinase (PMID:35705808); the pore is what they counteract.
  - *Two steps from the chemistry.* `GO:0046513` ceramide biosynthetic process: the ceramide is made by
    acid sphingomyelinase, downstream of caspase-7. The same term was marked over-annotated on mouse
    Casp1 for the same reason.
  None is removed, because the `acts_upstream_of_or_within` qualifier on each row does record something
  true — the pore is genuinely upstream of these events.
- **TOO_GENERAL (2 rows).** `GO:0016020` membrane, beside nine accepted plasma-membrane rows and a kept
  mitochondrial-membrane row; and `GO:0032732` positive regulation of interleukin-1 production, beside
  the accepted `GO:0032731` (IL-1 beta) and `GO:0032741` (IL-18) rows.
- **Two deliberate divergences from the reviewer-approved human GSDMD review.** The human review marks
  `GO:0061702` canonical inflammasome complex and `GO:0072559` NLRP3 inflammasome complex
  over-annotated; this review keeps both as non-core instead. The reason is evidential, not a change of
  principle: the human rows are all propagated, whereas mouse has an experimental row and a direct assay
  from PMID:26611636, which UniProt summarises as recruitment of gasdermin-D to the NLRP3 inflammasome
  "with similar kinetics to that of uncleaved CASP1 precursor", more efficient with PYCARD but occurring
  without it. Being drawn into the complex as its substrate is not the same as being a structural
  component, so the rows are kept and demoted rather than accepted. The divergence is raised as a
  `suggested_questions` entry, since the corpus now answers the same question two ways.
- **The nuclear rows are kept, on mouse evidence the human review did not have.** `GO:0005634` nucleus
  (EXP from PMID:37327784) and `GO:0005654` nucleoplasm are real but belong to the caspase-3/7-generated
  p13 chain, which cannot form pores. UniProt models that chain separately; GO has no chain-level slot
  here, so the rows are kept as non-core and the question of chain-specific annotation is raised.
- **Protein secretion accepted rather than kept.** The human review keeps `GO:0009306` as non-core on an
  IEA row. Mouse has a direct row plus two transfers, and the mouse literature makes pore-mediated,
  lysis-independent release of IL-1 beta, IL-18 and caspase-7 one of the gene's central outputs
  (PMID:29195811, PMID:29274245, PMID:35705808), so it is accepted and appears in `core_functions`.
- **Weak binding kept, strong binding accepted.** `GO:0001786` phosphatidylserine binding and
  `GO:0070300` phosphatidic acid binding are kept as non-core, because UniProt records binding to both
  as weaker than to the phosphoinositides; `GO:0005546`, `GO:0070273` and `GO:1901612` (cardiolipin) are
  accepted, the last because it is what explains the direct bactericidal activity.
- **No cytoplasm rows exist on this gene**, so `projects/CYTOPLASM.md` had nothing to apply to; the
  cytosol rows are accepted as the location of the autoinhibited precursor, and `core_functions`
  locates every activity at the plasma membrane.
- **No source defects filed.** The nine stale orthology transfers are a resource-level pattern rather
  than a per-row error, and are raised as a `suggested_questions` entry, as on mouse Casp1 and Tlr4.

## Core functions

Three, all at the plasma membrane:

1. `GO:0022829` wide pore channel activity — formation of the pyroptotic pore, feeding `GO:0046931`,
   `GO:0051260`, `GO:0070269` and `GO:0141201`.
2. `GO:0005546` phosphatidylinositol-4,5-bisphosphate binding — the lipid specificity that targets the
   fragment and spares neighbouring cells, feeding `GO:0042742` and `GO:0050829`.
3. `GO:0022829` wide pore channel activity — the same pore as a selective conduit for the mature
   interleukin-1 family cytokines, feeding `GO:0032731`, `GO:0032741`, `GO:0009306`, `GO:0055085` and
   `GO:0050729`. Listed separately from the first because knockout cells show the two outputs come apart:
   cytokine release fails while cytokine maturation is untouched.

## Validation

`just validate mouse Gsdmd` passes (`✓ Valid`, the two warnings being the environment's `UV_NATIVE_TLS`
deprecation notices from the sub-validators), and
`python -m ai_gene_review.validation.quote_check genes/mouse/Gsdmd/Gsdmd-ai-review.yaml` reports
**411 quotes verified, 0 not found**. `just backfill-record-sections genes/mouse/Gsdmd` reports 0 added
and 0 fixed, with 0 mismatched and 0 unplaceable (15 quotes match text in more than one section of the
record, which the tool reports without changing). No cited reference carried a `TODO: Fetch title` stub.
