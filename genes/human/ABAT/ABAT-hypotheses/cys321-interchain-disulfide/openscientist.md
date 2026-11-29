---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T20:17:38.951264'
end_time: '2026-11-28T20:55:47.819090'
duration_seconds: 2288.87
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: ABAT
  gene_symbol: ABAT
  uniprot_accession: P80404
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: cys321-interchain-disulfide
  hypothesis_text: The human ABAT homodimer is covalently cross-linked by an interchain
    disulfide bond between the Cys321 residues of the two subunits, and this disulfide
    is required for catalytic activity
  term_context: '- Single decisive analysis: Cys321 SG-SG distance and solvent accessibility
    in experimental GABA-AT dimer structures (pig liver enzyme P80147; PDB numbering
    is precursor numbering minus 28) and AlphaFold models of the human dimer, compared
    with the [2Fe-2S] cluster at the dimer interface.'
  reference_context: '- PMID:15528998'
  source_file: genes/human/ABAT/ABAT-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: The human ABAT homodimer is covalently cross-linked\
    \ by an interchain disulfide bond between\n  the Cys321 residues of the two subunits,\
    \ and this disulfide is required for catalytic activity\nfocus_type: free_text\n\
    context:\n- 'Single decisive analysis: Cys321 SG-SG distance and solvent accessibility\
    \ in experimental GABA-AT dimer\n  structures (pig liver enzyme P80147; PDB numbering\
    \ is precursor numbering minus 28) and AlphaFold models\n  of the human dimer,\
    \ compared with the [2Fe-2S] cluster at the dimer interface.'\nreference_id:\n\
    - PMID:15528998"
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
provider_job_id: 9b149d1b-ad0b-447e-9a1e-2cffe4a886bc
provider_job_url: https://www.openscientist.io/job/9b149d1b-ad0b-447e-9a1e-2cffe4a886bc
run_metadata:
  job_id: 9b149d1b-ad0b-447e-9a1e-2cffe4a886bc
citation_count: 5
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 6
  on_topic: 1
  validator_version: 0.3.1rc1
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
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
- filename: provenance_conservation_EC2.6.1.19.tsv
  path: openscientist_artifacts/provenance_conservation_EC2.6.1.19.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist conservation EC2.6.1.19
- filename: provenance_cys321_evidence_matrix.tsv
  path: openscientist_artifacts/provenance_cys321_evidence_matrix.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cys321 evidence matrix
- filename: provenance_dimer_interface_and_variants.tsv
  path: openscientist_artifacts/provenance_dimer_interface_and_variants.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dimer interface and variants
- filename: provenance_go_decision_table.tsv
  path: openscientist_artifacts/provenance_go_decision_table.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist go decision table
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
- filename: provenance_plot_4.json
  path: openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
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
- **Hypothesis slug:** cys321-interchain-disulfide
- **Source file:** genes/human/ABAT/ABAT-ai-review.yaml
- **Source selector:** free-text

## Seed Hypothesis

The human ABAT homodimer is covalently cross-linked by an interchain disulfide bond between the Cys321 residues of the two subunits, and this disulfide is required for catalytic activity

## Term and Decision Context

- Single decisive analysis: Cys321 SG-SG distance and solvent accessibility in experimental GABA-AT dimer structures (pig liver enzyme P80147; PDB numbering is precursor numbering minus 28) and AlphaFold models of the human dimer, compared with the [2Fe-2S] cluster at the dimer interface.

## Reference Context

- PMID:15528998

## Source Context YAML

```yaml
hypothesis: The human ABAT homodimer is covalently cross-linked by an interchain disulfide bond between
  the Cys321 residues of the two subunits, and this disulfide is required for catalytic activity
focus_type: free_text
context:
- 'Single decisive analysis: Cys321 SG-SG distance and solvent accessibility in experimental GABA-AT dimer
  structures (pig liver enzyme P80147; PDB numbering is precursor numbering minus 28) and AlphaFold models
  of the human dimer, compared with the [2Fe-2S] cluster at the dimer interface.'
reference_id:
- PMID:15528998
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

# ABAT Cys321 interchain disulfide: hypothesis evaluation for AI Gene Review

**Gene:** human ABAT (4-aminobutyrate aminotransferase, GABA-T), UniProt **P80404**, NCBITaxon:9606
**Hypothesis slug:** `cys321-interchain-disulfide`
**Source:** `genes/human/ABAT/ABAT-ai-review.yaml`, free-text selector
**Seed hypothesis:** The human ABAT homodimer is covalently cross-linked by an interchain disulfide bond between the Cys321 residues of the two subunits, and this disulfide is required for catalytic activity.
**Reference context:** [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/)

All computed values below were produced in this run from public coordinates and sequence records. Executed code, tables and figures are in `provenance/`. Retrieval date for all database queries: 2026-11-28.

---

## Summary

<i class="fa-solid fa-circle-xmark"></i> **The hypothesis is refuted for the structural claim, and the annotation derived from it is over-annotated.** The two Cys321 thiols of a GABA-AT dimer sit **38.04 ± 0.19 Å** apart. That is the mean interchain SG-SG distance measured across 14 independent catalytic dimers in 7 experimental pig liver GABA-AT crystal structures (1OHV, 1OHW, 1OHY, 4Y0D, 4Y0H, 4ZSW, 6B6G). A disulfide bond is 2.05 Å, so the gap is a factor of 18. No SG-SG pair anywhere in any of those 7 entries is below 2.5 Å, and all 7 entries contain zero `SSBOND` records. The human enzyme behaves identically: the AlphaFold model AF-P80404-F1 v6 superposes on 1OHV chain A at 0.24 Å CA RMSD over 461 residues, and placing that monomer on both chains of the 1OHV dimer gives a human Cys321 SG-SG distance of 37.9 Å. Pig P80147 is 94.8% identical to human P80404 over the 500-residue precursor, so the cross-species transfer is tight.

The geometry is reinforced by topology, accessibility and evolution. Cys321 is a buried free thiol in the hydrophobic core of the PLP-binding domain of a single subunit. Its SG solvent accessibility is 0.17 Å² (mean over 7 structures), its entire 5.5 Å shell is intrasubunit (Ile277, Val287, Ala288, Gly289, Ile290, Ile315, Ser316, His319, Gly320, Ala322), it lies 19.9 Å from PLP and 26.6 Å from the [2Fe-2S] cluster, and it buries **0.00 Å²** of surface on dimerisation. Across all 19 reviewed UniProt EC 2.6.1.19 sequences, position 321 is cysteine in only the 5 mammals and is valine in 10 or isoleucine in 4 of the 14 non-mammalian enzymes, all of which catalyse the same reaction. Control positions in the same alignment are conserved as expected (Asp326 19/19, Lys357 17/19, Phe217 as F or Y 19/19), so the alignment is sound and the non-conservation at 321 is real.

The biochemistry of [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) has a better explanation that is already present in the same UniProt records. A single **[2Fe-2S] cluster per dimer** sits at the dimer centre, ligated by four cysteine thiolates: Cys163 and Cys166 contributed two from each subunit (56 Fe-SG bonds measured, 2.24-2.54 Å, mean 2.32 Å; in every structure 2 of the 4 ligands per cluster come from the partner chain). Cys163 (15.5 Å²) and Cys166 (4.3 Å²) are the only cysteine thiols in the entire dimer with measurable solvent exposure, which matches the ~1.5 DTNB-titratable sulfhydryls per dimer the authors reported, and Cys163 SG lies 3.62 Å from PLP, so modifying it destroys the cluster and the active site together. 2-mercaptoethanol disassembles such a cluster, which accounts for the "100 kDa species dissociable by 2-mercaptoethanol" without any disulfide. The curation consequence runs opposite to the seed hypothesis: the disulfide feature should go, and **GO:0051537 (2 iron, 2 sulfur cluster binding)** is missing from every GABA-AT ortholog checked despite direct crystallographic evidence.

---

## Executive judgment

**Verdict: <i class="fa-solid fa-circle-xmark"></i> refuted for the structural claim ("an interchain Cys321-Cys321 disulfide exists"), and over-annotated as the claim currently stands in UniProt P80404 and P80147.**

Reasoning, in order of decisiveness:

1. **Geometry.** 38.04 ± 0.19 Å interchain SG-SG over 14 dimers, range 37.6-38.4 Å, against a 2.05 Å disulfide. There is no conformational argument that closes a 36 Å gap in a folded 500-residue enzyme.
2. **Topology.** Cys321 is not at the interface at all. It buries 0.00 Å² on dimerisation and has no partner-chain atom within 5.5 Å. A residue that never touches the other subunit cannot cross-link to it.
3. **Accessibility.** SG SASA 0.3 Å² in the dimer, 0.00 Å² in the human model. The thiol is unavailable to solvent, to oxidants and to DTNB in the folded protein.
4. **Evolution.** The cysteine is mammal-specific. Fourteen active non-mammalian GABA transaminases carry Val or Ile there, which is what a buried hydrophobic core position looks like.
5. **Annotation forensics.** The human `DISULFID 321 /note="Interchain"` feature has an **empty evidence array**, and the pig feature carries only `ECO:0000250` inferred from the human one. The only real support in the chain is the authors' own phrasing in PMID:15528998, which states the disulfide as a suggestion.

**Most important caveats.** <i class="fa-solid fa-triangle-exclamation"></i> No experimental human ABAT structure exists (an RCSB text search on reference accession P80404 returns 0 entries), so every structural measurement is on the pig ortholog or on a model. The human dimer was assembled by superposing the AlphaFold monomer onto the 1OHV dimer, so its interface geometry is inherited from pig and is not an independent prediction. The SASA values come from static single conformers and do not exclude transient thiol exposure in a partly unfolded state. The crystals could in principle represent a reduced form of the enzyme, although that objection requires the same artifact in 7 crystallisations from 3 laboratories, two crystal forms, four ligand states and 1.63-2.80 Å resolution, with Cys321 SG modelled at occupancy 1.00 in 28/28 chains and a mean B-factor ratio to the structure mean of 1.02.

What survives from PMID:15528998: the enzyme is a dimer, it is catalytically active, thiol modification inactivates it, and 2-mercaptoethanol disassembles the oligomer. Only the assignment of those observations to a Cys321-Cys321 disulfide fails.

---

## Key findings

### F001. Cys321 is 38 Å from its counterpart across the dimer

The numbering offset was verified before any measurement rather than assumed. Taking PDB number = precursor number − 28 (TRANSIT 1..28, CHAIN 29..500), all 461 observed CA residues of 1OHV chain A match the P80147 sequence, 461/461, so **Cys321 in precursor numbering is Cys293 in PDB numbering**. An empirical scan over offsets −5 to +59 found +28 as the unique maximum. That control matters, because a one-residue slip would invalidate everything downstream.

With the offset fixed, the interchain Cys321 SG-SG distance was computed in every catalytic dimer of 7 pig GABA-AT entries:

| Quantity | Value |
|---|---|
| Structures analysed | 7 (1OHV, 1OHW, 1OHY, 4Y0D, 4Y0H, 4ZSW, 6B6G) |
| Independent catalytic dimers | 14 |
| Mean interchain Cys321 SG-SG distance | **38.04 ± 0.19 Å** (range 37.6-38.4) |
| Distance expected for a disulfide | 2.05 Å |
| Closest SG-SG pair anywhere in the 7 entries | 3.70 Å (intrachain Cys163-Cys166, both cluster ligands) |
| `SSBOND` records across the 7 entries | 0 |
| Partner-subunit atoms within 5.5 Å of Cys321 SG | 0 |
| Cys321 SG solvent accessibility (dimer) | 0.17 Å² mean (0.0-0.4) |
| Cys163 SG solvent accessibility, for scale | 15.5 Å² |
| Human AlphaFold dimer model | SG-SG 37.9 Å, SG SASA 0.00 Å² |

The human check used AlphaFold AF-P80404-F1 v6 (mean pLDDT 93.8, 98.9 at Cys321), fetched through the AlphaFold API after the static `_v4`, `_v3` and `_v2` URLs returned 404. Its CA RMSD to 1OHV chain A is 0.24 Å over 461 residues, so the human and pig folds are interchangeable for this question. The 5.5 Å environment of Cys321 SG is entirely intrasubunit and hydrophobic, and 19.9 Å of protein separates it from the PLP of its own chain.

{{figure:plot_1.png|caption=Cys321 SG-SG distances, cysteine solvent accessibility and summary measurements across 7 experimental GABA-AT structures. The interchain Cys321 separation clusters at 38 Å in all 14 dimers, far from the 2.05 Å a disulfide requires, and the Cys321 thiol is the least accessible cysteine in the dimer.}}

### F002. The actual cross-link at the dimer centre is a [2Fe-2S] cluster with ligands from both subunits

Each `FES` group in the pig structures is ligated by exactly four cysteine SG atoms: Cys163 and Cys166 (PDB Cys135 and Cys138), two contributed by each subunit. Across all 7 entries that is 56 Fe-SG bonds at 2.24-2.54 Å, mean 2.32 Å, and in every structure **2 of the 4 ligands per cluster come from the partner chain**. There is one cluster per dimer, matching the UniProt cofactor note "Binds 1 [2Fe-2S] cluster per homodimer". Cys163 SG is 3.62 Å from the PLP of its own chain.

This is a thiol-dependent, metal-mediated bridge that reproduces every observation the disulfide was invoked to explain:

| Observation in PMID:15528998 | Disulfide reading | [2Fe-2S] reading |
|---|---|---|
| 100 kDa species dissociable by 2-mercaptoethanol | S-S reduction splits the dimer | a thiol reagent disassembles a four-cysteine-ligated cluster |
| 1.5 SH per dimer titrated by DTNB | an unspecified free thiol | Cys163 (15.5 Å²) and Cys166 (4.3 Å²) are the only exposed thiols, one pair per subunit |
| 95% activity loss on DTNB reaction | the disulfide is catalytic | Cys163 sits 3.62 Å from PLP, so its modification destroys cluster and active site together |
| Cys321 mutants inactive | the disulfide is lost | a buried core substitution destabilises the PLP-binding domain |

Cys163, Cys166 and Cys321 are all conserved in human P80404, pig P80147, mouse P61922 and rat P50554, so no mammalian-specific divergence rescues the disulfide model. The other 8 cysteines per subunit, Cys321 included, have accessibilities of 0.0-0.8 Å² in the dimer.

### F003. The disulfide claim rests on one paper, and the cluster has no GO term anywhere

UniProt P80404 records SUBUNIT "Homodimer; disulfide-linked. {ECO:0000269|PubMed:15528998}" and the feature DISULFID 321 "Interchain". QuickGO returns 42 annotations for P80404, three of which cite PMID:15528998: GO:0034386 (4-aminobutyrate:2-oxoglutarate transaminase activity, `contributes_to`, IDA), GO:0006540 (GABA shunt, `involved_in`, IDA) and GO:0032144 (4-aminobutyrate transaminase complex, `part_of`, IDA). All three are defensible on other content of that paper and survive the refutation.

A QuickGO query for **GO:0051537 (2 iron, 2 sulfur cluster binding)** over P80404, P80147, P61922 and P50554 returns **0 hits**. The term is absent from every GABA-AT ortholog checked, even though UniProt already carries the BINDING features stating that Cys163 and Cys166 ligate the cluster, with `ECO:0000269|PubMed:14534310` on the pig entry. The curation gap runs in the opposite direction to the seed hypothesis: the disulfide claim is over-annotated and the cluster binding is under-annotated.

### F007. The DISULFID feature has no evidence at all on the human entry

Reading the UniProt JSON directly:

| Record | Feature or statement | Evidence attached |
|---|---|---|
| P80404 (human) | Disulfide bond 321-321, "Interchain" | **empty evidences array**, no ECO code, no source |
| P80147 (pig) | Disulfide bond 321-321, "Interchain" | a single `ECO:0000250` (by similarity), no named source entry |
| P80404 | SUBUNIT "Homodimer; disulfide-linked" | `ECO:0000269|PubMed:15528998` |
| P80147 | SUBUNIT text | no evidence |
| P80147 | Cys163, Cys166 bind [2Fe-2S] | `ECO:0000269|PubMed:14534310` |
| P80404 | Cys163, Cys166 bind [2Fe-2S] | `ECO:0000250|UniProtKB:P80147` |
| P80404 | Gly164-Ser165, Thr381 bind PLP "in other chain" | `ECO:0000269|PubMed:10393538` |

The pig feature is inferred by similarity from the human one, and the human one has no evidence attached, so the whole annotation chain reduces to a suggestion in a single 2004 paper. A curator can remove the disulfide claim without losing any positive statement about the dimer, because the same records already encode cluster ligation across the subunit boundary and PLP contacts "in other chain".

### F004. The mutagenesis result is internally inconsistent with a specific disulfide loss

PMID:15528998 reports 1.5 titratable sulfhydryls per wild-type dimer and that "No reactive -SH groups were detected in the mutant enzymes". Human ABAT has 12 cysteines in the precursor (positions 12, 75, 163, 166, 197, 205, 224, 269, 321, 334, 440, 467). In the 1OHV dimer the only measurably exposed thiols are Cys163 and Cys166, which sit 26.6 Å from Cys321. **A single substitution at position 321 cannot abolish the DTNB reactivity of thiols 26.6 Å away in a correctly folded protein.** The simplest reading is that the C321 mutants were misfolded or cluster-deficient, and therefore both inactive and unreactive. The "Cys321 is essential for catalytic function" conclusion is a loss-of-folding phenotype.

The structural class supports that reading. Cys321 has a side-chain SASA of 3.2 Å² in the monomer, placing it in the buried-core class. Of the 10 pathogenic or likely pathogenic ABAT missense positions in ClinVar (272 missense records examined), **5 are buried core residues** with side-chain SASA below 10 Å² (Leu211, Phe213, Gly331, Gly465, Leu478), 2 are at the dimer interface (Arg220 111.7 Å², Asp237 140.3 Å²) and 2 are within 10 Å of PLP (Arg220 5.7 Å, Gly331 7.9 Å). ClinVar lists p.Cys321Arg only as uncertain significance, and lists no variant at Cys163 or Cys166.

{{figure:plot_4.png|caption=Structural placement of ClinVar pathogenic ABAT missense positions against Cys321: surface buried at the dimer interface versus distance to PLP. Only 2 of 10 pathogenic positions lie at the interface and 2 within 10 Å of PLP; Cys321 lies at neither.}}

{{figure:plot_5.png|caption=Pathogenic ABAT missense positions are mostly buried core residues (5 of 10 with side-chain SASA below 10 Å²), the same structural class as Cys321 at 3.2 Å². Substituting a buried core cysteine is expected to destabilise the PLP-binding domain, which accounts for the inactive C321 mutants without any disulfide.}}

### F005. Position 321 is cysteine only in mammals

All 19 reviewed UniProt EC 2.6.1.19 sequences were globally aligned to human P80404 (BLOSUM62, linear gap −8, implemented here after the affine-gap version exceeded the 60 s executor limit and was vectorised with a prefix-max).

| Human position | Role | Identical to human, of 19 |
|---|---|---|
| Asp326 | contacts the PLP pyridine nitrogen | 19 (100%) |
| Lys357 | forms the PLP Schiff base | 17 |
| Phe217 | lines the active site | 14 as F, 19 as F or conservative Y |
| Cys163 | [2Fe-2S] ligand | 8 |
| Cys166 | [2Fe-2S] ligand | 7 |
| **Cys321** | **hypothesis position** | **5, all mammals** |

In the 14 non-mammalian enzymes position 321 is valine in 10 (*Dictyostelium discoideum*, *Aspergillus nidulans*, *S. pombe*, *Mycosarcoma maydis*, *S. cerevisiae*, *Kluyveromyces lactis*, *M. bovis*, *M. tuberculosis* ×2, *M. leprae*) and isoleucine in 4 (*C. elegans*, *E. coli* GabT, *E. coli* PuuE, *B. subtilis*). No non-mammalian GABA-AT has a cysteine there, so no cross-species disulfide is possible, yet all of these enzymes catalyse the reaction. The mammalian cysteine is an isosteric substitution at a hydrophobic core site.

The cluster is also dispensable for catalysis in bacteria: *E. coli* GabT (PDB 1SFF, 32.2% identity to human) is a four-chain fold-type I GABA-AT with no `FES` group and zero `SSBOND` records. Catalysis by GABA transaminases requires neither a thiol at 321 nor the [2Fe-2S] cluster.

### F006. The measurement is made on well-ordered, fully occupied atoms

A quality audit was run specifically to pre-empt the objection that the crystals captured a reduced or disordered Cys321:

| Control | Result |
|---|---|
| Chains audited | 28, across 7 entries |
| Cys321 SG occupancy | 1.00 in 28/28 chains |
| Mean B-factor ratio, SG to whole-structure mean | 1.02 (range 0.76-1.41) |
| Resolution range | 1.63 Å (4Y0H), 1.70 (4ZSW), 1.95 (6B6G), 2.19 (4Y0D), 2.30 (1OHV, 1OHW), 2.80 (1OHY) |
| Independent laboratories | 3 |
| Crystal forms and ligand states | 2 forms; apo, vigabatrin, γ-ethynyl-GABA, CPP-115-type inactivators |
| Any SG-SG below 2.5 Å, or any SSBOND | none in any entry |
| Cys163 and Cys166 B-factors | 10.8-28.2, consistently below the structure mean |

A redox artifact of crystallisation would have to have acted identically in every crystal form, ligand state and laboratory.

{{figure:plot_2.png|caption=Model quality at Cys321 (occupancy and B-factor ratio across 28 chains), the E. coli GabT comparator, and conservation of position 321 against the PLP and cluster control positions across 19 reviewed EC 2.6.1.19 sequences.}}

### F008. The dimer interface is 10,540 Å², and Cys321 contributes none of it

Shrake-Rupley surface areas on the 1OHV chain A/B catalytic dimer (240-point spheres, 1.4 Å probe, cKDTree neighbour lists):

| Quantity | Value |
|---|---|
| SASA chain A alone | 20,401 Å² |
| SASA chain B alone | 20,481 Å² |
| SASA of the A/B dimer | 30,342 Å² |
| Total buried surface | **10,540 Å²** |
| Interface area per subunit | 5,270 Å² |
| Chain-A residues burying >1 Å² | 127 |
| Largest contributors | Asp237 140.3, Met198 119.1, Ile65 118.2, Leu134 117.2, Met222 117.0, Asn200 114.4, Arg220 111.7, Ile126 110.2, Trp382 109.2 Å² |
| Cys163 and Cys166 buried at the interface | 25.9 and 21.7 Å² |
| Chain-B atoms within 4 Å of chain-A PLP | 7, closest Thr381 OG1 at 2.61 Å |
| **Cys321 buried on dimerisation** | **0.00 Å², zero atoms** |

The dimer is obligate for three reasons that have nothing to do with a disulfide: a 10,540 Å² interface, a metal cluster whose four thiolate ligands come from both chains, and an active site completed *in trans* by Asn380 and Thr381 of the partner subunit. That last point is what justifies the existing `contributes_to` qualifier on GO:0034386.

{{figure:plot_3.png|caption=The GABA-AT dimer interface quantified: 10,540 Å² of buried surface across 127 chain-A interface residues, with cross-subunit contacts reaching the PLP of the partner chain. Cys321 buries 0.00 Å² and contributes zero atoms.}}

---

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) | direct assay + mutant phenotype | source of hypothesis | Cys321 forms an interchain disulfide required for activity | WT human GABA-T active, C321 mutants inactive; 1.5 SH/dimer titrated by DTNB with 95% activity loss; 100 kDa species dissociable by 2-mercaptoethanol | recombinant human brain GABA-T, site-directed mutants | Authors state the disulfide as a suggestion. No direct disulfide mapping (no non-reducing mass spectrometry, no stoichiometry on the putative S-S). Mutants lost **all** reactive thiols, which a single substitution cannot do in a folded protein. |
| [PMID: 14534310](https://pubmed.ncbi.nlm.nih.gov/14534310/) | structural, X-ray 2.3 Å | <i class="fa-solid fa-circle-xmark"></i> refutes | Is there an interchain disulfide at the dimer centre? | Native, vigabatrin and γ-ethynyl-GABA structures (1OHV, 1OHW, 1OHY) show a [2Fe-2S] cluster at the centre of the dimer; no disulfide reported | pig liver enzyme P80147, 94.8% identical to human | Pig, not human. No human experimental structure exists. |
| This work, 7 PDB entries | computational on experimental coordinates | <i class="fa-solid fa-circle-xmark"></i> refutes | Cys321-Cys321 interchain SG-SG distance | 38.04 ± 0.19 Å over 14 dimers; no SG-SG pair below 2.5 Å; 0 SSBOND records | pig GABA-AT, 1.63-2.80 Å | Numbering offset verified empirically (461/461 CA match at precursor − 28). Crystals could in principle be reduced, but 7 crystallisations from 3 laboratories agree. |
| This work, SASA on 1OHV A/B | computational | refutes and qualifies | Is Cys321 accessible for disulfide formation or DTNB titration? | SG SASA 0.3 Å²; entire 5.5 Å shell intrasubunit; only exposed thiols are Cys163 (15.5 Å²) and Cys166 (4.3 Å²) | pig dimer coordinates, 1.4 Å probe | Static single conformer; does not exclude transient exposure in a partly unfolded state. |
| This work, AF-P80404-F1 v6 | computational | <i class="fa-solid fa-circle-xmark"></i> refutes | Does the human enzyme differ from pig at Cys321? | 0.24 Å CA RMSD over 461 residues; pLDDT 98.9 at Cys321; human dimer model gives SG-SG 37.9 Å, SG SASA 0.00 Å² | human ABAT, AlphaFold DB | A model, not an experiment. AlphaFold DB provides only the monomer; the dimer was assembled by superposition onto the pig dimer, so interface geometry is inherited from pig. |
| This work, Fe-SG distances in 7 structures | computational on experimental coordinates | <i class="fa-solid fa-scale-balanced"></i> competing explanation | What actually bridges the two subunits? | Each cluster ligated by Cys163 and Cys166 from **both** subunits, 4 Fe-SG bonds at 2.24-2.54 Å, one cluster per dimer | pig GABA-AT, all 7 entries | Direct measurement. Whether a cluster-bridged dimer survives SDS-PAGE as a 100 kDa species was not tested here. |
| This work, 19 EC 2.6.1.19 sequences | structural / evolutionary | <i class="fa-solid fa-circle-xmark"></i> refutes | Is a thiol at 321 required for catalysis? | Cys in 5/19 (all mammals), Val in 10, Ile in 4; controls Asp326 19/19, Lys357 17/19, Phe217 F or Y 19/19 | reviewed UniProt entries | Alignment validated by control positions. Global alignment with a linear gap penalty, so local indel placement is approximate. |
| This work, quality audit of 28 chains | computational | refutes a counter-argument | Could the 38 Å reflect a reduced or disordered state? | SG occupancy 1.00 in 28/28; B-factor ratio 1.02 (0.76-1.41) | 7 entries, 3 laboratories, 2 crystal forms | Rules out per-structure modelling artifacts, not a universal redox state of all pig preparations. |
| UniProt P80404 / P80147 | <i class="fa-solid fa-database"></i> database | qualifies | Current annotation state | SUBUNIT "Homodimer; disulfide-linked" (ECO:0000269|PubMed:15528998); DISULFID 321 with **empty evidence array** on human and ECO:0000250 on pig; COFACTOR "Binds 1 [2Fe-2S] cluster per homodimer" | retrieved 2026-11-28 | The human record holds two statements about the same interface that are hard to reconcile. |
| QuickGO, P80404 / P80147 / P61922 / P50554 | <i class="fa-solid fa-database"></i> database | qualifies | Is the cluster captured in GO? | No GABA-AT ortholog carries GO:0051537; PMID:15528998 supports GO:0034386 (contributes_to, IDA), GO:0006540 (IDA), GO:0032144 (part_of, IDA) | retrieved 2026-11-28 | Those three GO annotations rest on other content of the paper and are independent of the disulfide claim. |
| ClinVar, 272 ABAT missense records | <i class="fa-solid fa-database"></i> database | qualifies | Human genetic support for Cys321 being essential | p.Cys321Arg is uncertain significance; no variant at Cys163 or Cys166; no cysteine among the 10 pathogenic/likely pathogenic missense variants | retrieved 2026-11-28 | Absence of pathogenic cysteine variants reflects sparse sampling of a rare disease gene, not demonstrated dispensability. |
| [PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/) | mutant phenotype, human disease | context | Which residues matter clinically | GABA-T deficiency reported in three unrelated families; homozygous p.Gln296His shown pathogenic in vitro | human patients | Does not address Cys321. |
| [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/) | direct assay, co-IP, rescue | context | Is GABA transamination the whole core function? | ABAT also functions in mitochondrial nucleoside salvage, converting dNDPs to dNTPs; ABAT mutation causes mtDNA depletion syndrome | human subjects, fibroblasts, photoreceptor cells | Relevant to core-function framing, independent of the disulfide question. |

---

## GO curation implications

All rows below are **leads requiring curator verification**, not applied decisions. Current annotations were retrieved from QuickGO for UniProtKB:P80404 on 2026-11-28.

| Item | Current state | Recommended action | Rationale |
|---|---|---|---|
| UniProt P80404 SUBUNIT "Homodimer; disulfide-linked" (ECO:0000269|PubMed:15528998) | present | Change to "Homodimer" and move the cross-link statement to the [2Fe-2S] cluster | Interchain Cys321 SG-SG is 38.0 ± 0.2 Å; the cluster is ligated by Cys163 and Cys166 from both subunits |
| UniProt P80404 feature DISULFID 321 "Interchain" | present, evidence array empty | <i class="fa-solid fa-circle-xmark"></i> Remove, or demote to a caution or by-similarity note citing PMID:15528998 as a disputed claim | The human feature has no ECO code; the pig feature is ECO:0000250 inferred from it |
| UniProt P80147 feature DISULFID 321 "Interchain" (ECO:0000250) | present | Remove | Circular inference from the unevidenced human feature, contradicted by the pig enzyme's own structures |
| **GO:0051537** 2 iron, 2 sulfur cluster binding (MF) | **absent** from P80404, P80147, P61922, P50554 | <i class="fa-solid fa-lightbulb"></i> **Add** to pig P80147 with IDA from PMID:14534310, and to human P80404 with ISS from P80147 | Direct structural evidence exists and is already captured in UniProt BINDING features but not in GO |
| GO:0046872 metal ion binding (MF) | absent | Do not add separately | GO:0051537 is the more informative term and covers it |
| GO:0042803 protein homodimerization activity (MF) | absent from P80404, present on pig P80147 (IPI, PMID:648527) | Consider adding to P80404 by ISS, with no disulfide qualifier | The dimer is well supported by a 10,540 Å² interface, a shared cluster and cross-subunit PLP contacts; only the disulfide mechanism fails |
| GO:0032144 4-aminobutyrate transaminase complex (CC), part_of, IDA, PMID:15528998 | present | <i class="fa-solid fa-circle-check"></i> Retain | PMID:15528998 did purify an active dimeric human enzyme; the complex claim survives the failure of the disulfide interpretation |
| GO:0034386 4-aminobutyrate:2-oxoglutarate transaminase activity (MF), contributes_to, IDA, PMID:15528998 | present | <i class="fa-solid fa-circle-check"></i> Retain, with the `contributes_to` qualifier | The qualifier is justified by the active site built from both subunits (7 chain-B atoms within 4 Å of chain-A PLP, Thr381 OG1 at 2.61 Å), independent of any disulfide |
| GO:0006540 GABA shunt (BP), involved_in, IDA, PMID:15528998 | present | <i class="fa-solid fa-circle-check"></i> Retain | Core catabolic function, independently supported and unaffected by this hypothesis |
| Core function framing | n/a | Keep GABA transamination in the mitochondrial matrix as the core function; treat mitochondrial nucleoside salvage ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)) as a second, separately evidenced role | Neither role depends on a Cys321 disulfide |

"Protein binding" is deliberately absent from these recommendations. Where subunit association needs a term, GO:0042803 (protein homodimerization activity) and GO:0032144 (4-aminobutyrate transaminase complex) are the informative options, and GO:0051537 captures the molecular function the interface chemistry actually performs.

---

## Mechanistic scope

The immediate molecular activity under test is covalent cross-linking of two ABAT subunits through a Cys321-Cys321 disulfide, and the proposed requirement of that bond for 4-aminobutyrate:2-oxoglutarate transaminase activity.

**Direct gene-product chemistry.** ABAT is a fold-type I, PLP-dependent aminotransferase of the mitochondrial matrix. Catalysis runs through the Schiff base at Lys357, with Asp326 contacting the PLP pyridine nitrogen. The active site of each subunit is completed by the partner chain: Gly164-Ser165 and Thr381 contact PLP "in other chain" per UniProt (ECO:0000269|PubMed:10393538), and the measurement here puts 7 chain-B atoms within 4 Å of the chain-A PLP, closest Thr381 OG1 at 2.61 Å. One [2Fe-2S] cluster per dimer is ligated by Cys163 and Cys166 from both subunits. Cys321 is a buried free thiol in the hydrophobic core of the PLP-binding domain of one subunit, 19.9 Å from PLP and 26.6 Å from the cluster, taking part in neither.

**Downstream and inferred.** The inactivity of the C321A and C321S mutants is a loss-of-function readout that does not by itself specify a mechanism. Two mechanisms fit it: loss of a functional cross-link, or destabilisation of a buried core position. The second is favoured because the mutants also lost thiol reactivity located 26.6 Å away, which a folded protein could not do, and because 5 of the 10 pathogenic ABAT missense positions in ClinVar belong to the same buried-core structural class as Cys321. The clinical phenotype of ABAT deficiency (epileptic encephalopathy, psychomotor retardation, mtDNA depletion) is several steps downstream and does not discriminate between the two readings.

```dot
digraph model {
  rankdir=LR;
  "Two ABAT\nsubunits" -> "10,540 A2 interface\n127 residues per chain" -> "Obligate dimer";
  "Two ABAT\nsubunits" -> "[2Fe-2S] cluster\nCys163 + Cys166\nfrom both chains" -> "Obligate dimer";
  "Two ABAT\nsubunits" -> "PLP contacted in trans\nAsn380, Thr381" -> "Active site completed\nacross the interface";
  "Obligate dimer" -> "Active site completed\nacross the interface" -> "GABA transamination";
  "[2Fe-2S] cluster\nCys163 + Cys166\nfrom both chains" -> "DTNB modifies Cys163\n3.62 A from PLP" -> "95% activity loss";
  "[2Fe-2S] cluster\nCys163 + Cys166\nfrom both chains" -> "2-mercaptoethanol\ndisassembles cluster" -> "100 kDa species\ndissociates";
  "Cys321\nburied core thiol\nSASA 0.3 A2" -> "C321A / C321S" -> "Misfolded,\ncofactor-deficient protein" -> "Inactive,\nno reactive SH";
  "Cys321\nburied core thiol\nSASA 0.3 A2" -> "Proposed Cys321-Cys321\ndisulfide" [style=dashed];
  "Proposed Cys321-Cys321\ndisulfide" -> "Refuted: SG-SG 38.04 A\n0 SSBOND, 0.00 A2 buried" [style=dashed];
}
```

---

## Evidence base

**[PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/)**, *Cysteine-321 of human brain GABA transaminase is involved in intersubunit cross-linking*. The origin of the hypothesis and of the UniProt annotation. The authors' own wording is conditional: "These results suggest that the Cys321 residue is essential for the catalytic function of GABA-T, and that it is involved in the formation of a disulfide link between two monomers of human brain GABA-T." Three reported observations anchor the paper: "The purified wild type GABA-T enzyme was enzymatically active, whereas the mutant enzymes were inactive"; "Wild type GABA-T, but not the mutants, existed as an oligomeric species of Mr = 100,000 that was dissociable by 2-mercaptoethanol"; and "Reaction of 1.5 sulfhydryl groups per wild type dimer with 5,5′-dithiobis-2-nitrobenzoic acid (DTNB) produced about 95% loss of activity. No reactive -SH groups were detected in the mutant enzymes." Each observation is reproduced by the [2Fe-2S] model, and the last is positively inconsistent with a folded single-substitution mutant.

**[PMID: 14534310](https://pubmed.ncbi.nlm.nih.gov/14534310/)**, *Structures of gamma-aminobutyric acid (GABA) aminotransferase, a pyridoxal 5'-phosphate, and [2Fe-2S] cluster-containing enzyme, complexed with gamma-ethynyl-GABA and with the antiepilepsy drug vigabatrin*. The primary structural report behind 1OHV, 1OHW and 1OHY: "Intriguingly, all three structures revealed a [2Fe-2S] cluster of yet unknown function at the center of the dimeric molecule in the vicinity of the PLP cofactors." This paper supplies the coordinates on which the refutation rests and identifies the competing interface feature. Its own framing of the cluster as "of yet unknown function" is part of why no GO molecular function term was ever attached.

**[PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)**, *The GABA transaminase, ABAT, is essential for mitochondrial nucleoside metabolism*. Relevant to core-function framing: "Nucleoside rescue and co-IP experiments pinpoint that ABAT functions in the mitochondrial nucleoside salvage pathway to facilitate conversion of dNDPs to dNTPs." A second evidenced role for ABAT that is independent of this hypothesis and should be curated separately.

**[PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/)**, *Phenotyping GABA transaminase deficiency: a case description and literature review*. Clinical context for ABAT loss of function, reporting a homozygous c.888G>T (p.Gln296His) variant shown pathogenic in vitro, in a disorder "reported in only three unrelated families". It establishes how sparsely sampled the human variant set is, which is why the absence of a pathogenic Cys321 variant carries little weight either way.

**[PMID: 33735567](https://pubmed.ncbi.nlm.nih.gov/33735567/)**, *Theoretical and Mechanistic Validation of Global Kinetic Parameters of the Inactivation of GABA Aminotransferase by OV329 and CPP-115*. Orientation on the inactivator work that produced several of the later structures in the measurement set. It does not address the disulfide question.

**Database records.** UniProt P80404 and P80147 (REST .txt, .fasta and .json), QuickGO annotation and ontology APIs, RCSB file download and search API, AlphaFold DB API, NCBI E-utilities for ClinVar. These are treated as orientation and as the object of the annotation forensics, not as independent evidence for the biology.

<i class="fa-solid fa-triangle-exclamation"></i> **Searches that returned nothing usable.** PubMed queries on mitochondrial matrix redox potential and disulfide stability, on heterologous expression of human GABA-T in *E. coli*, and on refinement details of the pig GABA-AT structures returned 0 or 1 result each. Those gaps are reported as gaps rather than filled by inference.

---

## Conflicts and alternatives

**Database carry-over is the main conflict.** The annotation chain is circular: human DISULFID 321 has no evidence, pig DISULFID 321 is `ECO:0000250` from human, and the only primary source anywhere is a conditional sentence in PMID:15528998. Nothing in that chain is an independent confirmation.

**Organism difference does not rescue the hypothesis.** The obvious objection is that all experimental structures are pig. Pig P80147 is 94.8% identical to human P80404 over 500 residues, the human AlphaFold model superposes at 0.24 Å CA RMSD over 461 residues with pLDDT 98.9 at Cys321, and Cys163, Cys166 and Cys321 are conserved in human, pig, mouse and rat. A 36 Å difference in the position of a conserved buried residue between two 95%-identical orthologs has no precedent.

**Experimental artifact is the most plausible alternative reading of the original paper.** Substituting a buried core cysteine in the PLP-binding domain is expected to destabilise the fold. The reported total loss of DTNB-reactive thiols in single-substitution mutants is the signature of that outcome, because the reactive thiols are Cys163 and Cys166 at the cluster site, 26.6 Å away.

**Crystallographic redox state is the one remaining escape route, and it is narrow.** It would require that every preparation used for all 7 entries was reduced, across 3 laboratories, 2 crystal forms and 4 ligand states, and even then the two thiols would have to travel 36 Å to meet.

**Paralog and isoform confusion are not issues here.** ABAT has no close human paralog that would be mistaken for it in this assay, and the structural measurements are on a single gene product with no alternative-isoform complication at position 321.

**One line of reasoning that did not hold up, reported as a self-correction.** An early draft figure claimed that ABAT disease variants cluster at the active site or the dimer interface while Cys321 sits at neither. The computed data do not support that claim: only 2 of 10 pathogenic positions are at the interface and 2 are within 10 Å of PLP. The figure was regenerated with the accurate statement, that 5 of 10 are buried core residues, which strengthens the misfolding interpretation rather than weakening it, since Cys321 (side-chain SASA 3.2 Å²) belongs to that same class.

---

## Limitations and knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| <i class="fa-solid fa-triangle-exclamation"></i> No experimental human ABAT structure | RCSB text search on reference accession P80404 returns 0 entries | Every structural measurement is on pig P80147 (94.8% identity) or on a model | A human GABA-AT crystal or cryo-EM structure, which would also settle cluster occupancy in the human enzyme |
| The human dimer model inherits pig interface geometry | AlphaFold DB provides only the P80404 monomer; the dimer was built by superposition onto 1OHV | A genuinely human-predicted interface would be an independent check, not a transfer | AlphaFold-Multimer or Boltz prediction of the P80404 homodimer, reporting inter-chain PAE at Cys321 and at Cys163/Cys166 |
| Static conformers only | Shrake-Rupley SASA on single crystal conformers and one model | Does not exclude transient Cys321 exposure during folding or in a partly unfolded state | Molecular dynamics with thiol-accessibility tracking, or hydrogen-deuterium exchange on the purified enzyme |
| Redox state of the crystallised enzyme | Occupancy 1.00 in 28/28 chains, B-factor ratio 1.02, 7 entries, 3 laboratories, 2 crystal forms | A universally reduced preparation is the only remaining route to rescuing the disulfide, and it would still have to close 36 Å | Non-reducing SDS-PAGE and intact-mass or peptide-level mass spectrometry on freshly purified human GABA-T |
| Whether a cluster-bridged dimer survives SDS-PAGE | Not tested here; the 100 kDa species is reported in PMID:15528998 | The 100 kDa band is the single observation that most resembles a covalent link | Non-reducing SDS-PAGE of wild-type human GABA-T with and without iron chelators or cluster-disrupting agents |
| Cluster occupancy and function in human ABAT | UniProt records the cofactor by similarity; the cluster's function is "yet unknown" per PMID:14534310 | GO:0051537 on human P80404 would be ISS until measured | UV-visible and EPR spectroscopy, plus iron and acid-labile sulfide quantitation, on recombinant human ABAT |
| Folding state of the original C321 mutants | Inferred from structure and from the reported loss of all DTNB-reactive thiols | Distinguishes "disulfide lost" from "protein misfolded", which is the whole mechanistic question | Circular dichroism, thermal shift, PLP absorbance at 415 nm and iron content on freshly expressed C321A and C321S protein |
| Sparse human genetics at Cys321 | ClinVar, 272 ABAT missense records; p.Cys321Arg is uncertain significance | Cannot be used as positive or negative evidence given three reported families worldwide | Deep mutational scanning of ABAT, or gnomAD constraint at codon 321 |
| Local `*-bioinformatics` analyses withheld | Stated in the brief | This report was produced without them, so agreement or disagreement is a genuine cross-check | Comparison after the run |

---

## Discriminating tests

<i class="fa-solid fa-flask"></i> **Non-reducing mass spectrometry on purified human GABA-T.** Alkylate free thiols with iodoacetamide under non-reducing conditions, digest, and look for a Cys321-Cys321 cross-linked peptide. The disulfide model predicts one; the cluster model predicts Cys321 recovered as a carbamidomethylated free cysteine after denaturation and no cross-linked peptide. This is the single most direct discriminator and uses a standard proteomics workflow.

<i class="fa-solid fa-vial"></i> **Iron chelation versus reduction on the 100 kDa species.** Run non-reducing SDS-PAGE on wild-type enzyme treated separately with 2-mercaptoethanol, with a chelator such as EDTA or bathophenanthroline, and with neither. The cluster model predicts the oligomer dissociates with a chelator alone; the disulfide model predicts dissociation only with a reductant.

<i class="fa-solid fa-flask"></i> **Fold-quality characterisation of C321A and C321S.** Express both mutants, then measure circular dichroism, thermal denaturation midpoint, PLP absorbance at 415 nm, and iron plus acid-labile sulfide content against wild type. The misfolding interpretation predicts reduced thermal stability, low PLP and low iron. The disulfide interpretation predicts a well-folded, PLP-loaded, iron-loaded monomer that simply fails to dimerise.

<i class="fa-solid fa-flask"></i> **Targeted cluster mutagenesis as the positive control.** Make C163A and C166A and compare them with C321A in the same experiment. If the DTNB and dissociation phenotypes track the cluster ligands and not Cys321, the reassignment is confirmed directly.

<i class="fa-solid fa-dna"></i> **Mammalian-to-non-mammalian swap.** Build C321V and C321I human ABAT, the residues present in 14 of 19 reviewed GABA transaminases. If these retain activity while C321A and C321S do not, the requirement at position 321 is steric bulk in a hydrophobic core, not a thiol.

<i class="fa-solid fa-microscope"></i> **Human structure or multimer prediction.** Determine a human ABAT structure, or at minimum run AlphaFold-Multimer on the P80404 homodimer and report inter-chain PAE at Cys321 against Cys163/Cys166. This removes the pig-to-human transfer from the argument.

<i class="fa-solid fa-magnifying-glass"></i> **Spectroscopic confirmation of the human cluster.** UV-visible and EPR spectra with iron and sulfide quantitation on recombinant human ABAT would convert GO:0051537 on P80404 from ISS to IDA.

---

## Curation leads

All items below are **leads requiring curator verification**.

### Reference snippets to verify

| Reference | Exact snippet to verify | Use |
|---|---|---|
| [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) | "These results suggest that the Cys321 residue is essential for the catalytic function of GABA-T, and that it is involved in the formation of a disulfide link between two monomers of human brain GABA-T." | Shows the claim is stated by its authors as a suggestion, which UniProt converted into a SUBUNIT statement and a DISULFID feature |
| [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) | "Reaction of 1.5 sulfhydryl groups per wild type dimer with 5,5′-dithiobis-2-nitrobenzoic acid (DTNB) produced about 95% loss of activity. No reactive -SH groups were detected in the mutant enzymes." | The internal inconsistency: a single substitution cannot abolish reactivity of thiols 26.6 Å away in a folded protein |
| [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) | "Wild type GABA-T, but not the mutants, existed as an oligomeric species of Mr = 100,000 that was dissociable by 2-mercaptoethanol." | The observation attributed to a disulfide, equally explained by cluster disassembly |
| [PMID: 15528998](https://pubmed.ncbi.nlm.nih.gov/15528998/) | "The purified wild type GABA-T enzyme was enzymatically active, whereas the mutant enzymes were inactive." | The loss-of-activity phenotype, reinterpreted as destabilisation of a buried core position |
| [PMID: 14534310](https://pubmed.ncbi.nlm.nih.gov/14534310/) | "Intriguingly, all three structures revealed a [2Fe-2S] cluster of yet unknown function at the center of the dimeric molecule in the vicinity of the PLP cofactors." | Primary evidence for the interface cluster, and the basis for adding GO:0051537 with IDA on pig |

### Candidate action changes

1. <i class="fa-solid fa-circle-xmark"></i> **Remove or caution** the UniProt feature `DISULFID 321 /note="Interchain"` on P80404. It carries an empty evidence array. If retained for historical reasons, label it as a disputed claim citing PMID:15528998 and the contradicting structures.
2. **Remove** the same feature on P80147, whose only support is `ECO:0000250` inferred from the unevidenced human feature and which is contradicted by the pig enzyme's own seven crystal structures.
3. **Change** SUBUNIT "Homodimer; disulfide-linked" to "Homodimer", and state the interface chemistry as a [2Fe-2S] cluster ligated by Cys163 and Cys166 of both subunits.
4. <i class="fa-solid fa-lightbulb"></i> **Add GO:0051537** (2 iron, 2 sulfur cluster binding) to P80147 with IDA from PMID:14534310 and to P80404 with ISS from P80147. The term is currently absent from P80404, P80147, P61922 and P50554.
5. **Retain** GO:0034386 with its `contributes_to` qualifier, GO:0032144 (`part_of`) and GO:0006540 (`involved_in`), all IDA from PMID:15528998. They rest on content of that paper that the refutation does not touch.
6. **Consider** GO:0042803 (protein homodimerization activity) on P80404 by ISS from pig P80147, with no disulfide qualifier.

### Suggested questions for the curator

- Does the AI review text for ABAT repeat the "disulfide-linked homodimer" phrasing taken from UniProt? If so, it inherits an unevidenced claim and should be corrected at the same time as the feature.
- Should the `contributes_to` qualifier on GO:0034386 be justified in the review by the shared active site (Asn380 and Thr381 contacting the partner chain's PLP) rather than by dimer covalency?
- Is there a mechanism for flagging a UniProt feature whose evidence array is empty, so that the human DISULFID 321 entry is not propagated to further orthologs by similarity?

### Suggested experiments

Non-reducing mass spectrometry for a Cys321-Cys321 cross-linked peptide; chelator-versus-reductant dissociation of the 100 kDa species; fold-quality characterisation of C321A and C321S against C163A and C166A; C321V and C321I swaps matching the non-mammalian consensus; UV-visible and EPR spectroscopy on recombinant human ABAT to upgrade GO:0051537 from ISS to IDA.

---

## Provenance artifacts

Executed code and its output were saved for every analysis. No figure in this report implies an analysis that was not run.

| File | Contents |
|---|---|
| `provenance/cys321_evidence_matrix.tsv` | One row per evidence item: citation, evidence type, stance, claim tested, key finding, context, confidence and limitations |
| `provenance/conservation_EC2.6.1.19.tsv` | Residues aligned to human positions 163, 166, 321, 326, 357 and 217 in all 19 reviewed EC 2.6.1.19 sequences, with percent identity to human |
| `provenance/go_decision_table.tsv` | Per-item GO and UniProt decision table: current state, evidence examined, recommended action, rationale |
| `provenance/dimer_interface_and_variants.tsv` | Interface summary metrics, the top 15 chain-A interface residues, and structural placement of 10 ClinVar pathogenic positions plus Cys321Arg |
| `plot_1.png` to `plot_5.png` | Computed figures embedded above |

Methods were implemented from scratch inside the executor, because Biopython is not available there: PDB and mmCIF parsing with altloc handling, Shrake-Rupley SASA (golden-spiral sphere points, 1.4 Å probe, van der Waals radii C 1.70, N 1.55, O 1.52, S 1.80, Fe 1.80, with cKDTree neighbour lists), Kabsch superposition, and Needleman-Wunsch global alignment with BLOSUM62 vectorised by prefix-max. Data sources: UniProt REST, RCSB file download and search API, AlphaFold DB API, QuickGO, NCBI E-utilities, all retrieved 2026-11-28.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist conservation EC2.6.1.19](openscientist_artifacts/provenance_conservation_EC2.6.1.19.tsv)
- [OpenScientist cys321 evidence matrix](openscientist_artifacts/provenance_cys321_evidence_matrix.tsv)
- [OpenScientist dimer interface and variants](openscientist_artifacts/provenance_dimer_interface_and_variants.tsv)
- [OpenScientist go decision table](openscientist_artifacts/provenance_go_decision_table.tsv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.3.1rc1.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 6 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.