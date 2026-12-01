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

The "recent" window starts on 2025-06-01. The only model training cutoff
declared in this repository's benchmarks is 2026-06-01 (Opus 5.5), so papers
first published on or after that date postdate it; papers from 2025-06 to
2026-05 are recent but may have been read by that model.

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
| C_REDUCED_OR_OTHER_SUBSTRATE | Reduced activity, activity on another substrate, or an inactive domain within an active protein | 5 |
| D_LOOSE_OR_RESTATED | "Pseudo" or "inactive" used loosely, or inactivity restated from earlier work | 25 |
| E_OFF_TARGET | Engineered catalytic-dead mutants, disease variants, or unrelated uses of the phrase | 28 |

Only category A_ABSENCE_SHOWN leads to a NOT annotation. Two of its ten papers
(OTULINL, PADI6) already have NOT rows in GOA. The other eight give the NOT
rows proposed in the gene reviews named in `triage.yaml` (`proposed_not_term`,
`review_path`; AAGAB also gets NOT GTP binding). Three of those reviews existed
before the search (AAGAB, TBCK, PRSS23); for TBCK and PRSS23 they had already
removed the positive electronic rows, and the NOT row is added alongside those
REMOVE actions. The other five reviews are new (PHLPP2, PTPRU, EEPD1, PSKH2,
Arabidopsis LSF1). For TBCK the NOT is limited to ATP hydrolysis, the only
negative in the paper with a positive control.
