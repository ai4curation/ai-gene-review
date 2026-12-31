---
title: "AlphaFold Database Integration for Gene Annotation Review"
maturity: IN_PROGRESS
tags: [PIPELINE]
# BGC enzyme abbreviations ("act KS-CLF", "EryCII-CIII"), not gene symbols.
autolink_exclude: [act, CLF, cIII]
sidecars:
  slide_charts:
    - ALPHAFOLD/slides/afdb-workflow.svg
    - ALPHAFOLD/slides/bgc-iptm.svg
manifest:
  slides:
    - href: ALPHAFOLD/slides/ALPHAFOLD-slides.html
      description: AI generated
  artifacts:
    - href: https://claude.ai/artifact/HZk3XAMM2N7tXrZpBvsb1H
      title: Project brief
---

# AlphaFold Database Integration for Gene Annotation Review

**Bottom line:** A monomer pipeline exists and has been piloted; the complex half
and the schema question are still open. `ai-gene-review alphafold` fetches an
AFDB model — for a gene folder, or for a bare accession with no folder here, which
is how a rule's members are reached — and reports how confidently the model
places each curated feature a GO claim might rest on: an active site, a binding
residue, a transmembrane helix, a domain. The
[ten-gene pilot](ALPHAFOLD/plddt-placement-pilot.md) answers this page's third
action item: on ten reviews picked because the call turned on such a feature, the
report **changed no annotation action**. It corroborated two, was silent on six,
raised one hypothesis, and on a pseudogene-derived ORF (ATP6AP1L, `PE 2`) a
confident model pointed the wrong way. The limit is systematic rather than
incidental — pLDDT cannot distinguish a dead active site from a live one, and a
substituted catalytic residue is no longer annotated as an active site, so a
feature-driven check never looks at it. Claims about **architecture** (a truncated
kinase domain, a transmembrane helix present or absent) are the ones it does
address. The report also now places **disulfide pairings** from the coordinates
themselves — the first check here read from geometry rather than from confidence —
and on a twelve-entry sweep it was quiet almost everywhere (141 of 151 pairings
`bonded`), which is itself the finding: AlphaFold trained on the structures those
bonds were curated from. The
[rule-review pilot](ALPHAFOLD/rule-review-pilot.md) then answered the ARBA/UniRule
half of that action item on eleven members of four rules, and found the fit better
there than on gene reviews, because rules are split on architecture — but it also
found that confidence on a `TRANSMEM` row cannot tell an anchor from a helix the
model packed into a folded domain, and that six of the eleven carry the very
features the rule under review asserts. The first of those is now **read rather
than left to the reviewer**: each membrane segment carries where it sits in the
model's ordered blocks, which separates the Mtr cohort's two real anchors from its
three mispredicted interior helices and leaves known single-pass anchors (ERBB2,
TREM2, glycophorin A) on the anchor side. Still undone: predicted complexes,
catalytic-site geometry, and any schema
field for structural evidence. The one worked complex use is in the
[BGC project](BGC.md), where predicted complexes from a published AF3 screen
corroborated three experimentally known enzyme complexes; AlphaFold models also
appear ad hoc in a few per-gene bioinformatics analyses.

We want this because predicted structures could test annotation claims on the
genes that have no experimental structure (1,580 of 2,529 pipeline genes in the
PDB inventory); see the [PDB project](PDB.md) for the
experimental-structure counterpart.

## Overview

The AlphaFold Database (AFDB) now includes proteome-scale quaternary structure predictions (protein complexes), not just monomers. This creates opportunities to use predicted structural information as evidence when reviewing GO annotations and ARBA rules.

Reference: Han, Tsenkov, Venanzi et al. "AlphaFold Database expands to proteome-scale quaternary structures" (NVIDIA Digital Biology / EBI)

## Use Cases

### 1. Structural Validation of GO Annotations

When reviewing GO annotations (especially Molecular Function and Cellular Component), AFDB structures can validate or challenge claims:

- **Binding site annotations**: Does the predicted structure actually have the binding pocket for the claimed substrate? AFDB + predicted ligand binding sites can confirm GO MF annotations (e.g., "ATP binding" should have a recognizable nucleotide-binding fold).
- **Complex membership**: AFDB quaternary structures show which proteins form complexes. This directly validates GO CC annotations (e.g., "proteasome complex") and can flag ARBA rules that assign complex membership to proteins absent from predicted complexes.
- **Enzyme active sites**: For ARBA rules assigning catalytic activity GO terms, the predicted structure can show whether active site residues are present and correctly positioned.

### 2. Cross-Species Annotation Transfer Confidence

ARBA rules often transfer annotations across species based on sequence similarity (InterPro signatures). AFDB adds a structural dimension:

- If the predicted structure of a target protein is structurally similar to the source (not just sequence-similar), the annotation transfer is higher confidence.
- Conversely, if structures diverge despite sequence similarity (e.g., different fold topology), the rule should be flagged for manual review.
- This is especially relevant for distant homologs where sequence identity is low but structural conservation may still hold.

### 3. Protein-Protein Interaction Evidence

The new quaternary structure predictions can:

- Validate or challenge "protein binding" (GO:0005515) annotations — does the predicted complex interface actually exist?
- Provide structural evidence for signaling pathway annotations — do the predicted interaction surfaces make biological sense?
- Identify which interaction partners are biologically plausible vs. artifacts of sequence-based transfer rules.

**Worked example — the BGC project (`BGC.md`):** Moriwaki et al. (bioRxiv 2025.10.26.684697)
ran a genome-scale AF3/MMseqs2 complex screen over 2,437 MIBiG BGCs and used predicted
heteromeric interfaces (ipTM ≥ 0.6; ipSAE to disambiguate paralog look-alikes) to assign
function to "uncharacterized" cluster proteins. We use it as one line of evidence in the BGC
exemplar reviews (PqsBC ipTM 0.95 / PDB 5DWZ; act KS-CLF 0.96 / 1TQY; EryCII-CIII 0.92 / 2YJN),
treating high-ipTM hits as hypotheses that **corroborated** experimentally established complexes
rather than driving the call. Caveat reinforced by their own validation set: real PDB-confirmed
complexes can score low (false negatives), so absence of a high-ipTM prediction is not evidence
against a complex.

### 4. Disorder / Intrinsically Disordered Region Context

AFDB per-residue confidence scores (pLDDT) mark disordered regions:

- Annotations about structured protein domains should not map to low-confidence (disordered) regions.
- Membrane protein annotations should correlate with predicted transmembrane helices.
- "DNA binding" or "RNA binding" annotations can be cross-checked against predicted nucleic acid binding surfaces.

### 5. Flagging Structurally Implausible ARBA Rules

Some ARBA rules assign GO terms that are structurally implausible for the target proteins:

- Rule assigns "transmembrane transport" but AFDB shows no transmembrane helices.
- Rule assigns "kinase activity" but predicted structure lacks a kinase fold.
- Rule assigns membership in a specific complex but quaternary predictions don't include the target protein.

These structural mismatches can serve as independent evidence for recommending rule deprecation or modification.

## Practical Integration

### API Access

AFDB entries can be fetched per UniProt accession:

```bash
# Monomer structure
curl https://alphafold.ebi.ac.uk/api/prediction/{uniprot_id}

# Download PDB/mmCIF
curl https://alphafold.ebi.ac.uk/files/AF-{uniprot_id}-F1-model_v4.pdb

# Per-residue confidence (pLDDT) is in the B-factor column of the PDB file
```

### Integration with Review Workflow

For each gene in an ARBA rule review:

1. **Fetch AFDB entry** via UniProt accession (already available from the UniProt record in the gene folder)
2. **Extract structural features**: fold classification, predicted binding sites, transmembrane regions, disordered regions (pLDDT < 70)
3. **Compare against GO terms** being assigned by the rule
4. **Flag mismatches** in the review output

### What is implemented (`ai-gene-review alphafold`)

Steps 1 and 2 exist for monomers, over a gene folder's cached UniProt record
(`src/ai_gene_review/alphafold/`):

```bash
uv run ai-gene-review alphafold fetch human PTEN     # cache the prediction record + PDB model
uv run ai-gene-review alphafold report human PTEN    # YAML report, cache-only
uv run ai-gene-review alphafold cache-status human PTEN
```

The report gives the model-wide mean pLDDT and AFDB band fractions, the ordered
and low-confidence spans, and one row per curated feature — `ACT_SITE`,
`BINDING`, `SITE`, `DNA_BIND`, `ZN_FING`, `DOMAIN`, `MOTIF`, `COILED`,
`TRANSMEM`, `INTRAMEM`, `SIGNAL`, `TRANSIT`, `PROPEP`, `CHAIN`, `REGION` — with a
`well_ordered` / `partly_ordered` / `likely_disordered` verdict. Caveats are
emitted for an AFDB fragment, a model built on another sequence version or
isoform, cleaved segments, and an entry below `PE 1`.

`TRANSMEM` and `INTRAMEM` carry a second row each, because confidence on a
membrane segment is the one figure the claim cannot be read from: an anchor and a
helix buried in a folded domain both come out `well_ordered`, and in the rule
pilot the mispredicted one scored *higher*. The extra row says where the model
put the segment instead — which ordered block holds it, how much ordered sequence
that block keeps on either side, how many membrane segments share it, and whether
a low-confidence linker separates the block from the rest of the protein — as
`own_ordered_block`, `shared_ordered_block`, `within_larger_block`,
`not_in_ordered_block` or `out_of_range`. None of those is a verdict on the
annotation: a signal-anchored protein with one large ordered ectodomain reads as
`within_larger_block` too, and on a polytopic protein the blocks split between
helices, so `segments_in_entry` says when a row has to be read with the others.

`DISULFID` is handled separately, because a pairing cannot be judged from
confidence at all: averaging pLDDT over the range between the two cysteines
scores the intervening loop. Each pairing instead gets an Sγ–Sγ and a Cα–Cα
distance and a `bonded` / `adjacent` / `separated` / `unpaired` verdict read from
the coordinates. Two refinements came out of running it on real entries: an
`/note="Alternate"` pairing is flagged as one of a mutually exclusive set, since
a single model forms one of them and necessarily leaves the others open (ENDOU,
six of fourteen rows), and an interchain row reports the distance to the nearest
modelled cysteine instead of a pair distance, which is all a monomer can say
about it (ARTN Cys187, 7.62 Å, so the model leaves it free).

Steps 3 and 4 are deliberately **not** automated. The pilot's reading is that a
verdict means different things for different feature types — `likely_disordered`
is a red flag on a domain and the expected state for a linear motif or a protease
cleavage site — so the report is an input a reviewer reads, never an annotation
action. Nothing in it belongs in a review YAML as evidence on its own.

### Evidence Type

AFDB-derived evidence would be classified as:
- `evidence_source: COMPUTATIONAL` (predicted structure, not experimental)
- Could reference the AFDB accession as a dataset
- pLDDT confidence scores provide a built-in quality metric

## Relationship to Other Projects

- **BGC** (`BGC.md`): genome-scale AF3/MMseqs2 predicted BGC complexes used as PPI/complex-membership evidence in biosynthetic-gene-cluster enzyme reviews; see also `PROTEIN_COMPLEX_FUNCTIONS.md`.
- **dismech**: AFDB structures could enrich disease mechanism entries — e.g., showing how a mutation disrupts a predicted protein interface (relevant to the STRUCTURAL_BIOLOGY project)
- **NAM (New Approach Methodologies)**: AFDB is a computational NAM — predicted structures as alternatives to experimental structure determination
- **linkml-term-validator**: Could potentially validate that GO MF terms are structurally plausible for the annotated protein

## Action Items

Tracker: issue 3959.

- [x] Add AFDB lookup to the gene review bioinformatics pipeline (fetch structure per UniProt ID) — `ai-gene-review alphafold fetch`
- [x] Create a skill or script that extracts structural features relevant to GO term validation — `ai-gene-review alphafold report`
- [x] Pilot: does structural evidence change the review outcome? — [ten gene reviews](ALPHAFOLD/plddt-placement-pilot.md) and [eleven members of four rules](ALPHAFOLD/rule-review-pilot.md); it changed none, but spoke in three of the four rules, where architecture is what a rule is split on
- [ ] Explore using AFDB quaternary structures for complex membership validation
- [x] Evaluate whether pLDDT-based disorder prediction adds value for flagging incorrect domain annotations — yes, but narrowly: it separates ordered modules from disordered context (ATXN7L3B) and mature chains from pro-regions (ARTN), and says nothing about whether a confidently folded domain is active
- [ ] Consider adding structural evidence as a field in the gene review YAML schema — the pilot argues against a field for now: nothing in the report supports an annotation on its own

Opened by the pilot:

- [x] Accept a bare UniProt accession, so rule members outside `genes/` can be reported on — `just afdb-fetch P9WIE5` / `just afdb-report P9WIE5`; the accession form caches the UniProt flat file beside the model, since there is no gene folder to read one from
- [x] Read a membrane segment's position in the span decomposition, not just its confidence — the rule pilot's second finding, since an anchor and a buried helix both score `well_ordered`; each `TRANSMEM`/`INTRAMEM` row now carries its ordered block, the ordered flanks on each side, the segments sharing it and the separating linker. It splits the Mtr cohort the way the rule review argued (O27227, Q58261 `own_ordered_block`; O27134, D9PXT1, D3E0P6 `within_larger_block`) and leaves ERBB2, TREM2 and glycophorin A on the anchor side
- [ ] Flag the features a rule member carries *from the rule under review* — the pilot's first finding, and the one still left to the reader: six of eleven members' `TRANSMEM`/`BINDING` rows are `ECO:0000255|HAMAP-Rule:...` from the rule being assessed, which the report prints without knowing it is circular
- [ ] Catalytic-site **geometry**, not just confidence — the check every pseudoenzyme case needed and none got (active-site distances, or Foldseek against a characterised active homolog)
- [x] Place `DISULFID` pairings by Cα–Cα distance (ARTN's cystine knot is the worked case) — done by Sγ–Sγ with Cα–Cα beside it and as the fallback; ARTN's three knot bonds all come out `bonded` at 2.03–2.04 Å and its interchain Cys187 `unpaired`. On twelve disulfide-rich entries (151 pairings) the only pairing flagged was PROS1 161–171, a `PROSITE-ProRule` bond the model leaves 5.73 Å open at pLDDT 89
