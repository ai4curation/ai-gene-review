# Pseudoenzyme literature search

A reproducible search for experimental evidence that a protein lacks the
catalytic activity of its enzyme family, run for issue #7440. The aim is GO NOT
annotations for those activities and a benchmark built from them.

## Files

| File | What it is |
|---|---|
| `queries.yaml` | The eight Europe PMC queries, the common filter (no reviews, no preprints) and the two date windows |
| `search.py` | Runs every query in each window and writes the two files below |
| `search-results.tsv` | One row per paper: first publication date, window, open full text, three abstract screens, the queries that found it, title |
| `search-log.yaml` | Run date, exact query strings, hit count and records retrieved for each query and window |
| `triage_schema.yaml` | LinkML schema for the triage records and their categories |
| `triage.yaml` | The curator's reading of each triaged paper: category, text read, positive control, proposed NOT term |

Rerun with:

```bash
uv run python projects/PSEUDOENZYMES/literature_search/search.py
uv run linkml-validate -s projects/PSEUDOENZYMES/literature_search/triage_schema.yaml \
  -C TriageSet projects/PSEUDOENZYMES/literature_search/triage.yaml
```

Abstracts are cached under `.cache/pseudoenzyme-search/` (git-ignored). A rerun
on a later day returns more papers, because Europe PMC keeps indexing.

## Run of 2026-12-01

The "recent" window starts on 2025-06-01. The benchmark specs in this
repository declare training cutoffs of 2026-03-01 (`rawsci:gemini-4-neon`) and
2026-06-01 (several predictors, including Opus 5.5); others declare none.
Papers first published on or after 2026-06-01 postdate every declared cutoff;
papers from 2025-06 to 2026-05 are recent but may have been read.

| Query | Recent hits (2025-06-01 to 2026-12-01) | Earlier hits (2015 to 2025-05-31) |
|---|---|---|
| Q01 pseudoenzyme | 53 | 273 |
| Q02 pseudokinase | 709 | 3,697 (400 newest retrieved) |
| Q03 pseudophosphatase | 27 | 115 |
| Q04 pseudoprotease | 32 | 185 |
| Q05 pseudo-GTPase/ATPase | 7 | 28 |
| Q06 other pseudo-enzymes | 35 | 202 |
| Q07 catalytically inactive homolog | 23 | 99 |
| Q08 lacks activity | 35 | 107 |
| Unique papers | 886 | 1,328 |
| Absence screen matched | 62 | 239 |

Europe PMC searches full text where it has it, so the pseudokinase query
returns many passing mentions. The absence screen (`screens()` in `search.py`)
only orders papers for reading. Triage comes from reading the paper.

## Triage

`triage.yaml` holds 88 papers: all 61 recent papers that matched the absence
screen (62 records, as one paper was returned both as a PubMed and an AGRICOLA
record; `search-results.tsv` keeps both rows), 14 other recent papers and 13
earlier ones chosen by title. Categories:

| Category | Meaning | Papers |
|---|---|---|
| A_ABSENCE_SHOWN | Activity assayed and absent, with an active family member or positive control working in the same assay | 10 |
| A_UNVERIFIED | Absence reported, but blocked: no control or full text (6), or the UniProt accession is unresolved (4); see `blocker` | 10 |
| B_RESIDUES_LOST_NOT_TESTED | Catalytic residues lost, or a structure incompatible with catalysis, with no assay | 10 |
| C_REDUCED_OR_OTHER_SUBSTRATE | Reduced activity, activity on another substrate, or an inactive domain within an active protein | 7 |
| D_LOOSE_OR_RESTATED | "Pseudo" or "inactive" used loosely, or inactivity restated from earlier work | 23 |
| E_OFF_TARGET | Engineered catalytic-dead mutants, disease variants, or unrelated uses of the phrase | 28 |

Only category A_ABSENCE_SHOWN leads to a NOT annotation. Two of its ten papers
(OTULINL, with OTULIN as the control, and PADI6, with PAD4) already have NOT rows
in GOA: the triage recovers both known negatives. The other eight give the NOT
rows proposed in gene reviews (`proposed_not_term`, `review_path`).
`contradicted_annotations` lists each live GOA row (term, evidence code,
reference) that a NOT contradicts. `domain_level` marks inactive domains of
active proteins.

| Gene | NOT term(s) | Contradicts | Kind |
|---|---|---|---|
| PHLPP2 | GO:0004722 | EXP, EXP, IBA, IEA | dispute with experimental rows |
| PTPRU | GO:0004725 | IDA, IMP, IBA, IEA; NAS on child GO:0005001 | dispute with experimental rows |
| LSF1 (Arabidopsis) | GO:0019203 | IMP, IEA | dispute with an experimental row |
| PSKH2 | GO:0004674 | IBA, IEA; IEA on GO:0106310 (protein serine kinase; is_a protein kinase, not a child of GO:0004674) | correction of propagated rows |
| PRSS23 | GO:0004252 | IEA | correction of an electronic row |
| EEPD1 | GO:0003906 | none | prospective |
| AAGAB | GO:0003924, GO:0005525 | none | prospective |
| TBCK | GO:0016887 | none | prospective (kinase and ATP-binding rows handled by REMOVE) |

Three of the reviews existed before the search (AAGAB, TBCK, PRSS23; PR #7447),
and five are new (PHLPP2, PTPRU, EEPD1, PSKH2, LSF1; PR #7448), all now merged.
The full texts read for category A are cached in `publications/`; the abstract
cache under `.cache/` holds abstracts only.

## Limits

- The 674 recent hits found only by the pseudokinase query, without the absence
  screen, were not read (mostly passing full-text mentions).
- 226 of the 239 screened earlier papers were not read. This is probably where
  the next proposals are: the 13 earlier papers read, chosen by title as the
  strongest, gave four of the eight NOT proposals, against four from the 61
  recent screened papers.
- bioRxiv was not searched.
- `triage.yaml` records the absence claims as rationales, not verbatim quotes;
  the quotes are in the gene reviews' NOT rows, where `just validate-quotes`
  checks them.
