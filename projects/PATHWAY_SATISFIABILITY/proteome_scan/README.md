---
title: "Proteome scan: module holes from first-pass UniProt annotation"
maturity: IN_PROGRESS
tags: [PIPELINE]
autolink_gene_symbols: false
---

# Proteome scan

Part of [Pathway satisfiability](../../PATHWAY_SATISFIABILITY.md). `scan.py` evaluates
every module in `modules/` against a UniProt proteome, using only what UniProt already
says about each protein: its GO ids and its PANTHER, InterPro, NCBIfam and Pfam
cross-references. No sequence search is run. The logic is `module_logic.py`; the scan
adds one oracle. The scoring levels, module statuses and taxon scopes are defined in
the docstring of `scan.py`.

`ai-gene-review scan-module` (`src/ai_gene_review/module_scan.py`) answers a different
question: it takes one module and searches target genomes for its members through the
InterPro API and phmmer. This scan runs no search; it takes every module and one
proteome's existing annotation, and evaluates the module logic.

```bash
uv run python projects/PATHWAY_SATISFIABILITY/proteome_scan/scan.py \
    UP000000625 UP000035170 -o projects/PATHWAY_SATISFIABILITY/proteome_scan/results
```

It produces two kinds of lead for a curator:

- **Annotation hole**: a member of the step's family is in the proteome, but no protein
  is annotated to the step's function. The family members are the candidates.
- **Missing step**: nothing matches a step of a module that is otherwise at least 75%
  present with at most two gaps. Members of a sibling PANTHER subfamily are listed as
  paralog candidates.

## Results (run of 2026-12-27)

Eight proteomes, 1,040 modules, GO release 2026-07-26, PANTHER trees of release 19. The
table is the `summary_in_scope` block of each file in `results/`: counts are for
modules in scope (root taxon contains the organism, or no taxon declared). A step
reached through `module_ref` appears in every module that includes it, so holes and
missing steps are counted once per step. "Single" holes have exactly one candidate
protein. Missing steps are the distinct absent steps of near-complete modules.

| Proteome | Organism | Proteins (reviewed) | Satisfied | By family only | Near complete | Holes (single) | Missing steps |
|---|---|---|---|---|---|---|---|
| UP000000625 | *E. coli* K-12 | 4403 (4403) | 179 | 5 | 20 | 11 (6) | 22 |
| UP000000556 | *P. putida* KT2440 | 5527 (745) | 187 | 8 | 22 | 32 (19) | 25 |
| UP000035170 | *Variovorax paradoxus* | 6788 (1) | 128 | 31 | 24 | 85 (54) | 29 |
| UP000001425 | *Synechocystis* PCC 6803 | 3508 (1115) | 81 | 17 | 20 | 32 (25) | 24 |
| UP000002480 | *Rickettsia prowazekii* | 832 (584) | 35 | 10 | 11 | 30 (27) | 12 |
| UP000000805 | *M. jannaschii* | 1786 (1786) | 17 | 4 | 11 | 12 (10) | 18 |
| UP000002311 | *S. cerevisiae* | 6067 (6067) | 168 | 12 | 33 | 32 (16) | 38 |
| UP000006906 | *Chlamydomonas reinhardtii* | 18840 (109) | 122 | 34 | 34 | 75 (42) | 35 |

What the run shows:

- **The control behaves.** Methionine biosynthesis is satisfied in *E. coli*, *P. putida*,
  *V. paradoxus* and yeast, and incomplete in *Synechocystis*, *M. jannaschii* and
  *R. prowazekii*, as the KEGG-ortholog oracle found for the same organisms. Pathways
  *E. coli* lacks (catechol ortho-cleavage, PQQ biosynthesis, benzoate degradation) are
  absent or incomplete.
- **Holes track curation depth.** The unreviewed *Variovorax* proteome has 85 holes
  against 11 for *E. coli*. Typical ones are single-candidate and uncontroversial: the
  four PstSCAB subunits with no phosphate-transporter activity, SecB with no holdase
  activity, the DNA polymerase III clamp loader subunits, TatB/TatC, LptD.
- **Holes in a fully reviewed proteome are mostly not holes.** In *E. coli* the
  candidates are curated proteins of the same family with another activity (AtoD/AtoA
  for 3-oxoadipate CoA-transferase, PaaH for carnitine dehydrogenase). Family
  membership alone does not separate paralogs, so a hole is a lead, not a proposal.
- **Some leads are about the module, not the genome.** *E. coli* flagellar assembly
  reported FliQ and FlgC as missing because the module selected one PANTHER subfamily
  and the *E. coli* proteins sat in another, with the paralog candidates naming them. The two
  steps now also list the sibling subfamily, the NCBIfam model, its InterPro entry and a clade
  node, so the results above no longer show this gap. A
  selector that covers a fused enzyme (the ADP-heptose module lists the GmhA subfamily
  on the HldE steps for a fused representative) offers GmhA as a candidate for the
  kinase step.

## Known occurrences

A missing step and a missing pathway look the same to the scan. What separates them is
whether the organism is known to run the pathway, and a module can now say so in
`occurrences`: a taxon, `PRESENT` or `ABSENT`, and a quoted reference about the organism
itself. When a statement applies to a proteome, the scan adds `known` and a `reading` to
the module's entry:

| Known | Computed status | Reading |
|---|---|---|
| Present | satisfied | `AGREES` |
| Present | satisfied by family only | `ANNOTATION_GAP` |
| Present | near complete, incomplete or absent | `GAP`: a step with nothing, in an organism known to run the pathway |
| Absent | absent or incomplete | `AGREES` |
| Absent | satisfied, by family only, or near complete | `OVER_CALL`: family and function matches reached too far |
| Either | rests on steps the proteome cannot judge | `UNDECIDED` |

Three statements are recorded so far, all about *Escherichia coli*, and all three agree
with the scan of K-12:

| Module | Known | Scan | Source |
|---|---|---|---|
| `pqq_biosynthesis` | Absent | incomplete (6 of 9 steps) | PMID:9353919 |
| `bacterial_nonhomologous_end_joining` | Absent | incomplete (4 of 7 steps) | PMID:20133858 |
| `tetrahydrofolate_biosynthesis` | Present | satisfied | PMID:17873082 |

No `GAP` or `OVER_CALL` has been recorded yet. The over-calls seen in *E. coli*
(β-ketoadipate, carnitine, sarcosine, ParABS) have no occurrence statement, because no source stating
the absence outright was found.

## Modules with no declared taxon

`propose_taxa.py` drafts a root taxon for each of the 226 modules that declare none, from
the organisms of the proteins the module names. The draft is `undeclared_taxa.yaml`; no
module was edited.

- 102 name proteins from several organisms, and the proposal is their lowest common
  ancestor. For 51 of these that ancestor is the root of cellular life, so the module is
  already as wide as it can be and needs no taxon.
- 114 name proteins from a single organism (110 of them human). No scope can be inferred
  from that: the organism says where the module was curated, and a curator has to decide
  how far it applies.
- 10 name no protein.

## Limits

- Presence permits a step; it does not show the pathway runs.
- Only steps with a GO function or a PANTHER, InterPro, NCBIfam or Pfam selector can be
  judged in another organism. Steps grounded only by another organism's accession are
  assumed present, so they never raise a hole and can hide one.
- A function step counts as held when any protein carries the term, whatever its
  evidence; for an unreviewed proteome that is mostly electronic annotation.
- Modules whose root taxon is a single other organism are counted but not detailed,
  although many (central metabolism curated in human or yeast) do apply.
- Near-complete is a threshold on step counts, not a statement about biology: the
  *E. coli* list includes pathways the organism does not have.
