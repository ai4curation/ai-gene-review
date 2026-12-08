---
title: "Receptor Kinase Inheritance — Ontology History and Tracker Search"
autolink_gene_symbols: false
---

# Ontology history and tracker search

Back to [the project page](../RECEPTOR_KINASE_INHERITANCE.md).

**Bottom line.** The `is_a` links from the ligand-named receptor terms to the kinase
classes are as old as the archived record goes (2004). Three later changes made the
inherited kinase easier to miss and then harder to remove: the 2003 definition rewrite
that took the kinase out of the text, the 2022 rewrite that reduced the definitions to
"combining with an X receptor ligand", and the 2024 EC broadMatch mappings, which treat
the ligand-named terms as catalytic activities, including the non-catalytic type III
TGF-beta term. None of the tracker tickets linked from these terms discusses non-kinase
receptors.

## Sources

- **QuickGO term history** (`/QuickGO/services/ontology/go/terms/{id}/history`) for the
  30 terms in the three branches. QuickGO's record of relations starts at 2008-04-01,
  so a relation shown as "Updated" on that date is a baseline, not a change.
- **Archived GO releases** from `release.geneontology.org`: go-basic or
  gene_ontology.obo for 2004-03-01 through 2026-08-05, and the full `go.obo` for
  2021-02-01, 2022-03-22, 2024-09-08 and 2025-10-10, compared stanza by stanza. The
  current-state checks used the PURL `go.obo` (data-version releases/2026-07-26,
  published in the 2026-08-05 release). Re-checked on 2026-12-07: the PURL still served
  that file, unchanged, so it was the current release on the date recorded as
  `ontology_state_verified`.
- **The go-ontology tracker**: the term-tracker items on the affected terms
  (go-ontology 23056, 28520, 30980, 28176), go-ontology 28340 and 5829, read in full
  from the public issue pages, plus web searches for earlier discussion of
  co-receptors, betaglycan, neuropilin and pseudokinases. We could not run a full-text
  search of the tracker from here; a GO editor's search may find tickets this missed.

## Timeline

| Date | Change | Source |
|---|---|---|
| 2002-11-27 | Definitions describe gene products: GO:0005009 "a type I membrane protein with tyrosine kinase activity"; GO:0005020 "a type III transmembrane receptor kinase" | QuickGO history |
| 2003-05-14 to 2004-01-03 | Rewritten to "combining with X to initiate a change in cell activity"; the kinase leaves the text | QuickGO history |
| 2004-03-01 | Earliest archived release: every ligand-named term is already `is_a` GO:0004714 or GO:0004675 | release archive |
| 2007-10-25 | GO:0004714 and GO:0004675 defined as catalysis of the kinase reaction | QuickGO history |
| 2008-11-22 | GO:0070123 *TGF-beta receptor activity, type III* created under GO:0005024, defined as facilitating ligand binding to the type I and II receptors | QuickGO history |
| 2011-01-30 | GO:0004714 and GO:0004675 redefined as "combining with a signal and transmitting [it] ... by catalysis of" the kinase reaction | QuickGO history |
| 2011-08-18 | Ligand-named terms renamed "X-activated receptor activity"; definitions gain "transmitting the signal across the plasma membrane" | QuickGO history |
| 2012-02-05 | GO:0005024 TGF-beta receptor activity gains the serine/threonine kinase catalysis clause in its own definition. Its child GO:0070123 had inherited that catalysis through GO:0004675 since its creation in 2008; from now on the direct parent's text, which a curator reads, states it too | QuickGO history |
| 2012-03-24, 2012-04-29 | GO:0005020 SCF and GO:0005011 M-CSF receptor activity gain a tyrosine kinase catalysis clause. Of the other tyrosine-kinase-branch terms, only boss and collagen receptor activity carry one | QuickGO history |
| 2015-07-11 | GO:0098821 BMP receptor activity created under GO:0004675 | QuickGO history |
| 2022-03-22 (QuickGO 2022-04-05) | go-ontology 23056: labels revert to "X receptor activity" and definitions become "combining with an X receptor ligand"; the ligand is to be captured with `has_input` | go-ontology 23056 |
| 2024-07-18 to 2024-08-16 | EC xrefs added: EC:2.7.10.1 on 16 tyrosine-kinase-branch terms, EC:2.7.11.30 on 7 serine/threonine-branch terms including GO:0070123 | QuickGO history; 2024-09-08 release; go-ontology 28520 |
| 2025-11-07 | QuickGO records those xrefs as deleted; in the OBO they became `property_value: skos:broadMatch` and are still present | QuickGO history; 2026-07-26 go.obo |
| 2025-10 to 2025-11 | go-ontology 30980 removes logical definitions from catalytic activity terms. The receptor terms had none; their `is_a` links were asserted throughout | go-ontology 30980; full go.obo 2021-2025 |

## What each tracker item was about

- **go-ontology 23056** (2022, FlyBase). Started as a request to obsolete *gurken
  receptor activity* and to define EGF receptor activity by "epidermal growth factor
  receptor ligand", so the ligand need not have an EGF fold. It was then applied to the
  other ligand-named receptor terms, with the labels changed to name the receptor
  rather than the agonist. Kinase parentage was not discussed. The change made the
  definitions more general about the ligand and silent about the mechanism, which is
  when a co-receptor most plainly fits the text.
- **go-ontology 28520** (2024-2025). "Catalytic activity terms with no cross
  references": every catalytic activity term without an EC got the nearest EC as
  exactMatch or broadMatch. The ligand-named receptor terms were swept in because their
  `is_a` makes them catalytic activity terms; 22 of the 30 terms carry this tracker
  item. This is the recent change that matches the suspicion behind this project: the
  inherited kinase was made explicit as an EC mapping, without a check that each term
  describes a kinase.
- **go-ontology 30980** (2025). Removing logical definitions from catalytic activity
  terms. On six of these terms as a tracker item; no change to their parents.
- **go-ontology 28176** (2024). MetaCyc xrefs that map to several GO terms made
  broadMatch. Only GO:0004714 is involved, via its exactMatch to EC:2.7.10.1.
- **go-ontology 28340** (2024-2026). The source list for 28520; no receptor terms in
  the part of it on the issue page.
- **go-ontology 5829** (2009). TGF-beta, BMP and SMAD pathway terms; about processes,
  not receptor activities.

## What did not change

- The `is_a` parents of the ligand-named terms, in any release we compared.
- GO:0070123's parent, since its creation.
- The textual definitions of the FGF, insulin, IGF, VEGF, PDGF, EGF, HGF, BDNF and
  ephrin receptor terms never named catalysis; in the current release 5 of the 26 ligand-named terms do (SCF, M-CSF, boss, collagen, TGF-beta).

## Current state (releases/2026-07-26)

GO:0005009, as an example:

```
id: GO:0005009
name: insulin receptor activity
def: "Combining with insulin receptor ligand and transmitting the signal across the plasma membrane to initiate a change in cell activity." [ISBN:0198506732]
is_a: GO:0004714 ! transmembrane receptor protein tyrosine kinase activity
is_a: GO:0016500 ! protein-hormone receptor activity
relationship: has_part GO:0043559 ! insulin binding
relationship: part_of GO:0008286 ! insulin receptor signaling pathway
property_value: skos:broadMatch EC:2.7.10.1
```

GO:0070123:

```
id: GO:0070123
name: transforming growth factor beta receptor activity, type III
def: "Combining with transforming growth factor beta to initiate a change in cell activity; facilitates ligand binding to type I and type II TGF-beta receptors." [GOC:BHF, GOC:mah, PMID:9759503]
is_a: GO:0005024 ! transforming growth factor beta receptor activity
property_value: skos:broadMatch EC:2.7.11.30
```
