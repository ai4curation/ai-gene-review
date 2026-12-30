# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** CANAL
- **Taxon:** Candida albicans SC5314 (NCBITaxon:237561)
- **Gene directory:** BTS1
- **Gene symbol:** BTS1
- **UniProt accession:** A0A1D8PNS6

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-bts1-localisation
- **Source file:** genes/CANAL/BTS1/BTS1-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The subcellular location of Candida albicans Bts1 has not been established, and the question is how far sequence and comparative analysis can take the assignment beyond transfer from orthologues, and whether it can take it anywhere at all. Already recorded and not to be re-derived: that this is the conserved geranylgeranyl diphosphate synthase of the fungal/animal FPP/GGPP synthase family, in the PTHR12001 SF44 GGPP synthase clade, expected to form the C20 allylic isoprenoid geranylgeranyl diphosphate as a branch-point donor for protein geranylgeranylation and other isoprenoid end products; that a PubMed search on 2026-11-23 found no direct C. albicans BTS1 localization paper; and that PAINT does not propagate a cellular-component term on the SF44 GGPP synthase node. Single analysis only. Enumerate the targeting signals this sequence does and does not carry, and give positions and scores rather than impressions: a C-terminal PTS1 peroxisomal tripeptide and its PTS1 consensus match, a cleavable mitochondrial presequence, a signal peptide, and any transmembrane segment, confirming each residue you name against the local UniProt record. Trans-prenyltransferases are soluble alpha-helical-bundle enzymes, so the expected answer is that none of these is present, and the critical point is what follows from that: the absence of a targeting signal is not evidence of a cytosolic location, it is the absence of evidence, and defaulting to cytosol on that basis is a recognised prediction error. Say so explicitly if that is where the analysis lands. Then ask what the comparative evidence can add, and be precise about its structure rather than counting it as several lines. State what has actually been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method, including any reported peroxisomal or lipid-droplet association as distinct from a diffuse cytosolic signal, and then ask the discriminating question: does the C. albicans protein retain or lack the specific sequence feature that the S. cerevisiae localisation depends on? If the S. cerevisiae location rests on a feature C. albicans lacks, the transfer fails and should be reported as failing; if it rests on no identified feature, then orthology, family membership and sequence analysis are one inference checked three ways and not three independent supporting lines. Then ask what organism-specific evidence exists: state whether any C. albicans proteomic, fractionation or organellar dataset detects this protein and in which fraction, naming the datasets and endpoints queried with the date, and report an absence as a retrieval result rather than as a biological negative. Consider whether the enzymology constrains the location: a branch-point prenyl donor consumed by protein geranylgeranyltransferases and by downstream isoprenoid enzymes must be made in a compartment those consumers can draw from, so state where those consumers are experimentally placed in this organism specifically, and say plainly if they are themselves placed only by inference, in which case the argument cannot close. Finally state whether a cellular-component assignment can be made at all. If the honest answer is that no compartment can be assigned and the existing ND cellular_component statement is the correct record, say that plainly; that is a real result and more useful than a default. Do not propose a GO cellular-component term the analysis cannot support, do not treat absence of a targeting signal as positive evidence for the cytosol, and do not let orthology transfer be restated as independent sequence support.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: |-
  The subcellular location of Candida albicans Bts1 has not been established, and the question is how far sequence and comparative analysis can take the assignment beyond transfer from orthologues, and whether it can take it anywhere at all. Already recorded and not to be re-derived: that this is the conserved geranylgeranyl diphosphate synthase of the fungal/animal FPP/GGPP synthase family, in the PTHR12001 SF44 GGPP synthase clade, expected to form the C20 allylic isoprenoid geranylgeranyl diphosphate as a branch-point donor for protein geranylgeranylation and other isoprenoid end products; that a PubMed search on 2026-11-23 found no direct C. albicans BTS1 localization paper; and that PAINT does not propagate a cellular-component term on the SF44 GGPP synthase node. Single analysis only. Enumerate the targeting signals this sequence does and does not carry, and give positions and scores rather than impressions: a C-terminal PTS1 peroxisomal tripeptide and its PTS1 consensus match, a cleavable mitochondrial presequence, a signal peptide, and any transmembrane segment, confirming each residue you name against the local UniProt record. Trans-prenyltransferases are soluble alpha-helical-bundle enzymes, so the expected answer is that none of these is present, and the critical point is what follows from that: the absence of a targeting signal is not evidence of a cytosolic location, it is the absence of evidence, and defaulting to cytosol on that basis is a recognised prediction error. Say so explicitly if that is where the analysis lands. Then ask what the comparative evidence can add, and be precise about its structure rather than counting it as several lines. State what has actually been measured for the Saccharomyces cerevisiae orthologue Bts1 and by what method, including any reported peroxisomal or lipid-droplet association as distinct from a diffuse cytosolic signal, and then ask the discriminating question: does the C. albicans protein retain or lack the specific sequence feature that the S. cerevisiae localisation depends on? If the S. cerevisiae location rests on a feature C. albicans lacks, the transfer fails and should be reported as failing; if it rests on no identified feature, then orthology, family membership and sequence analysis are one inference checked three ways and not three independent supporting lines. Then ask what organism-specific evidence exists: state whether any C. albicans proteomic, fractionation or organellar dataset detects this protein and in which fraction, naming the datasets and endpoints queried with the date, and report an absence as a retrieval result rather than as a biological negative. Consider whether the enzymology constrains the location: a branch-point prenyl donor consumed by protein geranylgeranyltransferases and by downstream isoprenoid enzymes must be made in a compartment those consumers can draw from, so state where those consumers are experimentally placed in this organism specifically, and say plainly if they are themselves placed only by inference, in which case the argument cannot close. Finally state whether a cellular-component assignment can be made at all. If the honest answer is that no compartment can be assigned and the existing ND cellular_component statement is the correct record, say that plainly; that is a real result and more useful than a default. Do not propose a GO cellular-component term the analysis cannot support, do not treat absence of a targeting signal as positive evidence for the cytosol, and do not let orthology transfer be restated as independent sequence support.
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
**Generated:** 2026-12-08T05:35:54.438856

1. PMID:14562095
2. PMID:7665600
3. PMID:23493556
4. PMID:11914276
5. PMID:14576278
6. PMID:16823961
7. PMID:24769239
8. PMID:32403198
9. PMID:10101267
10. PMID:27707890
11. PMID:10759500
12. PMID:16823372
13. PMID:9450962
14. PMID:10515935
15. PMID:6363386
16. PMID:16407407
17. PMID:38442003
18. PMID:42003614
19. PMID:10376828
20. PMID:10633104
21. PMID:31131706
22. PMID:18467040
23. PMID:38472305
24. PMID:22161327
25. PMID:38734059