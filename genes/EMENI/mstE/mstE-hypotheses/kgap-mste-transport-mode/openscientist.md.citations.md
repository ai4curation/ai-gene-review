# Citations for Research Query

**Query:** # AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** EMENI
- **Taxon:** Aspergillus nidulans FGSC A4 (NCBITaxon:227321)
- **Gene directory:** mstE
- **Gene symbol:** mstE
- **UniProt accession:** Q5B0S0

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** kgap-mste-transport-mode
- **Source file:** genes/EMENI/mstE/mstE-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

It is unknown whether Aspergillus nidulans MstE moves D-glucose by facilitated diffusion or by proton symport, and the question is whether sequence and comparative analysis can decide the transport mode, calibrated against transporters whose mode has actually been measured. Already recorded and not to be re-derived: that MstE (AN5860) is a 562-residue sugar porter of the major facilitator superfamily with twelve predicted transmembrane helices, that it mediates the low-affinity component of D-glucose uptake, that it is expressed in germinating conidia and hyphae under glucose and other repressing carbon sources in a CreA-dependent way, that an MstE-sGFP fusion localises to the cell periphery, that deleting mstE abolishes the low-affinity glucose uptake component without a morphological phenotype, and that a local analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already argues against, without proving the absence of, XylE-type proton coupling. No uncoupler, proton-flux or electrophysiological measurement has been reported for MstE. Single analysis only. Go further than the local analysis by making the comparison a calibrated one rather than a single-sequence inspection. Identify the specific residues that distinguish measured proton-coupled sugar porters from measured uniporters within this family, naming them in their own source numbering and then in MstE's numbering via an alignment you state the basis of, and confirm every MstE residue you name against the local UniProt record. The canonical discriminator is the acidic proton donor-acceptor in the first transmembrane helix, present in proton-coupled members and replaced by a neutral residue in uniporters, together with the charge-pair geometry of the A-motif between the N- and C-terminal halves; treat these as hypotheses to test rather than rules to apply, and report what MstE actually carries at each. Then calibrate: assemble a panel of sugar porters whose transport mode has been experimentally determined, both symporters and uniporters, score the same positions in all of them, and state how well the discriminator separates the two classes in that panel. A discriminator that misclassifies members of the panel cannot settle MstE, and you should say so plainly if that is what you find. Report where MstE falls, and whether it falls cleanly or at a boundary. Then ask what the clade adds: state what is actually measured for other SF92 members, naming Neurospora crassa GLT-1 specifically and saying whether its transport mode was measured or only inferred, and resist restating one inference as several lines of support. Consider also whether the kinetics constrain the answer: MstE carries the low-affinity component, and state whether low-affinity and high-affinity fungal hexose transporters differ systematically in transport mode across cases where both the affinity and the mode were measured, giving the cases rather than the generalisation, and say whether that association is strong enough to carry weight here or is merely suggestive. Finally state whether a molecular-function assignment can be made. If the honest answer is that the mode cannot be determined from sequence and the inherited carbohydrate:proton symporter activity should not be applied to MstE, say that plainly; a verdict that the inherited term is unsupported is a real and useful result. Do not convert a residue-pattern prediction into a transport-mode annotation, do not treat the low-affinity correlation as mechanism, and do not propose a proton symporter molecular-function term unless the analysis supports proton coupling in this protein specifically.

## Term and Decision Context

No specific term context supplied.

## Reference Context

No specific reference context supplied.

## Source Context YAML

```yaml
hypothesis: 'It is unknown whether Aspergillus nidulans MstE moves D-glucose by facilitated diffusion
  or by proton symport, and the question is whether sequence and comparative analysis can decide the transport
  mode, calibrated against transporters whose mode has actually been measured. Already recorded and not
  to be re-derived: that MstE (AN5860) is a 562-residue sugar porter of the major facilitator superfamily
  with twelve predicted transmembrane helices, that it mediates the low-affinity component of D-glucose
  uptake, that it is expressed in germinating conidia and hyphae under glucose and other repressing carbon
  sources in a CreA-dependent way, that an MstE-sGFP fusion localises to the cell periphery, that deleting
  mstE abolishes the low-affinity glucose uptake component without a morphological phenotype, and that
  a local analysis (file:EMENI/mstE/mstE-bioinformatics/RESULTS.md) already argues against, without proving
  the absence of, XylE-type proton coupling. No uncoupler, proton-flux or electrophysiological measurement
  has been reported for MstE. Single analysis only. Go further than the local analysis by making the comparison
  a calibrated one rather than a single-sequence inspection. Identify the specific residues that distinguish
  measured proton-coupled sugar porters from measured uniporters within this family, naming them in their
  own source numbering and then in MstE''s numbering via an alignment you state the basis of, and confirm
  every MstE residue you name against the local UniProt record. The canonical discriminator is the acidic
  proton donor-acceptor in the first transmembrane helix, present in proton-coupled members and replaced
  by a neutral residue in uniporters, together with the charge-pair geometry of the A-motif between the
  N- and C-terminal halves; treat these as hypotheses to test rather than rules to apply, and report what
  MstE actually carries at each. Then calibrate: assemble a panel of sugar porters whose transport mode
  has been experimentally determined, both symporters and uniporters, score the same positions in all
  of them, and state how well the discriminator separates the two classes in that panel. A discriminator
  that misclassifies members of the panel cannot settle MstE, and you should say so plainly if that is
  what you find. Report where MstE falls, and whether it falls cleanly or at a boundary. Then ask what
  the clade adds: state what is actually measured for other SF92 members, naming Neurospora crassa GLT-1
  specifically and saying whether its transport mode was measured or only inferred, and resist restating
  one inference as several lines of support. Consider also whether the kinetics constrain the answer:
  MstE carries the low-affinity component, and state whether low-affinity and high-affinity fungal hexose
  transporters differ systematically in transport mode across cases where both the affinity and the mode
  were measured, giving the cases rather than the generalisation, and say whether that association is
  strong enough to carry weight here or is merely suggestive. Finally state whether a molecular-function
  assignment can be made. If the honest answer is that the mode cannot be determined from sequence and
  the inherited carbohydrate:proton symporter activity should not be applied to MstE, say that plainly;
  a verdict that the inherited term is unsupported is a real and useful result. Do not convert a residue-pattern
  prediction into a transport-mode annotation, do not treat the low-affinity correlation as mechanism,
  and do not propose a proton symporter molecular-function term unless the analysis supports proton coupling
  in this protein specifically.'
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
**Generated:** 2026-12-18T06:44:32.829572

1. PMID:28617850
2. PMID:16402921
3. PMID:14717659
4. PMID:28115989
5. PMID:33509260
6. PMID:36354936
7. PMID:24581151
8. PMID:24751997
9. PMID:16418173
10. PMID:12702245
11. PMID:10427054
12. PMID:8318258
13. PMID:12677461
14. PMID:8647137