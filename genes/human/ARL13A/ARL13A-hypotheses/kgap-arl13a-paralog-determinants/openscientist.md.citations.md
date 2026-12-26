# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** ARL13A
- **Gene symbol:** ARL13A
- **UniProt accession:** Q5H913

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-arl13a-paralog-determinants
- **Source file:** genes/human/ARL13A/ARL13A-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

Whether human ARL13A retains any of the ciliary functions of its paralog ARL13B is unknown, and the question is whether sequence and comparative analysis can decide it, given that every functional annotation ARL13A carries by phylogenetic inference rests on experiments done on ARL13B-type proteins. Already recorded and not to be re-derived: that ARL13A (Q5H913) is a 290-residue Arf-family small GTPase in a PANTHER subfamily separate from ARL13B; that it lacks the conserved catalytic glutamine used for GTP hydrolysis by Arf-family GTPases; that in zebrafish embryos overexpressed tagged Arl13a localises to mitotic spindle microtubules and the midbody and to a subset of cilia, that its expression pattern diverges from arl13b, and that it is not required in the retina; and that loss-of-function variants appear among cheetah genes carrying premature stop codons. Single analysis only. The question is a determinant-by-determinant one, so do not answer it by overall similarity or by a percentage identity. ARL13B's established activities each depend on identifiable sequence features: a guanine-nucleotide exchange activity towards ARL3, ciliary membrane anchoring by N-terminal palmitoylation, ciliary targeting through a C-terminal RVxP motif, and a coiled-coil plus proline-rich C-terminal extension that ARL13A's length makes unlikely to be present in full. Take each in turn, name the residues in ARL13B's own numbering and then in ARL13A's through an alignment whose basis you state, say what ARL13A actually carries at each position, and confirm every ARL13A residue you name against the local UniProt record. Then calibrate rather than inspect: for each determinant, state whether its functional requirement was actually tested by mutagenesis in ARL13B or is inferred from structure or from the motif literature, and say which determinants would survive the loss you find. A determinant whose requirement was never tested cannot support a strong conclusion in either direction, and you should say so where that is the case. Then ask what the paralogy means. State when the ARL13A and ARL13B duplication occurred and what the gene's fate has been since: whether ARL13A is intact across vertebrates or shows lineage-specific pseudogenisation, what fraction of sampled genomes carry premature stops or frameshifts, and whether the coding sequence shows the signature of purifying selection or of relaxed constraint. Give the sampled species and the counts rather than the generalisation. The cheetah observation is one data point, so state whether it is isolated or part of a pattern. Then ask whether the catalytic glutamine loss is decisive: say whether other Arf-family members lacking it are known to be nucleotide-binding but hydrolysis-dead, whether ARL13B's own ciliary functions require ARL13A-type hydrolysis or only nucleotide binding, and whether a hydrolysis-dead paralog could still act as an ARL3 exchange factor, which is a distinct activity from its own GTPase cycle. Finally state whether any molecular function or biological process can be assigned to ARL13A, and whether the phylogenetically inferred ciliary annotations should stand. If the honest answer is that nothing beyond GTP binding is supported and that the inherited ciliogenesis and receptor-targeting annotations rest entirely on ARL13B experiments, say that plainly; a verdict that the inherited terms are unsupported for this paralog is a real and useful result. Do not convert a conserved fold into a conserved function, do not treat partial ciliary localisation of an overexpressed tagged protein as evidence of a ciliary function, and do not propose a GO term for an activity the analysis cannot place in this paralog specifically.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'Whether human ARL13A retains any of the ciliary functions of its paralog ARL13B is unknown,
  and the question is whether sequence and comparative analysis can decide it, given that every functional
  annotation ARL13A carries by phylogenetic inference rests on experiments done on ARL13B-type proteins.
  Already recorded and not to be re-derived: that ARL13A (Q5H913) is a 290-residue Arf-family small GTPase
  in a PANTHER subfamily separate from ARL13B; that it lacks the conserved catalytic glutamine used for
  GTP hydrolysis by Arf-family GTPases; that in zebrafish embryos overexpressed tagged Arl13a localises
  to mitotic spindle microtubules and the midbody and to a subset of cilia, that its expression pattern
  diverges from arl13b, and that it is not required in the retina; and that loss-of-function variants
  appear among cheetah genes carrying premature stop codons. Single analysis only. The question is a determinant-by-determinant
  one, so do not answer it by overall similarity or by a percentage identity. ARL13B''s established activities
  each depend on identifiable sequence features: a guanine-nucleotide exchange activity towards ARL3,
  ciliary membrane anchoring by N-terminal palmitoylation, ciliary targeting through a C-terminal RVxP
  motif, and a coiled-coil plus proline-rich C-terminal extension that ARL13A''s length makes unlikely
  to be present in full. Take each in turn, name the residues in ARL13B''s own numbering and then in ARL13A''s
  through an alignment whose basis you state, say what ARL13A actually carries at each position, and confirm
  every ARL13A residue you name against the local UniProt record. Then calibrate rather than inspect:
  for each determinant, state whether its functional requirement was actually tested by mutagenesis in
  ARL13B or is inferred from structure or from the motif literature, and say which determinants would
  survive the loss you find. A determinant whose requirement was never tested cannot support a strong
  conclusion in either direction, and you should say so where that is the case. Then ask what the paralogy
  means. State when the ARL13A and ARL13B duplication occurred and what the gene''s fate has been since:
  whether ARL13A is intact across vertebrates or shows lineage-specific pseudogenisation, what fraction
  of sampled genomes carry premature stops or frameshifts, and whether the coding sequence shows the signature
  of purifying selection or of relaxed constraint. Give the sampled species and the counts rather than
  the generalisation. The cheetah observation is one data point, so state whether it is isolated or part
  of a pattern. Then ask whether the catalytic glutamine loss is decisive: say whether other Arf-family
  members lacking it are known to be nucleotide-binding but hydrolysis-dead, whether ARL13B''s own ciliary
  functions require ARL13A-type hydrolysis or only nucleotide binding, and whether a hydrolysis-dead paralog
  could still act as an ARL3 exchange factor, which is a distinct activity from its own GTPase cycle.
  Finally state whether any molecular function or biological process can be assigned to ARL13A, and whether
  the phylogenetically inferred ciliary annotations should stand. If the honest answer is that nothing
  beyond GTP binding is supported and that the inherited ciliogenesis and receptor-targeting annotations
  rest entirely on ARL13B experiments, say that plainly; a verdict that the inherited terms are unsupported
  for this paralog is a real and useful result. Do not convert a conserved fold into a conserved function,
  do not treat partial ciliary localisation of an overexpressed tagged protein as evidence of a ciliary
  function, and do not propose a GO term for an activity the analysis cannot place in this paralog specifically.'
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
**Generated:** 2026-12-23T09:41:06.742641

1. PMID:27432890
2. PMID:11320243
3. PMID:42636066
4. PMID:36652335
5. PMID:20231383
6. PMID:22375025
7. PMID:39821281
8. PMID:28848045
9. PMID:26551564
10. PMID:30009987