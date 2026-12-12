---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T20:17:38.951461'
end_time: '2026-11-28T20:43:35.407231'
duration_seconds: 1556.46
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: ABAT
  gene_symbol: ABAT
  uniprot_accession: P80404
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: mtdna-nucleoside-salvage-role
  hypothesis_text: ABAT (4-aminobutyrate aminotransferase) has a direct enzymatic
    role in the mitochondrial nucleoside salvage pathway that converts deoxyribonucleoside
    diphosphates to triphosphates, such that loss of ABAT causes mitochondrial DNA
    depletion independently of its GABA transaminase activity
  term_context: '- Test this single question: is there independent evidence (other
    laboratories, patient tissue mtDNA copy number, knockout or inhibitor data, protein-protein
    interaction and co-essentiality data) for or against a nucleotide-metabolic or
    mtDNA-maintenance role of ABAT, and is a PLP-dependent class-III aminotransferase
    fold mechanistically capable of nucleoside diphosphate phosphorylation?'
  reference_context: '- PMID:25738457'
  source_file: genes/human/ABAT/ABAT-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: ABAT (4-aminobutyrate aminotransferase) has a\
    \ direct enzymatic role in the mitochondrial nucleoside\n  salvage pathway that\
    \ converts deoxyribonucleoside diphosphates to triphosphates, such that loss of\
    \ ABAT\n  causes mitochondrial DNA depletion independently of its GABA transaminase\
    \ activity\nfocus_type: free_text\ncontext:\n- 'Test this single question: is\
    \ there independent evidence (other laboratories, patient tissue mtDNA\n  copy\
    \ number, knockout or inhibitor data, protein-protein interaction and co-essentiality\
    \ data) for or\n  against a nucleotide-metabolic or mtDNA-maintenance role of\
    \ ABAT, and is a PLP-dependent class-III aminotransferase\n  fold mechanistically\
    \ capable of nucleoside diphosphate phosphorylation?'\nreference_id:\n- PMID:25738457"
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 3
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: f6031213-056a-47d8-916c-a7e77efe6277
provider_job_url: https://www.openscientist.io/job/f6031213-056a-47d8-916c-a7e77efe6277
run_metadata:
  job_id: f6031213-056a-47d8-916c-a7e77efe6277
citation_count: 22
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35216295
  relevance_assessed: 22
  on_topic: 7
  off_topic: 3
  off_topic_references:
  - PMID:19194884
  - PMID:23392925
  - PMID:27607415
  needs_review: true
  validator_version: 0.3.1rc1
artifact_count: 14
artifact_sources:
  openscientist_artifacts_zip: 14
artifacts:
- filename: final_report.html
  path: openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_ABAT_GO_decision_table.csv
  path: openscientist_artifacts/provenance_ABAT_GO_decision_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ABAT GO decision table
- filename: provenance_ABAT_GO_term_lookup.csv
  path: openscientist_artifacts/provenance_ABAT_GO_term_lookup.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ABAT GO term lookup
- filename: provenance_ABAT_evidence_matrix.csv
  path: openscientist_artifacts/provenance_ABAT_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ABAT evidence matrix
- filename: provenance_abat_sw_homology.csv
  path: openscientist_artifacts/provenance_abat_sw_homology.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist abat sw homology
- filename: provenance_besse2015_citing_papers.csv
  path: openscientist_artifacts/provenance_besse2015_citing_papers.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist besse2015 citing papers
- filename: provenance_plot_1.json
  path: openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
---

## Question

# AIGR Gene Hypothesis Deep Research

You are evaluating one focused gene curation hypothesis for AI Gene Review.
This is not a general gene overview. Use the seed hypothesis and source context
below to search for evidence that supports, refutes, narrows, or competes with
the proposed curation decision.

## Target Gene

- **Organism code:** human
- **Taxon:** Homo sapiens (NCBITaxon:9606)
- **Gene directory:** ABAT
- **Gene symbol:** ABAT
- **UniProt accession:** P80404

## Focus

- **Focus type:** free_text
- **Hypothesis slug:** mtdna-nucleoside-salvage-role
- **Source file:** genes/human/ABAT/ABAT-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

ABAT (4-aminobutyrate aminotransferase) has a direct enzymatic role in the mitochondrial nucleoside salvage pathway that converts deoxyribonucleoside diphosphates to triphosphates, such that loss of ABAT causes mitochondrial DNA depletion independently of its GABA transaminase activity

## Term and Decision Context

- Test this single question: is there independent evidence (other laboratories, patient tissue mtDNA copy number, knockout or inhibitor data, protein-protein interaction and co-essentiality data) for or against a nucleotide-metabolic or mtDNA-maintenance role of ABAT, and is a PLP-dependent class-III aminotransferase fold mechanistically capable of nucleoside diphosphate phosphorylation?

## Reference Context

- PMID:25738457

## Source Context YAML

```yaml
hypothesis: ABAT (4-aminobutyrate aminotransferase) has a direct enzymatic role in the mitochondrial nucleoside
  salvage pathway that converts deoxyribonucleoside diphosphates to triphosphates, such that loss of ABAT
  causes mitochondrial DNA depletion independently of its GABA transaminase activity
focus_type: free_text
context:
- 'Test this single question: is there independent evidence (other laboratories, patient tissue mtDNA
  copy number, knockout or inhibitor data, protein-protein interaction and co-essentiality data) for or
  against a nucleotide-metabolic or mtDNA-maintenance role of ABAT, and is a PLP-dependent class-III aminotransferase
  fold mechanistically capable of nucleoside diphosphate phosphorylation?'
reference_id:
- PMID:25738457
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


## Output

# ABAT and the mitochondrial nucleoside salvage hypothesis: a curation-focused evaluation

**Target:** human ABAT, 4-aminobutyrate aminotransferase, UniProt P80404, NCBITaxon:9606
**Source file:** `genes/human/ABAT/ABAT-ai-review.yaml`, selector `free-text`
**Hypothesis slug:** `mtdna-nucleoside-salvage-role`
**Reference context:** [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)

**Seed hypothesis under test:** ABAT has a direct enzymatic role in the mitochondrial nucleoside salvage pathway that converts deoxyribonucleoside diphosphates to triphosphates, such that loss of ABAT causes mitochondrial DNA depletion independently of its GABA transaminase activity.

---

## Summary

The seed hypothesis bundles three claims that come apart under test, and they receive different verdicts. The molecular claim, that ABAT itself converts dNDPs to dNTPs, is **refuted** on structural and evolutionary grounds. The phenotypic claim, that ABAT loss lowers mitochondrial DNA copy number, is **weakly supported** and traces to a single laboratory. The independence claim, that an ABAT mitochondrial role exists separable from GABA catabolism, is **partially supported** by one independent experimental line, but that line is a gain-of-function rescue with no nucleotide measurement and does not support the specific mechanism proposed.

The decisive computational result is a fold argument. The UniProt P80404 feature table lists only pyridoxal phosphate binding (Lys357 Schiff base, residues 164-165 and 381), a [2Fe-2S] site (163, 166) and one substrate site (220). There is no ATP or GTP binding site, no P-loop, no ATP-grasp domain and no catalytic phosphohistidine. Domain assignment is Pfam PF00202 with InterPro IPR005814 and IPR004631, the class-III PLP aminotransferase fold. A Smith-Waterman local alignment of ABAT against five mitochondrial nucleotide kinases returned scores of 28 to 40, inside a shuffled-sequence null distribution of 28 to 41, while true class-III homologs scored 181 (human OAT, P04181) and 282 (*Escherichia coli* GabT, P22256). A PLP-dependent transaminase has no machinery for phosphoryl transfer from a nucleoside triphosphate, and ABAT has no detectable kinship with any enzyme that does.

The second decisive result is a replication audit. Europe PMC returned 138 papers citing [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/), of which 133 had retrievable abstracts. Automated screening found 33 that mention ABAT or GABA transaminase, 35 that mention mtDNA, and only 5 that mention both. One of those five is from the originating laboratory, two are reviews (one sharing an author with the seed paper), and two are cardiac studies from a single lineage sharing an author with each other. In eleven years, no paper assays ABAT-dependent dNDP to dNTP conversion, independently replicates the reported co-immunoprecipitation with salvage proteins, or measures mtDNA copy number in ABAT-deficient patient tissue from an independent group. QuickGO (42 annotations for P80404), IntAct (12 distinct partners) and STRING (top 60 partners) contain no nucleotide-metabolism or mtDNA-maintenance link. The claim is widely repeated and singly sourced. A parsimonious alternative explains the phenotype without a second catalytic function: reduced GABA-shunt flux into succinyl-CoA ligase, which is physically coupled to mitochondrial nucleoside diphosphate kinase, a route independently established as a cause of mtDNA depletion.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Verdict: refuted as stated for the direct enzymatic claim; weakly supported and single-source for the mtDNA depletion phenotype; partially supported for a GABA-independent mitochondrial role.**

The hypothesis as written cannot be curated as a molecular function. Decomposing it:

| Sub-claim | Verdict | Basis |
|---|---|---|
| C1. ABAT directly converts dNDP to dNTP | <i class="fa-circle-xmark"></i> Refuted | No nucleotide site, no P-loop, no ATP-grasp, no catalytic phosphohistidine in P80404; homology to NME4, NME2, TK2, DGUOK and DTYMK sits inside a shuffled null; no in vitro kinase assay exists in 138 citing papers |
| C2. ABAT loss causes mtDNA depletion | <i class="fa-triangle-exclamation"></i> Weakly supported, single laboratory | Reported in [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/) and the same-lab follow-up [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/); no independent patient-tissue measurement found |
| C3. The mitochondrial role is independent of GABA transaminase activity | <i class="fa-circle-check"></i> Partially supported, wrong direction | [PMID: 35216295](https://pubmed.ncbi.nlm.nih.gov/35216295/) shows protection persists with GABA catabolic activity inhibited, but by over-expression rescue and with no nucleotide readout |

The most important caveats. First, absence of database annotation is weak evidence on its own, and I treat the QuickGO, IntAct and STRING silence as corroborating rather than decisive. Second, the fold argument refutes direct catalysis; it does not exclude a non-catalytic scaffolding or complex-assembly contribution to the salvage machinery, which is the reading that the word "facilitate" in the seed paper's own abstract permits. Third, the orthology argument (ABAT orthogroup absent from *Saccharomyces cerevisiae* and *Schizosaccharomyces pombe*, both of which maintain mtDNA) constrains universality, not metazoan-specific possibility. Fourth, DepMap co-essentiality could not be queried, so the co-essentiality component of the stated question is unanswered rather than answered negatively.

---

## Key findings

### F1. ABAT has no nucleotide-kinase fold <i class="fa-circle-xmark"></i>

The seed hypothesis requires ABAT to transfer a phosphoryl group from a nucleoside triphosphate donor to a nucleoside diphosphate acceptor. Every enzyme class that does this carries recognisable machinery: nucleoside diphosphate kinases use a ping-pong mechanism through a Pros-phosphohistidine intermediate (NME2 His118, NME4 His151); deoxyribonucleoside kinases and nucleoside monophosphate kinases use a P-loop; succinyl-CoA ligase uses an ATP-grasp domain (SUCLA2 residues 61-288). ABAT carries none of them.

I ran Smith-Waterman local alignment (BLOSUM62, gap open 11, gap extend 1) of the 500-residue human ABAT sequence against seven comparators, each with a three-times shuffled-sequence null. The positive controls behave as expected. Human ornithine aminotransferase OAT (P04181), the closest human class-III paralog, scored 181 against a null of 39 ± 4.4 (z = 32.6). *E. coli* GabT (P22256), the bacterial GABA transaminase, scored 282 against a null of 34 ± 6.4 (z = 39.0). The nucleotide kinases do not. NME4 (O00746) scored 37 against a null of 30 ± 3.6. NME2 (P22392) scored 40 against a null of 28 ± 0.6 (the z value here is inflated by a degenerate null standard deviation at n = 3 shuffles, so the raw score comparison carries the weight, not the z). TK2 (O00142) scored 35 against a null of 41 ± 7.2, below its own null. DGUOK (Q16854) scored 29 against a null of 34 ± 2.3. DTYMK (P23919) scored 28 against a null of 37 ± 4.6. All five kinase raw scores fall inside the 28 to 41 shuffled-null band, against 181 to 282 for genuine class-III homologs.

{{figure:plot_1.png|caption=Smith-Waterman local alignment scores of human ABAT (P80404) against class-III PLP aminotransferases and against mitochondrial nucleotide kinases, each with a shuffled-sequence null. True homologs OAT and GabT score 181 and 282. NME4, NME2, TK2, DGUOK and DTYMK score 28 to 40, inside the null band.}}

The UniProt feature table agrees. P80404 lists pyridoxal phosphate binding at Lys357 (Schiff base) with contact residues 164-165 and 381, a [2Fe-2S] site at residues 163 and 166, and a single substrate site at residue 220. CATALYTIC ACTIVITY comments cite EC 2.6.1.19 (4-aminobutyrate:2-oxoglutarate transaminase) and EC 2.6.1.22 ((S)-3-amino-2-methylpropionate transaminase) and nothing else. The DISEASE comment cites GABA-transaminase deficiency (MIM 613163) only. By contrast, NME2 and NME4 each carry a Pros-phosphohistidine active site plus 10 to 18 annotated nucleotide-binding residues, and SUCLA2 carries an annotated ATP-grasp domain spanning residues 61-288.

The seed paper's own abstract states that "Nucleoside rescue and co-IP experiments pinpoint that ABAT functions in the mitochondrial nucleoside salvage pathway to facilitate conversion of dNDPs to dNTPs." The verb is "facilitate". The fold analysis shows that whatever "facilitate" means here, it is not direct phosphoryl transfer by ABAT.

### F2. No database links ABAT to nucleotide metabolism or mtDNA maintenance <i class="fa-circle-xmark"></i>

A QuickGO query for UniProtKB:P80404 returned 42 distinct annotations (25 BP, 8 CC, 9 MF). Zero terms match "kinase", "nucleotide", "nucleoside", "DNA" or "phosphotransfer". The molecular function terms are GO:0034386 (4-aminobutyrate:2-oxoglutarate transaminase activity, IDA from [PMID: 10407778](https://pubmed.ncbi.nlm.nih.gov/10407778/) and PMID:15528998), GO:0030170 (pyridoxal phosphate binding, IDA from PMID:15650327), GO:0047298 ((S)-3-amino-2-methylpropionate transaminase activity, ISS) and GO:0032145 (succinate-semialdehyde dehydrogenase binding, ISS). Cellular component terms are mitochondrion, mitochondrial matrix and GO:0032144 (4-aminobutyrate transaminase complex).

IntAct returned 23 interaction records for P80404 covering 12 distinct partners: ARMH1, ASGR1, CRK, EPHX1, GPM6A, HCN1, MAPT, NUFIP1, SEC22C, SERINC1, SYBU, ZSCAN29. None is a nucleotide-metabolism or mtDNA-maintenance protein. The co-immunoprecipitation partners reported in the seed paper were never deposited in IntAct, so a curator cannot inspect them.

STRING for human ABAT, top 60 partners by combined score, is dominated by GABA and aldehyde metabolism: ALDH5A1 (0.998), ALDH7A1 (0.979), GAD1 (0.978), ALDH6A1 (0.976), GAD2 (0.974). I tested the 60 partners against a 33-gene reference set of nucleotide and mtDNA-maintenance genes (NME1-6, TK2, DGUOK, RRM1, RRM2, RRM2B, TYMP, SLC25A33, SLC25A36, MPV17, POLG, POLG2, TWNK, TFAM, SSBP1, DNA2, MGME1, SUCLA2, SUCLG1, SUCLG2, CMPK2, AK2, AK3, AK4, DTYMK, ADK, TK1, SAMHD1). Zero overlap.

Eleven years after the seed paper, no GO curator has created a nucleoside salvage or mtDNA maintenance annotation for ABAT, and the reported interactions have not entered any public interaction resource or been recovered by high-throughput screens. Database silence is weak evidence taken alone. Across three independent resources it indicates the nucleotide-metabolic role has not been adopted by curators or reproduced by unbiased screens.

### F3. The pharmacological arm has a competing explanation: taurine depletion <i class="fa-scale-balanced"></i>

The seed paper used vigabatrin-induced mtDNA depletion in photoreceptor cells, rescued by dNTP supplementation, as pharmacological support for an ABAT nucleotide role. Vigabatrin is an irreversible suicide inhibitor of ABAT, so the inference requires that its retinal effects run through ABAT's proposed nucleotide function. An independent line of work reaches a different mechanism for the same toxicity.

In vigabatrin-treated rats and mice, plasma taurine was 67% below control, and taurine supplementation reduced all components of the retinal lesion in both species; among six vigabatrin-treated infants, plasma taurine was low in three and undetectable in two. The authors conclude that "These results indicate that vigabatrin generates a taurine deficiency responsible for its retinal phototoxicity" ([PMID: 19194884](https://pubmed.ncbi.nlm.nih.gov/19194884/)). A follow-up states that "a taurine depletion induced by the antiepileptic drug, vigabatrin, was incriminated in its retinal toxicity leading to the RGC loss" and shows that pharmacologically blocking the taurine transporter alone reproduces retinal ganglion cell loss ([PMID: 23392925](https://pubmed.ncbi.nlm.nih.gov/23392925/)). Chemical taurine depletion with guanidoethane sulfonate, without any vigabatrin, caused 36% S-opsin cone loss, 27% L-opsin cone loss and 12% RGC loss with retinal thinning on OCT: "This study confirms that taurine depletion causes RGC and cone loss" ([PMID: 27607415](https://pubmed.ncbi.nlm.nih.gov/27607415/)).

ABAT also transaminates beta-alanine and other beta-amino substrates, so inhibiting it perturbs taurine and beta-alanine handling through its canonical chemistry. The vigabatrin arm of the seed evidence is therefore confounded. The dNTP rescue remains the stronger half of that argument, but dNTP supplementation can rescue mtDNA depletion arising from many upstream causes and does not localise the defect to ABAT itself.

### F4. An indirect route from the GABA shunt to mtDNA already exists <i class="fa-lightbulb"></i>

ABAT produces succinate semialdehyde, which ALDH5A1 oxidises to succinate, feeding the TCA cycle at the succinyl-CoA ligase (SUCL) step. SUCL is physically associated with mitochondrial nucleoside diphosphate kinase, and SUCL defects are established causes of mtDNA depletion. A review of succinate-CoA ligase deficiency states that "The mtDNA depletion may be explained by the interaction of succinate-CoA ligase with nucleoside diphosphate kinase, which is involved in mitochondrial nucleotide metabolism" ([PMID: 18392745](https://pubmed.ncbi.nlm.nih.gov/18392745/)).

The experimental support is direct. In fibroblasts, "knockdown of SUCLG2 by shRNA in both patient and control fibroblasts resulted in a significant decrease in mtDNA amount, decreased NDPK and cytochrome c oxidase activities" ([PMID: 21295139](https://pubmed.ncbi.nlm.nih.gov/21295139/)). In cultured mouse neurons, knockdown of the succinyl-CoA synthetase ADP-forming beta subunit produced mtDNA depletion, and the authors report that "the deregulation of mitochondrial nucleoside diphosphate kinase (NDPK) together with defects in mitochondrial transcription factors including mitochondrial DNA pol γ and Twinkle contribute to SCS A-β deficiency-mediated mtDNA instability" ([PMID: 28769029](https://pubmed.ncbi.nlm.nih.gov/28769029/)). Pharmacological corroboration comes from valproate: valproyl-CoA inhibits the ATP-specific SUCL by 45-55% and the GTP-specific enzyme by 25-50%, and "An inhibition of A-SUCL might influence the activity of NDPK inducing an imbalance of nucleotides in the mitochondria and eventually mitochondrial DNA depletion" ([PMID: 24154984](https://pubmed.ncbi.nlm.nih.gov/24154984/)).

STRING ranks ALDH5A1 as the single highest-scoring ABAT partner (0.998), confirming the metabolic coupling of ABAT to this route. On this model ABAT acts upstream of the dNDP to dNTP step through its canonical transaminase chemistry, the step itself is performed by the SUCL-bound NDPK, and dNTP supplementation rescues because it bypasses the whole chain. The single catalytic function EC 2.6.1.19 is preserved, and no second active site is required.

### F5. Citation tracing: the claim is singly sourced and propagated by citation <i class="fa-magnifying-glass"></i>

Europe PMC citation retrieval for PMID:25738457 returned 138 citing records spanning 2015 to 2026, of which 133 had retrievable abstracts. Regex screening of those abstracts found 33 mentioning ABAT or GABA transaminase, 35 mentioning mtDNA or mitochondrial DNA, and 5 mentioning both.

Those five resolve as follows. [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/) is from the originating laboratory (Besse and Bonnen) and uses the same cell-based mtDNA copy number assay. [PMID: 28215579](https://pubmed.ncbi.nlm.nih.gov/28215579/) is a review by El-Hattab and Craigen, and Craigen is a co-author of the seed paper. [PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/) is an independent review of mitochondrial nucleotide metabolism. [PMID: 35216295](https://pubmed.ncbi.nlm.nih.gov/35216295/) and PMID:43028239 are cardiac studies sharing author Zhang M, so a single lineage rather than two independent groups.

No citing paper reports an in vitro assay of ABAT-dependent dNDP to dNTP conversion, an independent measurement of mtDNA copy number in ABAT-deficient patient tissue, or an independent replication of the co-immunoprecipitation. The propagation into reviews and into the introduction of PMID:43028239 ("ABAT is a mitochondrial matrix enzyme implicated in mtDNA maintenance through its role in the salvage synthesis of dNTPs") is citation carry-over from one 2015 report. For curation this is the decisive observation: the claim is widely repeated and singly sourced.

<i class="fa-triangle-exclamation"></i> DepMap co-essentiality could not be queried. Both `https://depmap.org/portal/api/no-captcha/download/files` and `https://depmap.org/portal/api/download/files` returned an HTML verification page (HTTP 200, content-type text/html). No dependency correlation result is reported here, and the co-essentiality part of the stated question remains open rather than answered.

{{figure:plot_2.png|caption=Left, the citation screen: 138 papers cite PMID:25738457, 133 abstracts retrieved, 33 mention ABAT, 35 mention mtDNA, 5 mention both, 4 are outside the originating laboratory. Right, the homology test from F1 shown alongside for scale.}}

### F6. One independent line supports a GABA-independent mitochondrial role, by gain of function <i class="fa-circle-check"></i>

[PMID: 35216295](https://pubmed.ncbi.nlm.nih.gov/35216295/), from Zhang, Peng and colleagues, independent of the Bonnen laboratory, generated cardiomyocyte-specific ABAT over-expressing mice (Tg-ABAT/tTA). The authors report that "Feeding with a HFD to control mice for 4 months reduced ATP production and the mitochondrial DNA copy number, and induced myocardial oxidative stress, hypertrophy, fibrosis and dysfunction. Such pathological effects of HFD were mitigated by ABAT over-expression in Tg-ABAT/tTA mice." In cultured cardiomyocytes, palmitate-induced mitochondrial ROS, ATP depletion and apoptosis were all attenuated by ABAT over-expression, and the decisive observation for the seed hypothesis is that "With the inhibition of ABAT's GABA catabolic activity, the protective effects of ABAT remained unchanged in palmitate-induced cardiomyocytes."

This is the only independent experimental support found for the "independent of GABA transaminase activity" half of the seed hypothesis, and it is real: a catalytically inhibited ABAT still protected mitochondria, and ABAT level tracked mtDNA copy number in vivo. It does not support the proposed mechanism. Over-expression protection against a lipid insult is compatible with scaffolding, redox buffering, mitophagy modulation or transaminase-independent protein interactions, none of which require ABAT to phosphorylate anything. Neither this study nor PMID:43028239 measured dNTP or dNDP pools or assayed ABAT nucleotide kinase activity. The direction of evidence is also opposite to the seed framing: these are gain-of-function rescues, not loss-of-function depletion.

### F7. The ABAT orthogroup is absent from two yeasts that maintain mtDNA <i class="fa-dna"></i>

OrthoDB group 9121887at2759, verified by name ("4-aminobutyrate aminotransferase") and by containing human ABAT (gene 9606_0:0038af, "4-aminobutyrate aminotransferase, mitochondrial"), spans 2206 eukaryotic organisms. Orthologs are present in *Homo sapiens*, *Mus musculus*, *Danio rerio*, *Drosophila melanogaster* and *Caenorhabditis elegans*, and absent from *Saccharomyces cerevisiae* and *Schizosaccharomyces pombe*. Yeast UGA1, the cytosolic GABA transaminase, maps to separate OrthoDB groups (13721291at2759, 10118610at2759, 9618181at2759), not to the ABAT group, so this is not a case of paralog confusion.

Both yeasts replicate and maintain mtDNA, and *S. pombe* is petite-negative, meaning it cannot survive mtDNA loss and therefore requires a functional mitochondrial dNTP supply. It does so with no member of the ABAT orthogroup. If ABAT were a dedicated component of the mitochondrial dNDP to dNTP step, that step would be expected to depend on it wherever mitochondrial dNTP salvage operates. The mitochondrial NDP kinase NME4 and the deoxyribonucleoside kinases are the broadly conserved enzymes for this step. This argument constrains the universality of the claim; ABAT could still have acquired an accessory role in metazoan cells.

---

## Evidence matrix

Sixteen evidence items, grouped by stance. Three support (one sole-source primary paper, one same-laboratory follow-up, one review), three qualify, six compete, four refute or show absence of support.

| # | Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|---|
| 1 | [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/) | Mutant phenotype + interaction + rescue | Supports | ABAT functions in mitochondrial nucleoside salvage to facilitate dNDP to dNTP conversion | Nucleoside rescue and co-IP place ABAT in the salvage pathway; vigabatrin depletes mtDNA, dNTPs rescue | Human patient fibroblasts, photoreceptor cells | The sole primary source. Co-IP partners never deposited in IntAct. No direct kinase assay. "Facilitate" is not defined mechanistically |
| 2 | [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/) | Mutant phenotype | Supports (same lab) | ABAT variants compromise both GABA transaminase activity and mtDNA copy number | Patient fibroblasts from mild and severe cases show similar compromise in membrane potential, respiratory capacity, ATP production and mtDNA depletion | Human fibroblasts, cell-based dual assay | Same laboratory as item 1, same assay system. Not independent replication |
| 3 | [PMID: 28215579](https://pubmed.ncbi.nlm.nih.gov/28215579/) | Review | Supports (review, shared author) | ABAT belongs to the mtDNA maintenance defect gene set | Lists ABAT among genes "encoding proteins that function in maintaining a balanced mitochondrial nucleotide pool (TK2, DGUOK, SUCLG1, SUCLA2, ABAT, RRM2B, TYMP, SLC25A4, AGK, and MPV17)" | Review of 20 MDMD genes | Review-level. Co-author Craigen also co-authored item 1, so this is partly citation carry-over |
| 4 | [PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/) | Review | Qualifies | How ABAT relates to dNTP synthesis | Groups ABAT with "enzymes in other metabolic pathways such as SUCLA2 and SUCLG1, ABAT and MPV17", separate from the dNTP-synthesis enzymes TK2, dGK, p53R2 and TP, and asks "why defects in these enzymes affect dNTP synthesis" | Review of mitochondrial purine and pyrimidine metabolism | An independent specialist review explicitly places ABAT outside the salvage enzymes and flags the mechanism as unresolved |
| 5 | [PMID: 35216295](https://pubmed.ncbi.nlm.nih.gov/35216295/) | Mutant phenotype (transgenic) | Qualifies | Is an ABAT mitochondrial role separable from GABA catabolism | ABAT over-expression mitigates HFD-induced mtDNA and ATP loss; protection persists with GABA catabolic activity inhibited | Cardiomyocyte-specific Tg-ABAT/tTA mice; palmitate-treated cardiomyocytes | Independent group. Supports GABA-independence, but gain of function, cardiac only, no nucleotide pool measurement |
| 6 | PMID:43028239 | Mutant phenotype (transgenic) | Qualifies | ABAT over-expression and doxorubicin-induced mtDNA depletion | ABAT over-expression reverses mtDNA depletion and restores respiratory chain activity | Cardiomyocyte-specific transgenic mice | Shares author Zhang M with item 5, so the same lineage. Introduction repeats the seed claim verbatim |
| 7 | [PMID: 19194884](https://pubmed.ncbi.nlm.nih.gov/19194884/) | Mutant phenotype (pharmacological) | Competing | Is vigabatrin retinal toxicity nucleotide-mediated | Plasma taurine 67% below control; taurine supplementation reduced all lesion components; 5 of 6 treated infants had low or undetectable taurine | Rat, mouse, human infants | Strong independent in vivo evidence for a non-nucleotide mechanism of the pharmacological arm |
| 8 | [PMID: 23392925](https://pubmed.ncbi.nlm.nih.gov/23392925/) | Mutant phenotype (pharmacological) | Competing | Does taurine transporter blockade alone reproduce the phenotype | Chronic selective taurine-transporter inhibition lowers plasma and retinal taurine and causes RGC loss | Rat | Separates the toxicity from ABAT inhibition entirely |
| 9 | [PMID: 27607415](https://pubmed.ncbi.nlm.nih.gov/27607415/) | Mutant phenotype (chemical depletion) | Competing | Does taurine depletion alone cause the retinal lesion | 36% S-opsin cone loss, 27% L-opsin cone loss, 12% RGC loss, retinal thinning on OCT | Rat, guanidoethane sulfonate | Quantified, independent, no vigabatrin involved |
| 10 | [PMID: 18392745](https://pubmed.ncbi.nlm.nih.gov/18392745/) | Review of mutant phenotypes | Competing | Alternative route from TCA flux to mtDNA | SUCLA2 and SUCLG1 mutations cause severe mtDNA depletion, explained by SUCL interaction with NDPK | Human patients | Establishes the accepted indirect mechanism that the GABA shunt feeds |
| 11 | [PMID: 21295139](https://pubmed.ncbi.nlm.nih.gov/21295139/) | Direct assay + knockdown | Competing | Does perturbing SUCL lower mtDNA through NDPK | SUCLG2 shRNA knockdown significantly decreased mtDNA amount with decreased NDPK and COX activity and growth impairment | Human patient and control fibroblasts | Direct experimental demonstration of the alternative route |
| 12 | [PMID: 28769029](https://pubmed.ncbi.nlm.nih.gov/28769029/) | Knockdown | Competing | Same route in neurons | SCS A-beta knockdown caused mtDNA depletion with deregulated NDPK, POLG and Twinkle | Cultured mouse neurons | Second cell type, same mechanism |
| 13 | [PMID: 24154984](https://pubmed.ncbi.nlm.nih.gov/24154984/) | Direct assay | Competing | Pharmacological corroboration of the SUCL-NDPK link | Valproyl-CoA inhibits A-SUCL by 45-55% and G-SUCL by 25-50%; authors propose consequent NDPK perturbation and mtDNA depletion | Human fibroblasts, HPLC enzyme assay | Enzyme activity measured directly; the mtDNA consequence is a proposal in this paper, not a measurement |
| 14 | UniProt P80404, Pfam PF00202, InterPro IPR005814/IPR004631, SUPFAM SSF53383 | Structural / database | Refutes | Does ABAT have nucleotide-kinase machinery | Only PLP binding (Lys357 Schiff base, 164-165, 381), [2Fe-2S] (163, 166) and one substrate site (220). No ATP/GTP site, no P-loop, no ATP-grasp, no phosphohistidine. EC 2.6.1.19 and 2.6.1.22 only | Human protein record | Database-level but directly on point. Feature annotation is manually curated |
| 15 | This work, Smith-Waterman vs shuffled null | Computational / evolutionary | Refutes | Is ABAT homologous to any nucleotide kinase | ABAT vs OAT 181, vs GabT 282; vs NME4 37, NME2 40, TK2 35, DGUOK 29, DTYMK 28, all inside a 28-41 shuffled null | In silico, BLOSUM62, gap open 11, extend 1, n=3 shuffles | Direct computed result. Three shuffles give a coarse null; the raw score separation (28-40 vs 181-282) is the decisive comparison, not the z values |
| 16 | QuickGO (42 annotations), IntAct (12 partners), STRING (top 60), OrthoDB 9121887at2759 | Database / evolutionary | Absence of support | Has the claim been adopted or reproduced | Zero nucleotide or mtDNA terms in GO; zero nucleotide partners in IntAct or STRING; orthogroup absent from *S. cerevisiae* and *S. pombe*, which maintain mtDNA | Human and 2206 eukaryotes | Absence of evidence. Corroborating across four resources, not individually decisive |

{{figure:plot_3.png|caption=Stance of the 16 evidence items in the matrix. All three items classed as supporting trace to one laboratory or to reviews citing it; six items offer a competing explanation and four refute the molecular claim or document absence of support.}}

---

## Mechanistic scope

The immediate molecular function under test is phosphoryl transfer: whether the ABAT polypeptide binds a nucleoside triphosphate donor and a deoxyribonucleoside diphosphate acceptor and catalyses transfer between them. Separating the layers:

| Layer | Claim | Status |
|---|---|---|
| Direct gene-product activity | ABAT catalyses dNDP + NTP to dNTP + NDP | <i class="fa-circle-xmark"></i> Refuted on fold, sequence and absence of any enzymological assay |
| Direct gene-product activity | ABAT catalyses GABA + 2-oxoglutarate to succinate semialdehyde + glutamate (EC 2.6.1.19) | <i class="fa-circle-check"></i> Established, IDA |
| Protein-complex contribution | ABAT is a non-catalytic member of a mitochondrial salvage complex | <i class="fa-circle-question"></i> Open. Asserted by one co-IP, never replicated, never deposited |
| Pathway consequence | Reduced GABA-shunt flux lowers succinyl-CoA ligase throughput and the activity of SUCL-bound NDPK | <i class="fa-lightbulb"></i> Plausible and consistent with items 10-13, untested for ABAT specifically |
| Cellular phenotype | mtDNA copy number falls when ABAT is lost | <i class="fa-triangle-exclamation"></i> Reported by one laboratory in cultured fibroblasts, not independently measured in patient tissue |
| Disease manifestation | GABA-transaminase deficiency: neonatal encephalopathy, hypotonia, refractory seizures, hypersomnolence | <i class="fa-circle-check"></i> Established, and fully explicable by GABA accumulation |

The causal chain that the data support, with the uncertain links marked:

```dot
digraph abat {
  rankdir=LR;
  "GABA" -> "ABAT\nEC 2.6.1.19";
  "ABAT\nEC 2.6.1.19" -> "Succinate\nsemialdehyde" -> "ALDH5A1" -> "Succinate" -> "TCA cycle";
  "TCA cycle" -> "Succinyl-CoA\nligase (SUCL)";
  "Succinyl-CoA\nligase (SUCL)" -> "Bound NDPK\n(NME4)" [label="physical\ncoupling"];
  "Bound NDPK\n(NME4)" -> "dNDP to dNTP";
  "dNDP to dNTP" -> "mtDNA copy\nnumber";
  "ABAT\nEC 2.6.1.19" -> "dNDP to dNTP" [label="seed hypothesis", style=dashed, color=red];
  "ABAT\nEC 2.6.1.19" -> "Mitochondrial\nprotection" [label="GABA-independent\nPMID 35216295", style=dashed];
  "Mitochondrial\nprotection" -> "mtDNA copy\nnumber" [style=dashed];
  "ABAT\nEC 2.6.1.19" -> "GABA accumulation\nif lost" -> "Encephalopathy,\nseizures";
  "Vigabatrin" -> "ABAT\nEC 2.6.1.19" [label="suicide\ninhibition"];
  "Vigabatrin" -> "Taurine\ndepletion" -> "Retinal cone\nand RGC loss";
}
```

The red dashed arrow is the seed hypothesis. The solid path through ALDH5A1, SUCL and NDPK reaches the same endpoint using only established enzymology and is the parsimonious reading of the mtDNA phenotype. The lower dashed path is the one independently supported transaminase-independent effect, whose mechanism is unknown.

---

## GO curation implications

All entries below are **leads requiring curator verification**, not finished annotations.

### GO decision table

| GO term | Label | Aspect | Recommendation | Rationale |
|---|---|---|---|---|
| GO:0034386 | 4-aminobutyrate:2-oxoglutarate transaminase activity | MF | <i class="fa-circle-check"></i> Retain as core | IDA from [PMID: 10407778](https://pubmed.ncbi.nlm.nih.gov/10407778/) and PMID:15528998. This is the gene product's primary activity |
| GO:0030170 | pyridoxal phosphate binding | MF | <i class="fa-circle-check"></i> Retain as core | IDA from PMID:15650327. Lys357 Schiff base is annotated in P80404 |
| GO:0009450 | gamma-aminobutyric acid catabolic process | BP | <i class="fa-circle-check"></i> Retain as core | The process the core MF carries out |
| GO:0005759 | mitochondrial matrix | CC | <i class="fa-circle-check"></i> Retain as core | Established localisation |
| GO:0047298 | (S)-3-amino-2-methylpropionate transaminase activity | MF | Retain as non-core | ISS only (EC 2.6.1.22). Secondary substrate specificity |
| GO:0004550 | nucleoside diphosphate kinase activity | MF | <i class="fa-circle-xmark"></i> Do not add | No nucleotide site, no catalytic phosphohistidine, no homology above a shuffled null, no in vitro assay in any paper |
| GO:0043174 | nucleoside salvage | BP | <i class="fa-circle-xmark"></i> Do not add | Rests on one co-IP and one rescue experiment from a single laboratory, never replicated |
| GO:0043097 | pyrimidine nucleoside salvage | BP | <i class="fa-circle-xmark"></i> Do not add | More specific than the evidence, which does not establish any salvage role |
| GO:0006264 | mitochondrial DNA replication | BP | <i class="fa-circle-xmark"></i> Do not add | ABAT has no documented contact with the replisome. The phenotype is downstream |
| GO:0032042 | mitochondrial DNA metabolic process | BP | <i class="fa-circle-question"></i> Optional non-core lead only | The only defensible way to record the phenotype, with IMP from [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/). Flag as a downstream phenotype of unresolved mechanism and note the single-source caveat |
| GO:0000002 | mitochondrial genome maintenance | BP | <i class="fa-triangle-exclamation"></i> Not available | Verified obsolete in current GO via EBI OLS4 (`is_obsolete = True`). Do not propose it |
| GO:0032145 | succinate-semialdehyde dehydrogenase binding | MF | Retain as non-core | ISS. Consistent with the ALDH5A1 coupling, and more informative than "protein binding" |
| GO:0032144 | 4-aminobutyrate transaminase complex | CC | Retain as non-core | Existing annotation, consistent with the core function |

### Curation reasoning

The core function of ABAT should stay a PLP-dependent class-III aminotransferase acting in GABA catabolism in the mitochondrial matrix. No molecular function term implying nucleotide phosphorylation is supportable: the fold argument is decisive for catalysis and no enzymological assay exists to override it.

The mtDNA connection is a loss-of-function phenotype with an unresolved mechanism. A curator has two defensible options. The conservative option is to record it only as review text with the single-source caveat stated explicitly. The permissive option is GO:0032042 as a non-core BP with IMP evidence from PMID:25738457, accompanied by a comment that the mechanism is undetermined, that the result has not been independently replicated in eleven years and 138 citing papers, and that the SUCL-NDPK route offers an indirect explanation. I would not recommend IBA or ISS propagation of any mtDNA term to ABAT orthologs, because the orthogroup is absent from two yeasts that maintain mtDNA.

I avoid recommending "protein binding" (GO:0005515) for the reported co-IP. GO:0032145 (succinate-semialdehyde dehydrogenase binding) is already present and is the more informative interaction term that the data support. The seed paper's salvage-protein co-IP partners are not deposited anywhere public, so no specific binding term can be proposed from them.

---

## Evidence base

How each source bears on the conclusions.

**The seed report.** *The GABA transaminase, ABAT, is essential for mitochondrial nucleoside metabolism* ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)) is the origin of the entire claim. Its abstract states that "Nucleoside rescue and co-IP experiments pinpoint that ABAT functions in the mitochondrial nucleoside salvage pathway to facilitate conversion of dNDPs to dNTPs." Three experimental arms support it: patient-fibroblast mtDNA depletion, vigabatrin pharmacology, and co-immunoprecipitation. The present analysis finds the first unreplicated, the second confounded, and the third undeposited.

**Same-laboratory follow-up.** *Personalized medicine approach confirms a milder case of ABAT deficiency* ([PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/)) describes ABAT as "responsible for both the catalysis of GABA and maintenance of nucleoside pools in the mitochondria" and reports that "functional studies conducted in cells from both mild and severe patient fibroblasts showed similar levels of compromise in mitochondrial membrane potential, respiratory capacity, ATP production and mtDNA depletion". This is a clinically useful diagnostic assay. It reuses the same assay system from the same group, so it strengthens the diagnostic application without adding independent evidence for the mechanism.

**Reviews that carry the claim forward.** *Mitochondrial DNA maintenance defects* ([PMID: 28215579](https://pubmed.ncbi.nlm.nih.gov/28215579/)) places ABAT among "genes encoding proteins that function in maintaining a balanced mitochondrial nucleotide pool (TK2, DGUOK, SUCLG1, SUCLA2, ABAT, RRM2B, TYMP, SLC25A4, AGK, and MPV17)". Co-author Craigen also co-authored the seed paper, so this inclusion is partly self-citation. Two earlier MDS reviews, [PMID: 23385875](https://pubmed.ncbi.nlm.nih.gov/23385875/) and [PMID: 18504129](https://pubmed.ncbi.nlm.nih.gov/18504129/), list the MDS gene set without ABAT, which places the addition of ABAT to the gene set after 2015 and tracks it to the seed paper.

**The review that qualifies the claim.** *Mitochondrial purine and pyrimidine metabolism and beyond* ([PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/)) is the most informative review-level source. It separates the dNTP-synthesis enzymes from the rest, writing that MDS "is caused by deficiencies not only in enzymes in dNTP synthesis (TK2, dGK, p53R2, and TP) and mtDNA replication (mtDNA polymerase and twinkle helicase), but also in enzymes in other metabolic pathways such as SUCLA2 and SUCLG1, ABAT and MPV17", and then asks "why defects in these enzymes affect dNTP synthesis". An independent specialist in the field therefore treats ABAT as a metabolic gene whose connection to dNTPs is unexplained.

**The independent experimental line.** *Gamma-Aminobutyrate Transaminase Protects against Lipid Overload-Triggered Cardiac Injury in Mice* ([PMID: 35216295](https://pubmed.ncbi.nlm.nih.gov/35216295/)) is the strongest genuinely independent result bearing on the hypothesis, and it is a partial support for the GABA-independence component only. PMID:43028239, a 2026 anthracycline study sharing author Zhang M, extends the same over-expression approach and repeats the seed claim in its introduction without testing it.

**The competing pharmacological line.** Three papers from the Picaud and Sahel group establish taurine depletion as the mechanism of vigabatrin retinal toxicity: [PMID: 19194884](https://pubmed.ncbi.nlm.nih.gov/19194884/) (taurine 67% below control, supplementation rescue, five of six treated infants with low or undetectable taurine), [PMID: 23392925](https://pubmed.ncbi.nlm.nih.gov/23392925/) (transporter blockade alone causes RGC loss) and [PMID: 27607415](https://pubmed.ncbi.nlm.nih.gov/27607415/) (chemical depletion alone causes 36% S-cone, 27% L-cone and 12% RGC loss).

**The alternative mechanism.** Four papers establish the SUCL-NDPK route: [PMID: 18392745](https://pubmed.ncbi.nlm.nih.gov/18392745/) (SUCLA2 and SUCLG1 patients, the SUCL-NDPK explanation), [PMID: 21295139](https://pubmed.ncbi.nlm.nih.gov/21295139/) (SUCLG2 knockdown lowers mtDNA with decreased NDPK), [PMID: 28769029](https://pubmed.ncbi.nlm.nih.gov/28769029/) (neuronal SCS A-beta knockdown, NDPK, POLG and Twinkle) and [PMID: 24154984](https://pubmed.ncbi.nlm.nih.gov/24154984/) (valproyl-CoA inhibits A-SUCL by 45-55%).

**Clinical phenotype papers.** [PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/) (three siblings homozygous for ABAT c.1278C>A p.Tyr426*, a Canadian Indigenous founder variant), [PMID: 29480352](https://pubmed.ncbi.nlm.nih.gov/29480352/) (metabolomics identifying 2-pyrrolidinone as a GABA biomarker in plasma, urine and CSF), [PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/) (10-year MRI and MRS follow-up with basal ganglia GABA tracking clinical severity) and [PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/) (a fatal case with the novel c.888G>T p.Gln296His variant) describe the disease. Every reported manifestation, including encephalopathy, hypotonia, refractory seizures, hypersomnolence and hypomyelination, is explicable by GABA accumulation. None of these reports an independent mtDNA copy number measurement in patient tissue.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **DepMap co-essentiality was not queried.** Both public endpoints returned an HTML verification page at HTTP 200. Why it matters: if ABAT dependency correlated with TK2, DGUOK, NME4 or SUCLA2 across cell lines, that would be genuine independent evidence for a shared pathway, and its absence would be evidence against. Resolution: an authenticated DepMap download or a local copy of CRISPR gene effect data, correlating ABAT against the 33-gene nucleotide reference set.

<i class="fa-circle-question"></i> **The identity of the seed paper's co-IP partners is unverified.** I checked IntAct (12 partners, none nucleotide-related) and STRING (top 60, zero overlap with the reference set). The co-IP partners were never deposited. Why it matters: a curator cannot evaluate the central interaction claim without knowing which proteins were pulled down and at what stringency. Resolution: read the full text and supplementary tables of PMID:25738457 and deposit or at least transcribe the partner list.

<i class="fa-circle-question"></i> **No independent patient-tissue mtDNA copy number.** Both mtDNA measurements come from one laboratory using cultured fibroblasts. Why it matters: cultured fibroblast mtDNA content is sensitive to passage, confluence and medium, and MDS diagnosis normally rests on muscle or liver. Resolution: qPCR mtDNA/nDNA ratio in muscle or liver from any ABAT-deficient patient, by a different group.

<i class="fa-circle-question"></i> **No enzymology on purified ABAT for nucleotide activity.** The fold argument is strong but computational. Why it matters: a negative in vitro assay would convert a structural inference into a direct result. Resolution: purified recombinant ABAT incubated with dNDP plus ATP or GTP, with NDP kinase activity measured by coupled assay or by HPLC or LC-MS of the nucleotide products.

<i class="fa-circle-question"></i> **No ABAT loss-of-function model with an mtDNA readout outside the originating laboratory.** The independent work is over-expression only, which cannot test whether ABAT is required. Resolution: ABAT CRISPR knockout in a cell line with mtDNA copy number and mitochondrial dNTP pool measurement, plus a GABA-transaminase-dead point mutant (Lys357 substitution) as the separation-of-function control.

<i class="fa-triangle-exclamation"></i> **No structural analysis of a nucleotide pocket.** UniProt P80404 returned zero PDB cross-references in my query, so I did not examine any experimental human GABA-AT structure for a cryptic nucleotide site and make no claim either way. Whether a human GABA-AT structure with a bound nucleotide exists is a question for the curator to check against the PDB directly.

**Methodological limitations of what I did run.** The Smith-Waterman null used three shuffles per target, which gives a coarse standard deviation (the NME2 null SD of 0.58 makes its z value meaningless). The raw score separation, 28 to 40 against 181 to 282, carries the argument, not the z statistics. The citation screen used regex matching on abstracts, so a paper reporting ABAT and mtDNA data without naming both in the abstract would be missed; full-text screening would be more sensitive. Database absence across QuickGO, IntAct and STRING is corroborating evidence, not proof, since curation lags and low-abundance or transient interactions escape high-throughput screens. The orthology argument rests on OrthoDB group membership, which can miss a diverged ortholog.

---

## Discriminating tests

Ordered by how efficiently each separates the seed hypothesis from the SUCL-NDPK alternative.

<i class="fa-flask"></i> **Direct NDP kinase assay on purified ABAT.** Incubate recombinant human ABAT with dCDP, dGDP, dADP or dTDP plus ATP or GTP and quantify dNTP formation by LC-MS, with NME4 as the positive control and a no-enzyme blank. This is the single experiment that settles C1. Predicted outcome under the fold analysis: no activity above blank.

<i class="fa-dna"></i> **Separation-of-function point mutant.** Express a catalytically dead ABAT (Lys357 substituted, abolishing the PLP Schiff base) in ABAT-null cells and measure mtDNA copy number and mitochondrial dNTP pools. If mtDNA is rescued by the dead enzyme, a non-catalytic role is real and the GABA-shunt route is excluded. If mtDNA is not rescued, the phenotype runs through transaminase activity and the SUCL route is favoured.

<i class="fa-vial"></i> **Metabolic epistasis with the GABA shunt.** In ABAT-deficient cells, test whether succinate or dimethyl-succinate supplementation (bypassing ABAT and ALDH5A1 to restore TCA flux) rescues mtDNA copy number. Rescue by succinate supports the indirect route; failure to rescue while dNTP supplementation works supports a direct nucleotide role.

<i class="fa-flask"></i> **Reciprocal co-IP with stringency controls and mass spectrometry.** Repeat the seed co-IP in a different cell type with a different tag and with reciprocal pulldown from the candidate salvage partners, quantified by MS against a control bait. Deposit the result in IntAct. This resolves whether ABAT is physically in the salvage machinery at all.

<i class="fa-database"></i> **Co-essentiality analysis.** Correlate ABAT CRISPR gene effect against TK2, DGUOK, NME4, SUCLA2, SUCLG1, SUCLG2, POLG and TWNK across DepMap cell lines. A positive correlation with the nucleotide set would be independent pathway evidence; correlation instead with ALDH5A1 and GABA-shunt genes would support the metabolic reading. This was blocked in the present run.

<i class="fa-heart-pulse"></i> **Patient-tissue mtDNA quantification by an independent group.** mtDNA/nDNA qPCR in muscle or liver from ABAT-deficient patients, benchmarked against TK2 and SUCLA2 patient tissue. This tests whether ABAT deficiency is a genuine mtDNA depletion syndrome at the tissue level or a cell-culture observation.

---

## Curation leads

All items below require curator verification before entry.

### Candidate references with exact snippets to verify

| PMID | Snippet to verify | Use |
|---|---|---|
| 25738457 | "Nucleoside rescue and co-IP experiments pinpoint that ABAT functions in the mitochondrial nucleoside salvage pathway to facilitate conversion of dNDPs to dNTPs." | The exact claim under test. Note the verb "facilitate", which does not assert direct catalysis |
| 27906631 | "The mtDNA depletion syndrome is caused by deficiencies not only in enzymes in dNTP synthesis (TK2, dGK, p53R2, and TP) and mtDNA replication (mtDNA polymerase and twinkle helicase), but also in enzymes in other metabolic pathways such as SUCLA2 and SUCLG1, ABAT and MPV17." | An independent review placing ABAT outside the salvage enzymes |
| 35216295 | "With the inhibition of ABAT's GABA catabolic activity, the protective effects of ABAT remained unchanged in palmitate-induced cardiomyocytes." | The only independent evidence for a transaminase-independent mitochondrial role |
| 35216295 | "Feeding with a HFD to control mice for 4 months reduced ATP production and the mitochondrial DNA copy number, and induced myocardial oxidative stress, hypertrophy, fibrosis and dysfunction. Such pathological effects of HFD were mitigated by ABAT over-expression in Tg-ABAT/tTA mice." | Links ABAT level to mtDNA copy number in vivo, by over-expression |
| 18392745 | "The mtDNA depletion may be explained by the interaction of succinate-CoA ligase with nucleoside diphosphate kinase, which is involved in mitochondrial nucleotide metabolism." | The accepted indirect mechanism that the GABA shunt feeds |
| 21295139 | "knockdown of SUCLG2 by shRNA in both patient and control fibroblasts resulted in a significant decrease in mtDNA amount, decreased NDPK and cytochrome c oxidase activities" | Experimental demonstration of the alternative route |
| 28769029 | "the deregulation of mitochondrial nucleoside diphosphate kinase (NDPK) together with defects in mitochondrial transcription factors including mitochondrial DNA pol γ and Twinkle contribute to SCS A-β deficiency-mediated mtDNA instability" | Second cell type for the same route |
| 19194884 | "These results indicate that vigabatrin generates a taurine deficiency responsible for its retinal phototoxicity." | Competing explanation for the pharmacological arm |
| 27607415 | "This study confirms that taurine depletion causes RGC and cone loss." | Taurine depletion alone reproduces the retinal phenotype |
| 28215579 | "genes encoding proteins that function in maintaining a balanced mitochondrial nucleotide pool (TK2, DGUOK, SUCLG1, SUCLA2, ABAT, RRM2B, TYMP, SLC25A4, AGK, and MPV17)" | The review-level statement that propagates the claim, with the shared-author caveat |

### Candidate action changes

Do not add GO:0004550, GO:0043174, GO:0043097 or GO:0006264 to ABAT on the basis of PMID:25738457. If the review already proposes any of them, downgrade or remove.

If an mtDNA statement is wanted, use GO:0032042 (mitochondrial DNA metabolic process) as a non-core BP with IMP from PMID:25738457, with an explicit comment that the mechanism is undetermined and the finding is single-source. Do not use GO:0000002; OLS4 confirms it is obsolete.

Keep GO:0034386, GO:0030170, GO:0009450 and GO:0005759 as the core-function set.

In the review free text, replace any phrasing that states ABAT converts dNDPs to dNTPs with a statement of what is actually established: ABAT deficiency has been associated with reduced mtDNA copy number in patient fibroblasts in one laboratory, the mechanism is unresolved, and a class-III PLP aminotransferase fold has no machinery for phosphoryl transfer.

### Suggested questions for the curator

Does the full text of PMID:25738457 name the co-IP partners, and are any of them NME4, TK2, DGUOK or a SUCL subunit? If the partners are SUCL or NDPK components, the indirect model and the seed observation converge and the curation becomes straightforward.

Does any experimental structure of human GABA-AT exist in the PDB, and does it show a second ligand pocket? UniProt P80404 returned no PDB cross-references in my query, so this needs a direct PDB check.

Has any clinical ABAT deficiency case report measured mtDNA in muscle or liver? [PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/), [PMID: 29480352](https://pubmed.ncbi.nlm.nih.gov/29480352/), [PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/) and [PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/) describe the clinical and metabolic phenotype without an independent mtDNA measurement, so the answer appears to be no, but a full-text check would confirm it.

### Suggested experiments

The purified-enzyme NDP kinase assay and the Lys357 separation-of-function mutant, described in the discriminating tests section, are the two that would change the curation. Everything else refines the picture without settling it.

---

## Provenance artifacts

Saved under `provenance/`, each the executed analysis with its computed output:

| File | Contents |
|---|---|
| `abat_sw_homology.csv` | Smith-Waterman scores and shuffled-sequence nulls for ABAT against OAT, GabT, NME4, NME2, TK2, DGUOK and DTYMK |
| `besse2015_citing_papers.csv` | 138 Europe PMC citing records for PMID:25738457, 133 with abstracts, with ABAT and mtDNA screening flags |
| `ABAT_evidence_matrix.csv` | The 16-row evidence matrix reproduced above |
| `ABAT_GO_decision_table.csv` | The 10-row GO decision table with rationale per term |
| `ABAT_GO_term_lookup.csv` | EBI OLS4 verification of 13 candidate GO terms, including obsolescence status |
| `plot_1.png`, `plot_2.png`, `plot_3.png` | The three figures embedded above, each generated from the computed values in the CSVs |

Resources that could not be accessed programmatically, stated plainly and with no substitute result reported: DepMap co-essentiality (both API endpoints returned an HTML verification page at HTTP 200) and PDB structures for P80404 (zero cross-references returned by the UniProt query, so no structural pocket analysis was run).


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist ABAT GO decision table](openscientist_artifacts/provenance_ABAT_GO_decision_table.csv)
- [OpenScientist ABAT GO term lookup](openscientist_artifacts/provenance_ABAT_GO_term_lookup.csv)
- [OpenScientist ABAT evidence matrix](openscientist_artifacts/provenance_ABAT_evidence_matrix.csv)
- [OpenScientist abat sw homology](openscientist_artifacts/provenance_abat_sw_homology.csv)
- [OpenScientist besse2015 citing papers](openscientist_artifacts/provenance_besse2015_citing_papers.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 7 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35216295` *(abstract only)*: "Mitochondrial\nprotection"
  - Text part not found as substring: 'Mitochondrial\nprotection' (note: only abstract available for PMID:35216295, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:19194884` (7 mentions) - Taurine deficiency is a cause of vigabatrin-induced retinal phototoxicity.
  - shared terms: function, mechanism
- `PMID:23392925` (7 mentions) - Taurine is a crucial factor to preserve retinal ganglion cell survival.
  - shared terms: depletion, mechanism
- `PMID:27607415` (7 mentions) - Quantitative and Topographical Analysis of the Losses of Cone Photoreceptors and Retinal Ganglion Cells Under Taurine Depletion.
  - shared terms: depletion, mechanism

Weighed against this report's own most characteristic terms: `abat`, `mtdna`, `mitochondrial`, `nucleotide`, `dntp`, `gaba`, `seed`, `class`, `kinase`, `transaminase`, `independent`, `salvage`, `function`, `activity`, `dndp`, `depletion`, `assay`, `mechanism`, `nucleoside`, `rescue`.