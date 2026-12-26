# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** CANAL
- **Taxon:** Candida albicans SC5314 (NCBITaxon:237561)
- **Gene directory:** CYB5
- **Gene symbol:** CYB5
- **UniProt accession:** A0A1D8PQP7

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-cyb5-topology
- **Source file:** genes/CANAL/CYB5/CYB5-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The subcellular localisation and membrane topology of Candida albicans Cyb5 have not been directly measured, and the question is how far a sequence and comparative analysis can take the assignment beyond transfer from orthologues. Already recorded and not to be re-derived: that this is a small tail-anchored fungal microsomal cytochrome b5, predicted to bind heme through the conserved cytochrome-b5 domain and to sit in the endoplasmic reticulum or microsomal membrane with its heme domain on the cytosolic face, that PTHR19359:SF150 membership and orthology to the S. cerevisiae protein support an ER or microsomal assignment but are transferred or inferred rather than direct data, and that disruption in this organism showed the gene is nonessential but needed for normal ergosterol biosynthesis and wild-type azole tolerance, consistent with an electron-carrier role for sterol oxygenases. Single analysis only. Treat the topology as a prediction problem with testable internal structure rather than a label to transfer. Identify the C-terminal hydrophobic segment, give its boundaries and its hydrophobicity, and say whether its length and composition fit a tail anchor that inserts without crossing the membrane rather than a conventional transmembrane helix; state the criteria used, since that distinction is what determines the final topology. Then apply the charge rules that orient such segments: report the net charge of the short C-terminal tail beyond the hydrophobic segment and of the flanking residues, and say which orientation those charges favour and how strongly, naming the positions and confirming each against the local UniProt record. State whether the heme-binding histidines of the cytochrome-b5 domain are present and where they sit relative to the anchor, since their position fixes which side of the membrane the functional domain occupies. Then ask what the organism-specific evidence can add. State whether any C. albicans proteomic or fractionation dataset detects this protein and in which fraction, naming the datasets, and say plainly if none resolves it, since a published ER-fraction detection would convert an inference into direct evidence and its absence should be reported as a retrieval result rather than as a biological negative. Consider also whether the functional genetics constrains the location: an electron carrier for sterol oxygenases must be in the same membrane as those enzymes, so state where the relevant sterol enzymes of this organism are localised and whether that forces the assignment. Finally give the topology the evidence supports and the strength it deserves, and distinguish clearly between what is predicted, what is transferred from the S. cerevisiae orthologue, and what is measured in this organism. If the assignment remains an inference, say so plainly; that is the expected answer and recording it precisely is the point. Note that this gap is shared verbatim with the Nakaseomyces glabratus orthologue reviewed in this corpus, so state explicitly whether your reasoning would transfer to that protein or whether its sequence differs in any way that matters.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'The subcellular localisation and membrane topology of Candida albicans Cyb5 have not been
  directly measured, and the question is how far a sequence and comparative analysis can take the assignment
  beyond transfer from orthologues. Already recorded and not to be re-derived: that this is a small tail-anchored
  fungal microsomal cytochrome b5, predicted to bind heme through the conserved cytochrome-b5 domain and
  to sit in the endoplasmic reticulum or microsomal membrane with its heme domain on the cytosolic face,
  that PTHR19359:SF150 membership and orthology to the S. cerevisiae protein support an ER or microsomal
  assignment but are transferred or inferred rather than direct data, and that disruption in this organism
  showed the gene is nonessential but needed for normal ergosterol biosynthesis and wild-type azole tolerance,
  consistent with an electron-carrier role for sterol oxygenases. Single analysis only. Treat the topology
  as a prediction problem with testable internal structure rather than a label to transfer. Identify the
  C-terminal hydrophobic segment, give its boundaries and its hydrophobicity, and say whether its length
  and composition fit a tail anchor that inserts without crossing the membrane rather than a conventional
  transmembrane helix; state the criteria used, since that distinction is what determines the final topology.
  Then apply the charge rules that orient such segments: report the net charge of the short C-terminal
  tail beyond the hydrophobic segment and of the flanking residues, and say which orientation those charges
  favour and how strongly, naming the positions and confirming each against the local UniProt record.
  State whether the heme-binding histidines of the cytochrome-b5 domain are present and where they sit
  relative to the anchor, since their position fixes which side of the membrane the functional domain
  occupies. Then ask what the organism-specific evidence can add. State whether any C. albicans proteomic
  or fractionation dataset detects this protein and in which fraction, naming the datasets, and say plainly
  if none resolves it, since a published ER-fraction detection would convert an inference into direct
  evidence and its absence should be reported as a retrieval result rather than as a biological negative.
  Consider also whether the functional genetics constrains the location: an electron carrier for sterol
  oxygenases must be in the same membrane as those enzymes, so state where the relevant sterol enzymes
  of this organism are localised and whether that forces the assignment. Finally give the topology the
  evidence supports and the strength it deserves, and distinguish clearly between what is predicted, what
  is transferred from the S. cerevisiae orthologue, and what is measured in this organism. If the assignment
  remains an inference, say so plainly; that is the expected answer and recording it precisely is the
  point. Note that this gap is shared verbatim with the Nakaseomyces glabratus orthologue reviewed in
  this corpus, so state explicitly whether your reasoning would transfer to that protein or whether its
  sequence differs in any way that matters.'
focus_type: free_text
context: []
reference_id: []
```

## Research Objective

Build a focused report that helps a curator decide whether this hypothesis
should affect the gene review. Address the focus type directly:

1. For an existing GO annotation decision, evaluate whether the current action
   is justified, too strong, too weak, or should change.
2. For a proposed replacement or new GO term, evaluate whether the term is
   biologically supported, too broad, too narrow, or missing key qualifiers.
3. For a computational prediction, evaluate whether the prediction is correct,
   less precise than existing knowledge, uncertain, or likely wrong because of
   paralog overannotation, frequency bias, pathway context, or in vitro-only
   activity.
4. For a core-function hypothesis, evaluate whether the proposed activity,
   process, and location represent the gene product's primary function rather
   than a downstream effect, pleiotropic phenotype, or context-specific role.
5. For a function-assignment hypothesis, evaluate whether the gene product
   directly has the stated GO term/function. Treat the prior review action, if
   any, as intentionally blinded unless it appears in the supplied context.

Use primary literature whenever possible. Prefer PMID citations and include DOI
citations when no PMID is available. Treat reviews and database records as
orientation unless they contain directly relevant synthesized evidence that is
clearly labeled as review-level or database-level support.

Evaluate the hypothesis from the supplied seed context, primary literature, and
publicly accessible bioinformatics resources. Local `*-bioinformatics` analyses,
when they already exist in the repository, are intentionally withheld from this
prompt so the report can be compared against them after the run. Use public
sequence, domain, structure, orthology, localization, interaction, or dataset
checks when they are useful for the specific hypothesis. If a resource or tool
cannot be accessed programmatically, say so plainly; never fabricate a result.
Report computational results conservatively and distinguish direct results from
inference.

## Required Output

### Executive Judgment

Give a concise verdict: supported, partially supported, unresolved, weakly
supported, over-annotated, or refuted. Explain the reasoning and the most
important caveats.

### Evidence Matrix

Create a table with one row per important evidence item:

- Citation (PMID preferred)
- Evidence type (direct assay, mutant phenotype, localization, interaction,
  structural/evolutionary, computational, review/database)
- Supports / refutes / qualifies / competing
- Claim tested
- Key finding
- Organism, tissue, cell type, or assay context
- Confidence and limitations

### GO Curation Implications

State the likely curation action as a lead requiring curator verification. If
GO terms are involved, explain whether the evidence supports an MF, BP, or CC
term, and whether the term should be retained, removed, generalized, made more
specific, or treated as non-core. Avoid using "protein binding" as a final
recommendation unless no more informative term is supported.

### Mechanistic Scope

Describe the immediate molecular or cellular function being tested. Separate
direct gene-product activity from downstream phenotypes, pathway consequences,
developmental outcomes, disease manifestations, or effects inferred only from
loss of function.

### Conflicts and Alternatives

Identify evidence that conflicts with the seed hypothesis or suggests an
alternative interpretation, including paralog confusion, organism-specific
differences, isoform-specific findings, experimental artifacts, or database
carry-over.

### Knowledge Gaps

List explicit uncertainties that matter for curation. For each gap, state what
was checked, why the gap matters, and what evidence or experiment would resolve
it.

### Discriminating Tests

Recommend concrete assays, perturbations, datasets, or comparative analyses that
would most efficiently distinguish this hypothesis from alternatives.

### Curation Leads

Provide candidate updates for the review, clearly labeled as leads requiring
curator verification. Include candidate references with exact snippets to verify,
candidate replacement or new GO terms, possible action changes, suggested
questions, and suggested experiments.

If the provider supports artifacts, save provenance for any analysis you run — the
executed code together with its output (computed values, plot, or table), not just
a summary figure — alongside artifact-friendly tables such as an evidence matrix,
GO decision table, or comparison table. Genuine computed provenance is more
valuable than a hand-drawn summary, and you must not synthesize a figure that
implies an analysis you did not actually run. These artifacts are important
provenance for hypothesis-level review.

**Provider:** openscientist
**Generated:** 2026-12-07T14:56:55.392701

1. PMID:1618763
2. PMID:15973434
3. PMID:12514182
4. PMID:11514630
5. PMID:15328107
6. PMID:19824013
7. PMID:16534748
8. PMID:26928762
9. PMID:10543744
10. PMID:10393548
11. PMID:10390230
12. PMID:35728770
13. PMID:15473366