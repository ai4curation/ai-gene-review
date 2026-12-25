---
title: "Arabidopsis Genes Re-Review: REMOVE actions"
species: [ARATH]
autolink_exclude: [old, PAL, pal]
---

# Re-review of REMOVE actions in Arabidopsis gene reviews

Back to the [human REMOVE re-review](REMOVE_RE_REVIEW.md). This is the fifth
pass of that re-review, after the human reviews, the mouse and rat reviews
([ai4curation/ai-gene-review#6513](https://github.com/ai4curation/ai-gene-review/pull/6513)),
the [yeast reviews](YEAST_REMOVE_RE_REVIEW.md) and the worm, fly and fission
yeast reviews
([ai4curation/ai-gene-review#7431](https://github.com/ai4curation/ai-gene-review/pull/7431)).
Tracked in [#4097](https://github.com/ai4curation/ai-gene-review/issues/4097).

**Bottom line:** every annotation row with `action: REMOVE` in `genes/ARATH`
was examined against the current review rules (read and applied on 4 December
2026 at commit `2111aa3e06` of main). There were 1,518 such rows, in 263 of
the 431 review files. 1,286 are bare `protein binding` rows, which the
protein-binding policy removes as uninformative; they were audited by script
and none changed action. Of the other 232 rows, in 148 reviews, 31 are `IBA`
rows that the [IBA re-review](../IBA_REVIEW/rereview-2026-11-21/README.md) of
21 November 2026 had upheld against their PAINT trees; they were checked for
consistency only.
The remaining 201 rows were read one at a time.
**20 of them (10%) no longer say REMOVE**, 9 rows that stay REMOVE have a
corrected record, and 6 of those carry a new structured `source_defects`
entry. 23 review files were edited. No row was changed to REMOVE.

The row-level record is in
[`arath_remove_rereview_changes.yaml`](arath_remove_rereview_changes.yaml):
every changed row with its old and new action and the rule applied, the
REMOVE rows that were examined closely and kept, and the rows outside this
pass that it shows to need another look.

## Numbers

| | Arabidopsis |
|---|---:|
| Review files | 431 |
| Reviews with REMOVE rows | 263 |
| REMOVE rows | 1,518 |
| Bare `protein binding` | 1,286 |
| Substantive rows | 232 |
| `IBA`, upheld by the IBA re-review | 31 |
| Read in this pass | 201 |
| No longer REMOVE | 20 |
| REMOVE kept, record corrected | 9 |
| Reviews edited | 23 |

The 232 substantive rows by evidence code: 73 `ISM`, 54 `IEA`, 31 `IBA`,
19 `IDA`, 17 `IMP`, 13 `ISS`, 8 `HDA`, 4 each of `IEP`, `RCA`, `IGI` and
`IPI`, and 1 `TAS`. Fourteen are NOT rows. None is a no-data row.

New actions of the 20 rows: `MARK_AS_OVER_ANNOTATED` 11, `MODIFY` 3,
`UNDECIDED` 3, and one each of `ACCEPT`, `KEEP_AS_NON_CORE` and
`TOO_GENERAL`. By evidence code they are 6 `IMP`, 4 `IPI`, 3 `IEA`, 3 `HDA`,
2 `ISM` and 2 `IDA`.

## Why so few rows changed

In the human and in the mouse and rat reviews, 23% of the substantive REMOVE
rows changed; in yeast it was 6%, and in worm, fly and fission yeast 8% of the
rows read. Here it is 10% of the rows read, and 9% of all substantive rows.

- **A third of the rows are predicted locations.** All 73 `ISM` rows come from
  AtSubP, a predictor of subcellular location from sequence (GO_REF:0000122):
  35 chloroplast, 14 nucleus, 9 mitochondrion, 6 extracellular region, 5 plasma
  membrane and 4 cytoplasm. A prediction has no observation behind it, and
  nearly all of these removals name the known location that the prediction
  conflicts with: a plasma-membrane receptor kinase predicted in the
  chloroplast, an ER cytochrome P450 predicted in the mitochondrion. 71 of the
  73 stand.
- **The phylogenetic rows were settled first.** All 31 `IBA` rows carry a
  verdict from the IBA re-review, each with a ground in the tree. This pass did
  not read them again.
- **Most removals of experimental rows say what the paper shows.** The cited
  paper lists the protein among the contaminants of its preparation (mtLPD1,
  mtLPD2), reports that the candidate failed validation (GLN2), or shows that
  the gene product is the substrate of the process and does none of its work
  (ACD6, and the transcripts of CSD1 and CSD2 as targets of a microRNA).
- **The NOT rows that are removed are assay-specific negatives.** Twelve of
  the fourteen are a missing phenotype in a mutant that keeps a redundant
  receptor (GID1A, GID1B, GID1C), an absence from one cytosolic proteome, or a
  negative that later work on the gene superseded. The other two are a wrong
  gene (LHP1) and a NOT row beside an accepted positive row on a descendant
  term (RGA).
- **Source errors were already structured.** 22 of the 201 rows already
  carried a `source_defects` entry for the error that justifies the removal.

## Method

The method is that of the earlier passes: a triage by script, then every row
read in its review, with the cited paper where the argument depends on it. A
REMOVE that rests on a biological argument was left alone, also where another
action would have been defensible. Two checks were added after the first
reading, and each found rows that the first reading had passed.

- **"No evidence" was checked.** A removal that says nothing reports a claim
  was checked against UniProt and PubMed where the claim is plausible for the
  protein. Two predicted locations turned out to have a published observation
  (CAT2 in the nucleus, PHYA at the plasma membrane). A third check, of BKI1 in
  the nucleus, confirmed the removal.
- **The same term from the same paper was compared across reviews.** Where
  one review removes a row that the review of the paralog, the partner or
  another gene of the same set of rows keeps, marks or leaves undecided, the
  two were read together. Seven rows changed this way (RGA, SCR, ICS1, PAD4).
- **Wrong-gene and wrong-reference claims follow the ruling of 16 November
  2026.** For each suspected paper, every annotation made from it was listed
  in QuickGO by reference. A defect is `CONFIRMED` only where the full text
  was read or the record itself settles it; otherwise it is a query (`CHECK`).

Full texts that are in PubMed Central but not in the cache could not be
retrieved from this session, because the site answered with an access check.
No other route was tried. The rows that depend on them are left `UNDECIDED`
or are listed in the record under `full_text_not_read`.

## Rows changed

### A real result read as more than it shows (5)

- ARATH/RGA, transcription cis-regulatory region binding (four `IPI` rows):
  TAIR records of yeast one-hybrid hits, removed because DELLA proteins have
  no DNA-binding domain. A one-hybrid positive is a direct observation and the
  missing domain does not refute it; what the term over-reads is the
  mechanism, since DELLA proteins reach promoters through DNA-binding
  partners. The four rows are not four independent results, because the
  promoters they name overlap. Now `MARK_AS_OVER_ANNOTATED`, like the row from
  one of the same papers in the review of the paralog GAI and like the
  promoter-specific chromatin binding rows of RGA itself.
- ARATH/SCR, sequence-specific DNA binding (`IDA`): the removal said that
  later work found no detectable DNA binding by the SHR-SCR complex. The
  structure paper argues from the structure (no DNA-binding motif, an
  unfavourable surface) and reports no binding assay of the complex alone; it
  has the complex on target genes through BIRD zinc-finger proteins. The cited
  paper is cached as an abstract. Now `MARK_AS_OVER_ANNOTATED`, like the two
  rows on the same term in the review of the partner SHR.

### Removed on an abstract or a partial text (3)

- ARATH/ICS1 and ARATH/PAD4, negative regulation of defense response
  (`IMP`): two of ten rows that TAIR made on one day from the epistasis
  analysis of the mlo2 mutant, on MLO2 and on genes of the salicylic acid,
  jasmonate and ethylene pathways and of the penetration-resistance genes.
  The cached abstract says that mlo resistance does not involve salicylic
  acid, and the removals rested on that sentence. What each mutant showed is
  in the full text. Now `UNDECIDED`, like the same row in the review of NPR1.
- ARATH/STM, RNA binding (`IDA`): the cached text of the paper lacks the
  results. UniProt made RNA binding rows from it on one day for four proteins,
  which is a deliberate set, and its STM entry points both ways. Now
  `UNDECIDED`.

### Plausible, unsupported and not contradicted (3)

- ARATH/BRI1, microtubule bundle formation (`IEA`): projected by orthology
  from rice BRI1, which carries the term as a mutant-phenotype annotation. The
  projection is sound; the phenotype is a downstream consequence of
  brassinosteroid signalling, read as a process of the receptor. Now
  `MARK_AS_OVER_ANNOTATED`.
- ARATH/HEN1, peptidyl-prolyl cis-trans isomerase activity (`IEA`): the
  FKBP-like domain is real and its activity has not been tested. Now
  `MARK_AS_OVER_ANNOTATED`.
- ARATH/PHYA, plasma membrane (`ISM`): the removal said that nothing places
  PHYA at the plasma membrane. One study reports an interaction of phytochrome
  A with phototropin 1 at the plasma membrane by split-YFP (abstract read).
  That is not a location of residence either. Now `MARK_AS_OVER_ANNOTATED`.

### Proteome locations that no study refutes (3)

ARATH/CRY2 (plant-type vacuole), ARATH/CSD2 (apoplast) and ARATH/SWN
(plasmodesma) were detected in organelle or wash-fluid proteomes and removed
as contamination. Each is implausible as a place of residence: a nuclear
photoreceptor, a stromal enzyme with a transit peptide and no signal peptide,
a nuclear Polycomb methyltransferase. But the detections are observations and
nothing refutes them, and the plasmodesma paper itself estimates that 35% of
its preparation is cytoplasmic contamination. All three are now
`MARK_AS_OVER_ANNOTATED`. Proteome rows that a targeted experiment
contradicts, such as chloroplast on the plasma-membrane transporter ABCG36,
stay REMOVE.

### The term misstates a real observation (2)

- ARATH/APO1, regulation of gene expression (`IMP`): the phenotype behind the
  row is the loss of splicing of chloroplast group II introns. Now `MODIFY` to
  Group II intron splicing, which the review accepts from the same paper.
- ARATH/PAL1, salicylic acid catabolic process (`IMP`): the abstract reports
  that the pal quadruple mutants accumulate much less salicylic acid, so PAL
  feeds its synthesis and the row has the direction reversed. Now `MODIFY` to
  salicylic acid biosynthetic process. The row for lignin catabolic process
  from the same paper stays REMOVE: the abstract reports no lignin result, so
  it was not redirected on an inference.

### Same term on another row of the review (2)

- ARATH/CER1, wax biosynthetic process (`IMP`): the review accepts the term
  from the CER1 cloning paper. This row cites a PMID that resolves to a paper
  on asbestos-related disease, which is an error in the reference and not in
  the claim. Now `ACCEPT`, with the reference recorded as a source defect.
- ARATH/UFO, ubiquitin-protein transferase activity (`IMP`): the IBA row on
  the same term, whose PAINT node this row seeds, is redirected to the adaptor
  activity of an F-box protein. Now `MODIFY` to ubiquitin-like
  ligase-substrate adaptor activity as well.

### A predicted location that an experiment shows (1)

ARATH/CAT2, nucleus (`ISM`): the removal said that no experiment reports
nuclear CAT2. One does: in protoplasts with a nucleus-targeted detector,
CAT2 carrying the eleventh strand of GFP reconstituted fluorescence in the
nucleus, and gave none with a cytosolic detector (full text read). Catalase
acts in the peroxisome, so the row is now `KEEP_AS_NON_CORE`.

### Ancestor of a term the review keeps (1)

ARATH/BRI1, lipid binding (`IEA`, from a keyword): the review redirects its
steroid binding rows to brassinosteroid binding, which GO places under lipid
binding. Now `TOO_GENERAL`.

## REMOVE rows kept, with a corrected record (9)

Six rows gained a source defect (next section). Three rows had no `reason`
and now have one, written from the argument in the row's own summary:
ARATH/DGAT1 and ARATH/FAD2 (nucleus) and ARATH/FAE1 (chloroplast), all
AtSubP predictions for enzymes of the endoplasmic reticulum membrane.

## Source defects

| Review | Rows | Defect | Resource | Confidence | Depth |
|---|---:|---|---|---|---|
| ARATH/LHP1 | 3 | `WRONG_GENE_PRODUCT`: results for the riboflavin enzyme RIBA3 recorded on the chromatin protein LHP1 | UniProt | CONFIRMED | Cached full text and annotation records |
| ARATH/PIN1 | 1 | `WRONG_GENE_PRODUCT`: ER-body localisation of a fragment of BIG recorded on PIN1 | TAIR | CONFIRMED | Every mention in the cached article text, a primer analysis and annotation records |
| ARATH/GSTF11 | 1 | `WRONG_GENE_PRODUCT`, as a query: a clone identified by its identity to another GST, recorded on GSTF11 through an old alias | TAIR | PROBABLE | Cached full text, sequence comparison and annotation records |
| ARATH/MLO2 | 1 | `WRONG_EVIDENCE_CODE`, as a query: predicted compartments recorded as high-throughput direct assays | TAIR | PROBABLE | Cached full text without its supplementary tables, and annotation records |
| ARATH/CER1 | 1 | `WRONG_REFERENCE`: a PMID that resolves to a paper on asbestos | TAIR | CONFIRMED | Title of the cached record and annotation records |

The first four are on rows that stay REMOVE. The CER1 row is the one that is
now accepted.

- **LHP1.** The paper characterises the three RIBA proteins of riboflavin
  synthesis. UniProt made rows from it on one day for RIBA1, RIBA2 and LHP1,
  and none for RIBA3; the three rows on LHP1 are the ones the paper supports
  for RIBA3. The defect asks for them to be moved there.
- **PIN1.** The paper is about a tomato mutant of the BIG gene, and its only
  ER-body result is a fusion of a C-terminal fragment of BIG. The text does not
  say which species the fragment comes from. The cloning primers it prints
  match the coding sequence of Arabidopsis BIG and not that of tomato BIG
  (`genes/ARATH/PIN1/PIN1-bioinformatics`). All three rows that TAIR made
  from the paper are on PIN1.
- **GSTF11.** The paper identifies its clone only by identity to a published
  GST that is GSTF6 or GSTF10. GSTF11 carries the old alias AtGSTF6. The paper
  does not say which of the two it matched, so the defect names no corrected
  gene.
- **MLO2.** The study groups proteins by their SUBAcon predictions. QuickGO
  lists 3,263 rows from it, all `HDA`, all made on one day and all to one of
  eleven compartment terms. The defect applies to the whole set.
- **CER1.** Three rows cite the PMID, on CER1, ECR and FAR3, all for wax
  biosynthetic process. The reference that was meant was not identified.

## Protein binding audit

The 1,286 bare `protein binding` REMOVE rows (177 reviews) are all `IPI`
rows, none is negated and each has a reason. No action changed.

## Close calls and follow-ups

The record marks four retained removals as close calls: ARATH/AG (leaf
development from the expression of AG in a Polycomb mutant), ARATH/EIN3
(histone binding from a paper whose histone-binding assays concern another
protein, with the supplements unread), ARATH/GLCAK1 (pollen tube development
from an author statement that rests on expression) and ARATH/LCR1 (two
keyword rows removed on a paralog-branch argument, beside a broader keyword
row that is marked).

Rows outside this pass that it shows to need another look:

- ARATH/GAI accepts a NOT row for regulation of developmental vegetative
  growth beside an accepted positive row on a descendant term. The RGA review
  removes the same NOT row.
- The rows from the mlo2 paper are now `ACCEPT`, `KEEP_AS_NON_CORE`,
  `MARK_AS_OVER_ANNOTATED` or `UNDECIDED` across nine reviews. One reading of
  the full text would settle them.
- ARATH/PIN1: the accepted auxin transport row from the BIG paper quotes a
  sentence about the tomato BIG mutant.
- ARATH/ECR carries the same wrong PMID as CER1 with no structured defect, and
  FAR3 has no review.
- The complexome study behind the MLO2 defect is cited by 88 rows in the
  Arabidopsis reviews, which are handled row by row with six different
  actions. The set needs one policy. The rows of WHY1 and MLO2 from it carry
  differently typed defects for the same problem.
- ARATH/PAL1 and ARATH/PHYA accept `cytoplasm` rows, which the cytoplasm
  policy does not allow in a eukaryote.

A sweep for transfers of the changed rows to other reviews found none.
