# Nlrp3 (mouse, UniProt Q8R4B8) — review notes

Curation journal for `Nlrp3-ai-review.yaml`. Status DRAFT. All 166 GOA rows reviewed, grouped into 66
distinct GO terms; every row carries its own review block, and all rows sharing a term share a verdict.

## What the gene is

NLRP3 (cryopyrin, NALP3, PYPAF1, MMIG-1), the sensor subunit of the NLRP3 inflammasome: pyrin domain
(1-91), FISNA domain (136-206), nucleotide-binding NACHT domain (216-532, ATP sites at Lys-165,
222-230 Walker A and Asp-518) and nine leucine-rich repeats. Resting NLRP3 is an ADP-bound,
autoinhibited 12- to 16-mer double-ring cage sitting largely on membranes [source: PMID:34861190 "an endogenous, stimulus-responsive form of full-length mouse NLRP3 is a 12- to 16-mer double-ring cage held together by LRR-LRR interactions with the pyrin domains shielded within the assembly to avoid premature activation"]. Structurally unrelated agonists converge on potassium efflux and trans-Golgi
dispersal; NLRP3 is then delivered to the MTOC by MARK4 [PMID:28656979], licensed by NEK7 binding to
its LRRs [PMID:26642356, PMID:26814970], and recruited to dispersed TGN vesicles by its polybasic
region binding PtdIns4P [source: PMID:30487600 "NLRP3 is recruited to the dispersed TGN (dTGN) through ionic bonding between its conserved polybasic region and negatively charged phosphatidylinositol-4-phosphate (PtdIns4P) on the dTGN."]. Its puncta nucleate PYCARD/ASC filaments, which polymerise pro-caspase-1;
active caspase-1 matures IL-1beta and IL-18 and cleaves gasdermin-D [PMID:26611636].

## Sources read

- `Nlrp3-uniprot.txt` (Q8R4B8): two FUNCTION blocks, CATALYTIC ACTIVITY, ACTIVITY REGULATION, SUBUNIT,
  INTERACTION, SUBCELLULAR LOCATION, ALTERNATIVE PRODUCTS, TISSUE SPECIFICITY, DEVELOPMENTAL STAGE,
  INDUCTION, four DOMAIN blocks, five PTM blocks, DISRUPTION PHENOTYPE, SIMILARITY, and the pyrin,
  FISNA, NACHT, LRR, ATP-binding and PtdIns4P-region features. DE, keyword and `DR GO` lines are not
  cited as support anywhere.
- `publications/PMID_*.md` for all 40 PMIDs cited by GOA rows (restored from git where the sparse
  checkout hid them). Full text is cached for 22 (18403674, 22286270-not cited here, 22297845, 22753929,
  22801494, 23143333, 23582325, 23997220, 26611636, 26642356, 26814970, 27374331, 28263976, 28656979,
  28716882, 29255148, 30248149, 30487600, 31511697, 34589402, 34615873, 34861190); the remaining
  references are abstract-only, which each `reference_review` states. Where a curator read a full text
  we could not, the row is deferred to rather than overruled.
- `genes/human/NLRP3/NLRP3-ai-review.yaml` at HEAD (status COMPLETE) for cross-species consistency.
  Verdicts agree with it except where noted below.
- QuickGO REST for `is_a`/`part_of` ancestors of the terms behind every generality call.
- UniProt REST for the names behind every WITH/FROM accession used in a protein-binding row (Gbp5,
  Eif2ak2, Pycard, Irf4, Nek7, Casp1, Kcnj8, Ddx3x).

### Checks that changed a planned call

- `GO:0032731` positive regulation of interleukin-1 beta production is **not** under `GO:0002720`
  positive regulation of cytokine production involved in immune response, so the IMP row on the latter
  became a decomposition MODIFY (`decomposed_into: in_core_functions`) rather than TOO_GENERAL.
- `GO:0000139` Golgi membrane and `GO:0032588` trans-Golgi network membrane are both `is_a GO:0016020`,
  which is what licenses TOO_GENERAL on the four bare-membrane rows.
- `GO:0005829` cytosol, `GO:0005815` MTOC, `GO:0072559` and `GO:0061702` are all under `GO:0005737`
  cytoplasm, and an `is_active_in` cytosol row is present, so both the `located_in` and the
  `is_active_in` cytoplasm rows are entailed (cytoplasm policy, TOO_GENERAL not MODIFY: every cytoplasm
  row here is either propagated or a whole-cell assay).
- `GO:0035591` signaling adaptor activity is under both `GO:0060090` and `GO:0030674`, which is why
  those two ISO rows are MODIFY to it rather than kept.

## Judgement calls

- **Direction of regulation.** Mouse carries both signs of three regulatory claims. The negative rows
  (`GO:0002674`, `GO:0032691`, `GO:0050728`) all arrive by MGI orthology from human rows that rest on
  gain-of-function CAPS alleles, so they are MODIFYed to the positive terms with
  `propagation_review.failure_modes: [REGULATORY_SIGN_INVERSION]`. The genuinely context-dependent
  anti-inflammatory role — Nlrp3-null mice develop worse steatohepatitis through microbiota change
  [PMID:22297845] — is carried instead by the unsigned `GO:0050727`, which is therefore ACCEPTed rather
  than called too general. The human review reached the same verdicts on the negative rows.
- **`GO:0140299` molecular sensor activity** is marked as an over-annotation, as in the human review:
  no NLRP3 agonist ligand has been identified and the cited mouse study (silica/asbestos) shows
  activation through phagocytosis and reactive oxygen species rather than binding.
- **Cytokine-pathway rows.** `GO:0035655` and `GO:0070498` are marked as over-annotations: NLRP3 makes
  mature IL-18 and IL-1beta available but takes no part in their receptor pathways.
- **`GO:1900227`** positive regulation of NLRP3 inflammasome complex assembly is MODIFYed to
  `GO:0044546`: the sensor performs the assembly; regulation terms belong to NEK7, MARK4, PKD, CSNK1A1,
  PTPN22, SHP2, DDX3X and GBP5.
- **`GO:0140693`** molecular condensate scaffold activity is kept as non-core here, where the human
  review accepts it: the mouse evidence shows membrane-templated cages and dTGN-scaffolded puncta
  rather than a condensate assay, and the row reaches mouse only by orthology.
- **T helper 2 transcriptional claim.** Every DNA-binding, transcription and Th2-cytokine row traces to
  one study [PMID:26098997], which is abstract-only here and carries a published erratum. Kept as
  non-core rather than removed, matching the human review; `reference_review.correctness: DISPUTED`.
- **`GO:0043531` ADP binding** is accepted on the nucleotide architecture and the autoinhibited
  ADP-bound state recorded by UniProt (by similarity); no mouse ADP-binding measurement was found, and
  the reason says so.

## Source defects

- **PMID:28928055 on a bare protein-binding row with Kcnj8 (UniProtKB:P97794).** The cached abstract is
  an electrophysiology study of KCNJ8-S422L transgenic cardiomyocytes and names neither NLRP3 nor an
  interaction assay. Recorded as `WRONG_REFERENCE`, `requested_change: CHECK`, confidence SUSPECTED —
  only the abstract could be read, potassium flux is a genuine NLRP3 input, and no replacement paper is
  named. The row is REMOVEd anyway under the protein-binding policy.
- **PMID:30248149** (acute inflammatory response, canonical inflammasome) is an NLRP6 study whose NLRP3
  content is a control experiment. Recorded in `reference_review` as a thin basis, not as a defect.

## Limits of this review

- **No provider deep research** and no `Nlrp3-deep-research-*.md`; everything here comes from the cached
  publications, the UniProt record, QuickGO and the human review at HEAD.
- **No PANTHER tree.** `data.pantherdb.org` is unreachable, so `just phylo mouse Nlrp3` was not run. No
  IBA row is removed or marked as over-annotated, so no tree evidence was required; the six IBA rows
  are accepted, kept as non-core, or marked too general, and the reasons say no node placement was
  inspected.
- **Reactome** is unreachable, so `Reactome:R-MMU-1250247` was not read and its title stays as fetched.
- **Donor-level staleness** of the GO_REF:0000119 block was not checked row by row against the current
  human annotation set.
- 13 bare `GO:0005515` rows are REMOVEd under the protein-binding policy; the partners are named on
  each row.

## 2026-12-23 completion pass

- Re-read the review against CLAUDE.md: description, core functions, per-row verdicts and reference findings were already in place.
- Added a finding to PMID:22258606, the only PMID reference that had no finding.
- The one remaining placeholder title is on Reactome:R-MMU-1250247, which isn't cached and can't be fetched because reactome.org is unreachable. No cached PMID carries a placeholder title.
- `just backfill-record-sections` changed nothing. `just validate mouse Nlrp3` passes: 0 quotes not found, no reference title errors.
