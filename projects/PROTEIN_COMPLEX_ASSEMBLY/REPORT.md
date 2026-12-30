---
title: "Mining report: how complex assembly terms are used"
---

# How complex assembly terms are used

[Project page](../PROTEIN_COMPLEX_ASSEMBLY.md) · [Recommendations](RECOMMENDATIONS.md)

## Data and test

Annotations come from the GO-DB databases for human (reviewed UniProtKB entries), mouse, rat, zebrafish, fly, worm, budding yeast, fission yeast and Arabidopsis. The latest annotation date in each is 2026-04-28. RNA genes and complexes annotated as entities (3,682 rows, mostly Rfam mappings on spliceosomal RNA copies) are left out, so every count below is for proteins. Rows are GAF rows, and the same claim can appear in several organisms through orthology.

The GO-DB refresh recorded the July 26, 2026 GO Plus release for the ontology closure. The April annotation cutoff describes dates on individual rows. The input manifest records the GAF source and checksum for each database. To reproduce the analysis, load these GAFs with GO-DB at the recorded revision, use the July ontology for the closure tables, and run `scripts/mine_annotations.py` with its DuckDB, PyYAML and Typer dependencies. [GO-DB build and schema](https://github.com/cmungall/go-db/tree/bf705aa890b56b1ab367626b87326eb2f9d33420) · [Input manifest](data/inputs.tsv) · [Rows with a GO-valued output](data/has_output_rows.tsv)

GO states which complex an assembly term builds with the relation *results in assembly of* (`RO:0002588`). Each row then falls into one of three classes:

- **Own complex**: the gene is also annotated `part_of` the complex the term builds, or a subcomplex of it.
- **Not a member**: the term names a complex and the gene has no membership annotation for it. A missing annotation does not prove the protein is not a subunit.
- **No target**: the term does not name a complex. `GO:0065003` itself is the largest case.

## Existing annotations

There are 10,281 assembly rows on 5,568 genes, plus 1,890 rows in the oligomerization branch.

| Class | Experimental | IBA | IEA | Sequence or ortholog | Author or curator statement |
|---|---|---|---|---|---|
| Own complex | 555 | 373 | 580 | 497 | 216 |
| Not a member | 1,020 | 1,021 | 1,038 | 971 | 210 |
| No target | 991 | 863 | 755 | 892 | 299 |

**Evidence.** Mutant phenotype (IMP) is the largest experimental code, with 1,336 rows against 913 for direct assay (IDA). Among own-complex rows, 316 of 555 are IMP or IGI. This is the pattern go-annotation 2213 set out to review in 2018, and the last comment there says the work was not finished.

**Who carries the terms.** Proteins with a chaperone-type function (folding, histone, metal or iron-sulfur chaperone, protein carrier, or chaperone binding) are rare among own-complex genes: 11 of 1,271. Among non-members they are 158 of 2,426. Most non-members therefore have no chaperone annotation either, so a molecular function term cannot be used to recognise assembly factors.

**Where own-complex rows concentrate.** The commonest experimental terms are nucleosome assembly (37 rows), NLRP3 inflammasome complex assembly (32), complex I assembly (30) and nuclear pore complex assembly (24). Budding yeast and human supply 368 of the 555 rows.

**Propagation.** 291 PAINT node and term pairs carry an assembly term across the three classes, and 51 of them place an assembly term on a member of the assembled complex. Electronic own-complex rows come mainly from InterPro2GO (271) and Ensembl orthology (163).

**Extensions.** Only 52 of the 10,281 rows name the assembled complex with `has_output`. The gene is itself a member of that complex in 27 of the 52. Budding yeast supplies 36 of them. `SGF73`, for example, has `GO:0065003` with `has_output(GO:0000124)`, SAGA complex, by IMP, although Sgf73 is a SAGA subunit. The draft rule to add `has_output` is almost unused, and where it is used it does not separate assemblers from subunits.

**The existing chaperone term.** `GO:0051131` chaperone-mediated protein complex assembly is defined as assembly "mediated by chaperone molecules that do not form part of the finished complex". It has 183 rows on 114 genes. This definition is the closest GO comes to a written version of the rule.

Source: `data/annotation_usage.yaml` and `data/own_complex_experimental.tsv`, from `scripts/mine_annotations.py`.

## What an own-complex row means

I read the title and abstract of 32 own-complex IMP and IGI rows, drawn at random with a fixed seed.

| What the abstract shows | Rows |
|---|---|
| Necessity only: the complex is missing or unstable without the protein, or the protein is the material assembled | 14 |
| The protein loads, nucleates, anchors or admits identified other parts | 6 |
| The protein is an assembly factor, and its `part_of` row reflects an intermediate, a precursor or a doubtful membership | 5 |
| Cannot tell from the abstract | 7 |

Fourteen of 32 rows fit the pattern the 2018 discussion warned about (44%, Wilson 95% interval 28%–61%). About a third do not. NDUFAF2, a complex I assembly factor, is flagged only because of a membership row. An own-complex row is therefore a reason to read the paper. It should not trigger removal.

One row needs a full-text check: fission yeast `rps2802` is annotated from PMID:18820293, whose abstract is about Rps2.

Source: `data/calibration_sample.yaml`. These are readings of abstracts by one AI reviewer, so they support a rate estimate and not a correction to any single row.

## AI gene reviews

The project base revision contains 16,404 tracked review files. Of these, 942 have in-scope rows, including 1,687 rows with review decisions. [Gene corpus at the mined revision](https://github.com/ai4curation/ai-gene-review/tree/ae89892fc392190771bfa45f6997288878c67a1e/genes)

| Own-complex rows in our reviews | Total | Kept | Rejected | Other |
|---|---|---|---|---|
| All existing rows | 247 | 229 | 11 | 7 |
| Existing rows with IMP or IGI evidence | 64 | 60 | 2 | 2 |
| `NEW` rows we proposed | 35 | n/a | n/a | n/a |

Kept means `ACCEPT` or `KEEP_AS_NON_CORE`; rejected means `REMOVE` or `MARK_AS_OVER_ANNOTATED`. The two rejected mutant rows are DROME/Atxn7 (SAGA) and human/AFDN (pore complex).

Reading the reasons shows four arguments at work:

1. **Necessity treated as participation.** Structural subunits of complex I (16 rows on 11 genes) and of the dynein arms (17 rows on 7 genes) make up 33 of the 60 kept mutant rows. These structural-subunit counts exclude NDUFAF2, DNAAF19 and DRC1 from the full term-based counts. Typical reasons say that loss prevents assembly, or that the protein is a structural part of what is assembled.
2. **A named step.** human/AHCTF1 recruits the Nup107-160 complex to chromatin, and yeast/RPF2 delivers the 5S particle to the pre-60S ribosome. These reasons would pass the draft rule.
3. **Self-nucleating platforms.** mouse/Nlrp3 and mouse/Casp4 oligomerise in response to a signal, and human/RIPK1 is said to nucleate the ripoptosome.
4. **Consumed material.** The histone reviews state that the chaperone does the work and still accept the histone's row as structural participation.

The `NEW` rows split the same way. Nineteen are *Pseudomonas putida* ribosomal proteins, most argued from an ordered binding step. Four are complex I subunits (NDUFA9, NDUFA10, NDUFB10 and NDUFS6), argued from loss of assembly in knockouts.

**Why this happened.** The repository's participation test lets a protein join a process by "contributing the structure or cofactor activity that a step depends on". Every structural subunit meets that wording for its own complex. Draft CDR PC-11 asks for more: evidence that the subunit acts on other parts. The two rules give opposite answers for the commonest case.

Source: `data/review_decisions.yaml` and `data/review_rows.tsv`, from `scripts/mine_reviews.py`. Reasons were read for the mutant-evidence and `NEW` rows only.

## Case study: SAGA and NuA4 in fission yeast

PMID:31748520 has "assembly" in its title and tests four proteins with different roles. PomBase made no assembly annotation from it. A PomBase curator explained on go-ontology 31629 that the group leader was consulted, and that the study was read as protein folding with a knock-on effect on SAGA.

Filtering the PomBase GAF on column 6 (`PMID:31748520`) returns five molecular-function rows for four gene products. QuickGO reports the same four UniProtKB accessions. The PomBase symbol `hsp90` and the UniProt symbol `swo1` identify the same protein. The input extensions distinguish the two Tti2 rows. [PomBase input and release](data/inputs.tsv) · [QuickGO annotations for the paper](https://www.ebi.ac.uk/QuickGO/annotations?reference=PMID%3A31748520) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6868236/)

| Fission-yeast protein | UniProtKB | GO term | Evidence | Input in PomBase GAF |
|---|---|---|---|---|
| Tra1 | Q9HFE8 | GO:0140463 chromatin-protein adaptor activity | EXP | — |
| Tra2 | Q10064 | GO:0005198 structural molecule activity | EXP | — |
| Tti2 | O94729 | GO:0030674 protein-macromolecule adaptor activity | EXP | Tra1 (SPBP16F5.03c) |
| Tti2 | O94729 | GO:0030674 protein-macromolecule adaptor activity | IMP | Tra2 (SPAC1F5.11c) |
| Hsp90/Swo1 | P41887 | GO:0140662 ATP-dependent protein folding chaperone | EXP | Tra1 (SPBP16F5.03c) |

| Protein | What was shown | Reading |
|---|---|---|
| tti2 (TTT cochaperone) | Loss cuts Tra1 in SAGA about tenfold; TTT is needed for new Tra1 to enter SAGA | Folds one client. The laboratory's later paper (PMID:34686329) finds that maturation precedes association with the partner subunits |
| swo1 (Hsp90) | A weak mutant lowers entry of new Tra1 | General chaperone acting on the same client |
| tra1 (SAGA subunit) | SAGA forms without it; the deubiquitinase module is reduced, and enters after Tra1 | Ordered step. The authors add that Tra1 is "presumably not directly recruiting the DUB module" |
| tra2 (NuA4 subunit) | All 13 NuA4 subunits drop when it is lost | Scaffold. Necessity evidence, best expressed as a scaffold function |

No TTT subunit has an assembly annotation in human, mouse, fly, budding yeast or fission yeast. They carry protein stabilization or `GO:0051083` 'de novo' cotranslational protein folding. The same query does return assembly terms for Hsp90 and for the R2TP subunits, so the absence is not a query fault.

## Limits

- The own-complex test sees only complexes that GO names and memberships that are annotated.
- Counts are of rows. They overweight well-studied complexes and organisms with many propagated annotations.
- The databases predate the latest releases; `GO:0036285` was checked separately in QuickGO.
