---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-23T09:41:05.534462'
end_time: '2026-12-23T09:41:06.742641'
duration_seconds: 1.21
template_file: templates/gene_hypothesis_deep_research.md
template_variables:
  organism: human
  gene: ARL13A
  gene_symbol: ARL13A
  uniprot_accession: Q5H913
  taxon_id: NCBITaxon:9606
  taxon_label: Homo sapiens
  focus_type: free_text
  hypothesis_slug: kgap-arl13a-paralog-determinants
  hypothesis_text: 'Whether human ARL13A retains any of the ciliary functions of its
    paralog ARL13B is unknown, and the question is whether sequence and comparative
    analysis can decide it, given that every functional annotation ARL13A carries
    by phylogenetic inference rests on experiments done on ARL13B-type proteins. Already
    recorded and not to be re-derived: that ARL13A (Q5H913) is a 290-residue Arf-family
    small GTPase in a PANTHER subfamily separate from ARL13B; that it lacks the conserved
    catalytic glutamine used for GTP hydrolysis by Arf-family GTPases; that in zebrafish
    embryos overexpressed tagged Arl13a localises to mitotic spindle microtubules
    and the midbody and to a subset of cilia, that its expression pattern diverges
    from arl13b, and that it is not required in the retina; and that loss-of-function
    variants appear among cheetah genes carrying premature stop codons. Single analysis
    only. The question is a determinant-by-determinant one, so do not answer it by
    overall similarity or by a percentage identity. ARL13B''s established activities
    each depend on identifiable sequence features: a guanine-nucleotide exchange activity
    towards ARL3, ciliary membrane anchoring by N-terminal palmitoylation, ciliary
    targeting through a C-terminal RVxP motif, and a coiled-coil plus proline-rich
    C-terminal extension that ARL13A''s length makes unlikely to be present in full.
    Take each in turn, name the residues in ARL13B''s own numbering and then in ARL13A''s
    through an alignment whose basis you state, say what ARL13A actually carries at
    each position, and confirm every ARL13A residue you name against the local UniProt
    record. Then calibrate rather than inspect: for each determinant, state whether
    its functional requirement was actually tested by mutagenesis in ARL13B or is
    inferred from structure or from the motif literature, and say which determinants
    would survive the loss you find. A determinant whose requirement was never tested
    cannot support a strong conclusion in either direction, and you should say so
    where that is the case. Then ask what the paralogy means. State when the ARL13A
    and ARL13B duplication occurred and what the gene''s fate has been since: whether
    ARL13A is intact across vertebrates or shows lineage-specific pseudogenisation,
    what fraction of sampled genomes carry premature stops or frameshifts, and whether
    the coding sequence shows the signature of purifying selection or of relaxed constraint.
    Give the sampled species and the counts rather than the generalisation. The cheetah
    observation is one data point, so state whether it is isolated or part of a pattern.
    Then ask whether the catalytic glutamine loss is decisive: say whether other Arf-family
    members lacking it are known to be nucleotide-binding but hydrolysis-dead, whether
    ARL13B''s own ciliary functions require ARL13A-type hydrolysis or only nucleotide
    binding, and whether a hydrolysis-dead paralog could still act as an ARL3 exchange
    factor, which is a distinct activity from its own GTPase cycle. Finally state
    whether any molecular function or biological process can be assigned to ARL13A,
    and whether the phylogenetically inferred ciliary annotations should stand. If
    the honest answer is that nothing beyond GTP binding is supported and that the
    inherited ciliogenesis and receptor-targeting annotations rest entirely on ARL13B
    experiments, say that plainly; a verdict that the inherited terms are unsupported
    for this paralog is a real and useful result. Do not convert a conserved fold
    into a conserved function, do not treat partial ciliary localisation of an overexpressed
    tagged protein as evidence of a ciliary function, and do not propose a GO term
    for an activity the analysis cannot place in this paralog specifically.'
  term_context: No specific term context supplied.
  reference_context: No specific reference context supplied.
  source_file: genes/human/ARL13A/ARL13A-ai-review.yaml
  source_selector: free-text
  source_context_yaml: "hypothesis: 'Whether human ARL13A retains any of the ciliary\
    \ functions of its paralog ARL13B is unknown,\n  and the question is whether sequence\
    \ and comparative analysis can decide it, given that every functional\n  annotation\
    \ ARL13A carries by phylogenetic inference rests on experiments done on ARL13B-type\
    \ proteins.\n  Already recorded and not to be re-derived: that ARL13A (Q5H913)\
    \ is a 290-residue Arf-family small GTPase\n  in a PANTHER subfamily separate\
    \ from ARL13B; that it lacks the conserved catalytic glutamine used for\n  GTP\
    \ hydrolysis by Arf-family GTPases; that in zebrafish embryos overexpressed tagged\
    \ Arl13a localises\n  to mitotic spindle microtubules and the midbody and to a\
    \ subset of cilia, that its expression pattern\n  diverges from arl13b, and that\
    \ it is not required in the retina; and that loss-of-function variants\n  appear\
    \ among cheetah genes carrying premature stop codons. Single analysis only. The\
    \ question is a determinant-by-determinant\n  one, so do not answer it by overall\
    \ similarity or by a percentage identity. ARL13B''s established activities\n \
    \ each depend on identifiable sequence features: a guanine-nucleotide exchange\
    \ activity towards ARL3,\n  ciliary membrane anchoring by N-terminal palmitoylation,\
    \ ciliary targeting through a C-terminal RVxP\n  motif, and a coiled-coil plus\
    \ proline-rich C-terminal extension that ARL13A''s length makes unlikely\n  to\
    \ be present in full. Take each in turn, name the residues in ARL13B''s own numbering\
    \ and then in ARL13A''s\n  through an alignment whose basis you state, say what\
    \ ARL13A actually carries at each position, and confirm\n  every ARL13A residue\
    \ you name against the local UniProt record. Then calibrate rather than inspect:\n\
    \  for each determinant, state whether its functional requirement was actually\
    \ tested by mutagenesis in\n  ARL13B or is inferred from structure or from the\
    \ motif literature, and say which determinants would\n  survive the loss you find.\
    \ A determinant whose requirement was never tested cannot support a strong\n \
    \ conclusion in either direction, and you should say so where that is the case.\
    \ Then ask what the paralogy\n  means. State when the ARL13A and ARL13B duplication\
    \ occurred and what the gene''s fate has been since:\n  whether ARL13A is intact\
    \ across vertebrates or shows lineage-specific pseudogenisation, what fraction\n\
    \  of sampled genomes carry premature stops or frameshifts, and whether the coding\
    \ sequence shows the signature\n  of purifying selection or of relaxed constraint.\
    \ Give the sampled species and the counts rather than\n  the generalisation. The\
    \ cheetah observation is one data point, so state whether it is isolated or part\n\
    \  of a pattern. Then ask whether the catalytic glutamine loss is decisive: say\
    \ whether other Arf-family\n  members lacking it are known to be nucleotide-binding\
    \ but hydrolysis-dead, whether ARL13B''s own ciliary\n  functions require ARL13A-type\
    \ hydrolysis or only nucleotide binding, and whether a hydrolysis-dead paralog\n\
    \  could still act as an ARL3 exchange factor, which is a distinct activity from\
    \ its own GTPase cycle.\n  Finally state whether any molecular function or biological\
    \ process can be assigned to ARL13A, and whether\n  the phylogenetically inferred\
    \ ciliary annotations should stand. If the honest answer is that nothing\n  beyond\
    \ GTP binding is supported and that the inherited ciliogenesis and receptor-targeting\
    \ annotations\n  rest entirely on ARL13B experiments, say that plainly; a verdict\
    \ that the inherited terms are unsupported\n  for this paralog is a real and useful\
    \ result. Do not convert a conserved fold into a conserved function,\n  do not\
    \ treat partial ciliary localisation of an overexpressed tagged protein as evidence\
    \ of a ciliary\n  function, and do not propose a GO term for an activity the analysis\
    \ cannot place in this paralog specifically.'\nfocus_type: free_text\ncontext:\
    \ []\nreference_id: []"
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
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: 437d1b02-2b08-413d-a847-ef7cfbf72439
provider_job_url: https://www.openscientist.io/job/437d1b02-2b08-413d-a847-ef7cfbf72439
run_metadata:
  job_id: 437d1b02-2b08-413d-a847-ef7cfbf72439
citation_count: 10
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 2
  validator_version: 0.9.1
artifact_count: 39
artifact_sources:
  openscientist_artifacts_zip: 39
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
- filename: provenance_arf_family_gmotif_census.csv
  path: openscientist_artifacts/provenance_arf_family_gmotif_census.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist arf family gmotif census
- filename: provenance_arl13a_gene_status.csv
  path: openscientist_artifacts/provenance_arl13a_gene_status.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist arl13a gene status
- filename: provenance_arl13a_length_by_clade.csv
  path: openscientist_artifacts/provenance_arl13a_length_by_clade.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist arl13a length by clade
- filename: provenance_biotypes.json
  path: openscientist_artifacts/provenance_biotypes.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist biotypes
- filename: provenance_determinant_conservation.csv
  path: openscientist_artifacts/provenance_determinant_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist determinant conservation
- filename: provenance_dnds_ng86.csv
  path: openscientist_artifacts/provenance_dnds_ng86.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist dnds ng86
- filename: provenance_ensembl_orthologs_full.csv
  path: openscientist_artifacts/provenance_ensembl_orthologs_full.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ensembl orthologs full
- filename: provenance_gnomad_plof_exonaware.csv
  path: openscientist_artifacts/provenance_gnomad_plof_exonaware.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad plof exonaware
- filename: provenance_gnomad_plof_hemizygous.csv
  path: openscientist_artifacts/provenance_gnomad_plof_hemizygous.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad plof hemizygous
- filename: provenance_gnomad_plof_loftee.csv
  path: openscientist_artifacts/provenance_gnomad_plof_loftee.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad plof loftee
- filename: provenance_gnomad_plof_variants.csv
  path: openscientist_artifacts/provenance_gnomad_plof_variants.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad plof variants
- filename: provenance_gtex_median_tpm.csv
  path: openscientist_artifacts/provenance_gtex_median_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex median tpm
- filename: provenance_hpa_ARL13A.json
  path: openscientist_artifacts/provenance_hpa_ARL13A.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa ARL13A
- filename: provenance_hpa_ARL13B.json
  path: openscientist_artifacts/provenance_hpa_ARL13B.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa ARL13B
- filename: provenance_human_vs_mouse_arl13a_gaps.csv
  path: openscientist_artifacts/provenance_human_vs_mouse_arl13a_gaps.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist human vs mouse arl13a gaps
- filename: provenance_nterm_amphipathic_moment.csv
  path: openscientist_artifacts/provenance_nterm_amphipathic_moment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist nterm amphipathic moment
- filename: provenance_ortholog_biotypes.csv
  path: openscientist_artifacts/provenance_ortholog_biotypes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ortholog biotypes
- filename: provenance_ortholog_ids.csv
  path: openscientist_artifacts/provenance_ortholog_ids.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ortholog ids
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
- filename: provenance_plot_11.json
  path: openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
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
- filename: provenance_plot_6.json
  path: openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_quickgo_ARL13A.csv
  path: openscientist_artifacts/provenance_quickgo_ARL13A.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo ARL13A
- filename: provenance_quickgo_ARL13B.csv
  path: openscientist_artifacts/provenance_quickgo_ARL13B.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist quickgo ARL13B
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


## Output

# Human ARL13A: do the inherited ciliary annotations survive a determinant-by-determinant test?

Hypothesis slug `kgap-arl13a-paralog-determinants`. Target UniProtKB Q5H913 (ARL13A, *Homo sapiens*, NCBITaxon:9606). Source file `genes/human/ARL13A/ARL13A-ai-review.yaml`, focus type `free_text`.

## Summary

Sequence and comparative analysis can decide the question the seed hypothesis poses, and the answer is that human ARL13A's phylogenetically inferred ciliary annotations are **over-annotated** and should be withdrawn. Three independent determinants that carry ARL13B into and within the cilium fail together in ARL13A. The C-terminal RVxP ciliary targeting motif is absent across the clade, present in the C-terminal 90 residues of 150/180 ARL13B orthologs and 0/95 full-length ARL13A orthologs (Fisher exact OR 182.5, p = 5.96e-57). The N-terminal amphipathic helix that couples ARL13B to the TULP3 tubby domain is degraded in ARL13A, with clade-wide median maximum hydrophobic moment 0.609 (n = 150) against 0.809 for ARL13B (n = 180), Mann-Whitney p = 2.91e-32. Of the two tandem N-terminal palmitoylation cysteines, only C8 is conserved in ARL13A (95.0%), while C9 is conserved in 51.4% of ARL13A orthologs against 98.8% of ARL13B orthologs. QuickGO confirms the seed premise rather than leaving it assumed: all 8 annotation rows on Q5H913 are IBA or IEA, none experimental, and the with/from field of GO:0097730 names human ARL13B (Q3SXY8) itself as a source.

The residue the seed hypothesis treats as the candidate discriminator, the catalytic glutamine, carries no information. A census of all 30 reviewed human Arf-family and Sar1-family GTPases aligned to ARF1 (P84077) shows the ARF1 Q71 column occupied by glutamine in 19/30 and substituted in 11/30, including SAR1A and SAR1B (both His79), which complete a normal GTP hydrolysis cycle using the Sec23 GAP in trans. ARL13B itself carries Gly75 at that column in 176/177 orthologs. Every demonstrated ARL13B activity was therefore measured in a protein that already lacks the glutamine. The informative lesion sits elsewhere: the invariant switch I threonine (ARF1 T48) is present in 29/30 human family members and absent only in ARL13A, which carries Cys52, a substitution fixed across 116/146 ARL13A orthologs. That argues for removal of MF GO:0003924 GTPase activity alongside the ciliary terms, while MF GO:0005525 GTP binding survives on an intact P-loop, DxxG and NKxD.

ARL13A is a functional gene with an unidentified function. All 21 human-ortholog dN/dS comparisons sit under purifying selection (median 0.315, range 0.098-0.431, one-sample Wilcoxon against omega = 1, W = 0.0, p = 4.77e-07), the duplication dates to Euteleostomi (TimeTree 429 Mya), and expression is testis-restricted and post-meiotic by two independent sources (GTEx v8 tau = 0.992 with testis 16.64 TPM against a 0.13 TPM tissue median; HPA single cell peaking in early spermatids at 63.1 nCPM). Set against that, 49 men in gnomAD v4 carry nonsense-mediated-decay-competent loss-of-function alleles in hemizygous state, the gene has been lost outright in 23 of 37 sampled species, and 48/150 surviving ARL13A reading frames fall below 80% of their clade median length. A curator should carry forward an unidentified male germ-line function and should treat the sperm-flagellum protein localization as a lead only, because it rests on one antibody for which the Human Protein Atlas API returned no reliability score.

## Executive judgment

<i class="fa-solid fa-circle-xmark"></i> **Verdict on the inherited ciliary annotations: over-annotated.** GO:0097500, GO:1905515, GO:0031514, GO:0060170, GO:0097730 and GO:0097731 are not supported for Q5H913.

<i class="fa-solid fa-scale-balanced"></i> **Verdict on the hypothesis that sequence and comparative analysis can decide the question: partially supported, in a direction the seed hypothesis did not anticipate.** The analysis decides the ciliary question, and it decides it on determinants the seed hypothesis did not name, while the determinant the seed hypothesis leads with turns out to be uninformative.

Ten points carry the judgment.

1. The catalytic glutamine is absent from ARL13B as well as ARL13A (ARF1 Q71 maps to ARL13B G75 and ARL13A D75 at a constant +4 offset). It cannot distinguish the paralogs and cannot support an argument in either direction.
2. The glutamine is absent from 11/30 human Arf-family GTPases, including SAR1A and SAR1B, which hydrolyse GTP through a GAP-supplied residue in trans. Loss of the glutamine predicts GAP-dependent hydrolysis and nothing more.
3. The RVxP ciliary targeting motif, whose requirement was tested by targeted mutagenesis in mouse (`Arl13bV358A`), is absent from ARL13A clade-wide. The internal RVEP at human ARL13A 161-164 is a coincidental match inside the G domain, aligned to ARL13B Q161-I162-E163-P164.
4. The TULP3-binding N-terminal amphipathic helix, a fifth determinant the seed hypothesis does not list, is degraded in ARL13A across 150 orthologs. It matters more than the glutamine because it is the determinant that delivers ARL13B into the cilium, and it operates independently of palmitoylation.
5. One of the two palmitoylation cysteines is retained (C8, 95.0%) and the other is half-lost (C9, 51.4%). A mono-palmitoyl anchor without a ciliary targeting sequence and without an intact TULP3 helix does not place a protein in a cilium.
6. ARL13A is the only one of 30 human Arf-family GTPases to have lost the invariant switch I threonine (Cys52). The requirement for that threonine was tested by mutagenesis in Ras (Thr-35), never in ARL13B, so the inference transfers by conserved mechanism.
7. All 8 GO annotations on ARL13A are IBA or IEA with zero experimental evidence codes, and the sources of the IBA transfers resolve to mouse Arl13b (MGI:1915396), *C. elegans* arl-13 (WBGene00021349) and human ARL13B (Q3SXY8).
8. Human ARL13A transcription is confined to testis and peaks in early spermatids. The protein-level sperm localization is downgraded to a lead: one antibody, no reliability score returned, and HPA lists overlapping sperm compartments for ARL13B, so paralog cross-reactivity is open.
9. Where ARL13A survives it is under purifying selection in 21/21 ortholog pairs, and its 1.39-fold elevated dN/dS over ARL13B fits published evidence that X-linked genes escaping postmeiotic sex chromatin repression carry raised amino acid substitution rates.
10. The determinant losses sit in the human protein specifically. Human ARL13A (290 aa) lacks 82 residues relative to mouse Arl13a (372 aa) in four blocks beginning at residues 191, 227, 234 and 288, with no gap inside the G domain at 1-190.

## Determinant-by-determinant table

Alignment basis: global Needleman-Wunsch of Q5H913 against Q3SXY8 with BLOSUM62, gap open -11, gap extend -1, implemented in pure numpy and saved in `provenance/arl13a_determinant_analysis.py`. Residues 1-60 align without a gap, so N-terminal positions map one-to-one. Every ARL13A residue named below was read directly from the UniProt Q5H913 sequence. Ortholog percentages come from Ensembl Compara one-to-one ortholog protein sequences at the aligned column.

| Determinant | ARL13B residues | ARL13A residues | What ARL13A carries | Requirement tested in ARL13B? | Survives the loss? |
|---|---|---|---|---|---|
| N-terminal palmitoylation | C8, C9 | C8, C9 (plus C11) | C8 conserved in 133/140 orthologs (95.0%); C9 in 71/138 (51.4%, Trp in 58); mouse Arl13a has C8, W9 | <i class="fa-solid fa-circle-check"></i> Yes, in vivo in mouse kidney | Partly. A mono-palmitoyl anchor is plausible. It does not confer ciliary entry on its own |
| C-terminal RVxP ciliary targeting motif | R358, V359, E360, P361 (mouse R357-P360) | No aligned counterpart; ARL13A ends at 290 | Absent. 0/95 long ARL13A orthologs (>= 340 aa) carry an RVxP in the C-terminal 90 aa, against 150/180 ARL13B orthologs | <i class="fa-solid fa-circle-check"></i> Yes, by the `Arl13bV358A` point mutant | No. This is the firmest determinant and it is gone |
| Coiled coil plus proline-rich extension | 361-381 proline-rich; coiled coil 192-245 | 0/21 aligned columns for 361-381; coiled-coil region aligns 49/54 columns | Ser/Thr/Pro-rich with a helix-breaking PP at 195-196; median Pro fraction in the C-terminal 90 aa 0.067 against 0.178 for ARL13B | <i class="fa-solid fa-circle-question"></i> Partly. The C-terminal helix is required for GEF activity; the proline-rich tail itself was never individually mutated | No for the proline-rich tail. Uncertain for the coiled coil |
| ARL3 guanine nucleotide exchange activity | R79 (GEF-dead allele `Arl13bR79Q`) | R79 | Arg in 124/148 ARL13A orthologs (83.8%), against 178/178 in ARL13B | <i class="fa-solid fa-circle-check"></i> Yes, R79Q is enzymatically GEF-dead while remaining ciliary | <i class="fa-solid fa-circle-question"></i> Cannot be excluded on this residue. The G-domain-plus-C-terminal-helix architecture that supports the activity is incomplete |
| Catalytic glutamine (G3) | G75 (ARF1 Q71 column) | D75 | Asp in 77/148 ARL13A orthologs, Ser 44, Gly 15, never Gln | <i class="fa-solid fa-circle-xmark"></i> Never tested. The residue is already absent from ARL13B | Uninformative for this comparison |
| Switch I threonine | T52 (177/177 orthologs) | C52 | Cys in 116/146 ARL13A orthologs (79.5%); mouse Arl13a has Glu52 | <i class="fa-solid fa-circle-question"></i> Tested in Ras (Thr-35), never in ARL13B | No. Predicts nucleotide binding without normal effector-coupled switching |
| P-loop GxxxxGK[S/T] | 28-GLDNAGKT-35 | 28-GLNNSGKT-35 | G28 95.7%, K34 95.0%, T35 85.6% | Not individually tested; canonical | Yes. Retained |
| G4 NKxD | N130, D133 | N130, D133 | N130 98.6%, D133 98.0% | Not individually tested; canonical | Yes. Retained |
| TULP3-binding amphipathic helix | peak mean hydrophobic moment 0.818 at 12-22, `FKRWREPVRKV` | the same window scores 0.549; own maximum 0.625 at 3-13 | Clade-wide median maximum 0.609 (n = 150) against 0.809 (n = 180) | <i class="fa-solid fa-circle-check"></i> Yes, TULP3 is required for ARL13B ciliary transport through this sequence | No. Computational prediction, with no structure of either paralog N-terminus |

{{figure:plot_1.png|caption=Determinant mapping and first-pass comparative context. Ortholog length distributions for the two paralogs, the human expression context, and the Nei-Gojobori dN/dS recomputation from Ensembl Compara codon alignments. Human ARL13A at 290 aa sits well below its own ortholog median of 366 aa, which is why every determinant call was repeated clade-wide rather than on the human protein alone.}}

{{figure:plot_2.png|caption=Left: the ARF1-anchored G-motif census across all 30 reviewed human Arf-family and Sar1-family GTPases. The catalytic glutamine row is substituted in 11 of 30 proteins including SAR1A and SAR1B, so its absence from ARL13A carries no information. The switch I threonine row has a single substituted cell, ARL13A Cys52. Centre and right: the hydrophobic-moment profile of the N-terminal amphipathic helix that mediates TULP3-dependent ciliary transport, in the two human paralogs and across 330 one-to-one orthologs.}}

## Findings

### The catalytic glutamine is a shared ARL13 property, fixed before the duplication

Global alignment of ARF1 (P84077) against both paralogs gives a constant +4 offset across all G-box anchors (ARF1 K30 to position 34, D67 to 71, N126 to 130, D129 to 133). At the ARF1 Q71 column, ARL13B carries Gly75 and ARL13A carries Asp75. The motif strings in their own numbering read ARF1 70-WDVGGQD-76, ARL3 WDIGGQR, ARL2 WDVGGQK, ARL13B 69-FDLGGGI-75, ARL13A 69-YDLNGDL-75. Across Compara orthologs, position 75 is Gly in 176/177 ARL13B orthologs (99.4%) and never Gln, while in ARL13A it is Asp in 77/148 (52.0%), Ser in 44, Gly in 15, and never Gln. The upstream DxxG aspartate and glycine are fully retained in both paralogs (ARL13B D71 and G74 at 177/177; ARL13A D71 96.6%, G74 99.3%).

The consequence for the seed hypothesis is direct. Every experimentally demonstrated ARL13B activity, including ARL3 GEF activity, ciliary membrane residence and Shh regulation, was measured in a protein that already lacks the catalytic glutamine. Loss of the glutamine in ARL13A is a family-level property inherited from the common ARL13 ancestor, and it is fixed before the duplication that created the two paralogs.

### Eleven of thirty human Arf-family GTPases lack the glutamine, and two of them hydrolyse GTP normally

All 30 reviewed human Arf-family and Sar1-family small GTPases were retrieved from UniProt and globally aligned to ARF1. The catalytic glutamine is present in 19/30 and absent in 11/30: SAR1A (H79), SAR1B (H79), TRIM23/ARD1 (K458), ARL5C (P70), ARL9 (S73), ARL10 (S132), ARL13A (D75), ARL13B (G75), ARL15 (A86), ARL16 (alignment gap) and ARL17A (H71). The P-loop lysine, by contrast, is present in 30/30. Sar1 is the calibration case the seed hypothesis asks for: it carries His79 in place of the glutamine and still cycles through GTP hydrolysis stimulated in trans by the COPII GAP Sec23 ([PMID: 27432890](https://pubmed.ncbi.nlm.nih.gov/27432890/)). An Arf-family GTPase lacking the catalytic glutamine is therefore not thereby hydrolysis-dead, and the activity it lacks intrinsically can be supplied by a GAP. The ARL3 exchange activity is untouched by this logic in principle, because acting as a GEF for a second GTPase is a separate activity from running one's own cycle.

### ARL13A is the only family member to have lost the switch I threonine

In the same ARF1-anchored alignment, the ARF1 T48 switch I column is threonine in 29/30 proteins: ARF1/3/4/5 T48, ARF6 T44, ARFRP1 T56, SAR1A and SAR1B T56, TRIM23 T435, ARL1 T48, ARL2 T47, ARL3 T48, ARL4A T51, ARL4C T44, ARL4D T52, ARL5A/5B/5C T47, ARL6 T50, ARL8A/8B T52, ARL9 T50, ARL10 T109, ARL11 T43, ARL13B T52, ARL14 T44, ARL15 T63, ARL16 T40 and ARL17A T48. The single exception is ARL13A, Cys52. This holds clade-wide: the ARL13B column is Thr in 177/177 orthologs, while the ARL13A column is Cys in 116/146 (79.5%) with threonine absent from the top three states, and mouse Arl13a carries Glu52.

The switch I threonine hydrogen-bonds the GTP gamma-phosphate and coordinates the catalytic Mg2+, and it couples nucleotide state to the conformation of the effector-binding surface. The honest calibration is that its requirement was tested by mutagenesis in Ras, where Thr-35 substitutions reduce effector affinity through a conformational equilibrium shift ([PMID: 11320243](https://pubmed.ncbi.nlm.nih.gov/11320243/)), and never in ARL13B. The prediction is that ARL13A binds guanine nucleotide, since the P-loop, DxxG and NKxD are intact, without executing normal nucleotide-dependent switching. That is consistent with retaining GO:0005525 and removing GO:0003924.

### The ciliary targeting motif is absent clade-wide, and the apparent match in human ARL13A is a coincidence

Human ARL13B carries RVEP at R358-V359-E360-P361 (mouse Arl13b R357-V358-E359-P360, the residue mutated in the `Arl13bV358A` allele). The motif is conserved in 158/169 aligned ARL13B orthologs at R358 (93.5%), 161/169 at V359 (95.3%) and 167/169 at P361 (98.8%). In the paralog alignment, ARL13B residues 361-381 have 0/21 aligned columns in ARL13A, which ends at 290. Tested across the clade, an RVxP occurs in the C-terminal 90 residues of 150/180 ARL13B orthologs (83%) and 4/150 ARL13A orthologs (3%), Fisher exact OR 182.5, p = 5.96e-57. Among the 95 ARL13A orthologs long enough for the comparison to be fair (>= 340 aa), the count is 0/95. Median proline fraction in the C-terminal 90 residues is 0.178 for ARL13B and 0.067 for ARL13A, Mann-Whitney p = 1.7e-38.

A naive motif scan does find RVEP in human ARL13A at 161-164. It is a false positive: it aligns to ARL13B Q161-I162-E163-P164 inside the G domain, and across ARL13A orthologs R161 is conserved in only 56.2% and V162 in 44.4% (isoleucine is more common), while E163 (97.3%) and P164 (95.2%) are ancestral G-domain residues shared with ARL13B. This is the determinant whose functional requirement is most firmly established for ARL13B, through a point mutant that leaves enzymatic activity intact and removes the protein from cilia ([PMID: 42636066](https://pubmed.ncbi.nlm.nih.gov/42636066/)), and ARL13A has no counterpart to the segment that carries it.

### A fifth determinant the seed hypothesis does not list closes the last route into the cilium

Mean per-residue hydrophobic moment was computed on the Eisenberg normalized consensus scale over sliding 11-residue windows at 100 degrees per residue across the N-terminal 45 residues. Human ARL13B peaks at residues 12-22, `FKRWREPVRKV`, with mean moment 0.818 and mean hydrophobicity -0.641, placing the helix immediately before the P-loop at 28-35 and so immediately before the GTPase domain, which matches the position reported for the TULP3-binding helix ([PMID: 36652335](https://pubmed.ncbi.nlm.nih.gov/36652335/)). Human ARL13A scores 0.549 at the same window, with its own maximum of 0.625 at residues 3-13. Clade-wide, the maximum moment over the N-terminal 45 residues has median 0.809 (IQR 0.772-0.818) across 180 ARL13B orthologs and 0.609 (IQR 0.546-0.678) across 150 ARL13A orthologs, Mann-Whitney U = 23613, p = 2.91e-32.

This determinant matters more than the one the seed hypothesis treats as decisive, because it is the determinant that delivers ARL13B into the cilium and it does so irrespective of palmitoylation. Three independent ciliary-targeting determinants therefore fail together in this paralog: palmitoylation alone does not confer ciliary entry, the RVxP ciliary targeting sequence is absent clade-wide, and the amphipathic helix is degraded.

<i class="fa-solid fa-triangle-exclamation"></i> Two caveats are recorded. The peak ARL13B window contains Pro18, which is incompatible with a continuous helix through that window, so the peak position is approximate. A programmatic RCSB search returns 2 entries for ARL13B (4M9Q, 5DI3) and HTTP 204 with zero entries for ARL13A, so no experimental structure of either paralog N-terminus is available to test the prediction directly.

### Every GO annotation on ARL13A is inferred, and one names ARL13B as its source

QuickGO retrieval for UniProtKB:Q5H913 returns 8 annotation rows and no others. Five are IBA (GO_REF:0000033, assigned by GO_Central) and three are IEA. The evidence-code tally is IBA 5, IEA 3, experimental 0. ARL13B carries 176 rows including IDA 6, EXP 1, IPI 130 and TAS 9.

| GO term | Aspect | Evidence | Assigned by | With/from |
|---|---|---|---|---|
| GO:0097500 protein localization to non-motile cilium | BP | IBA | GO_Central | PTN000746458, WBGene00021349 |
| GO:1905515 non-motile cilium assembly | BP | IBA | GO_Central | MGI:1915396, PTN000746458, WBGene00021349 |
| GO:0031514 motile cilium | CC | IBA | GO_Central | MGI:1915396, PTN002918544 |
| GO:0060170 ciliary membrane | CC | IBA | GO_Central | MGI:1915396, PTN000746458, WBGene00021349 |
| GO:0097730 non-motile cilium | CC | IBA | GO_Central | MGI:1915396, PTN000746458, **Q3SXY8**, WBGene00021349 |
| GO:0097731 9+0 non-motile cilium | CC | IEA | UniProt | ARBA00026429 |
| GO:0003924 GTPase activity | MF | IEA | InterPro | IPR006689 |
| GO:0005525 GTP binding | MF | IEA | InterPro | IPR006689 |

Identifier resolution was done rather than assumed. Ensembl xrefs give mouse Arl13b = ENSMUSG00000022911 = MGI:1915396 and mouse Arl13a = ENSMUSG00000052549 = MGI:1921698, so the MGI source of the IBA transfers is Arl13b. WBGene00021349 is *C. elegans* arl-13 (mygene.info, taxid 6239, "ADP-ribosylation factor-like protein 13B"), the gene whose loss gives cilium morphology, ciliary transmembrane protein localization and IFT stability defects ([PMID: 20231383](https://pubmed.ncbi.nlm.nih.gov/20231383/)). Q3SXY8 is human ARL13B. The annotation record itself documents the paralog transfer.

One consequence an earlier pass missed: MF GO:0003924 GTPase activity is asserted on ARL13A by InterPro domain match alone. The determinant analysis argues against it specifically, through the switch I substitution that is unique in the family.

{{figure:plot_3.png|caption=GO annotation retrieval from QuickGO for both paralogs with evidence codes and assigning databases, an IMPC query for a mouse Arl13a knockout phenotype, and the first pass at gnomAD v4 predicted loss-of-function variants. The homozygote count used in this pass is the wrong statistic for an X-linked gene and was corrected in the next figure.}}

{{figure:plot_4.png|caption=Correction of the gnomAD query. ARL13A is X-linked, so loss-of-function tolerance must be measured in hemizygous males rather than homozygotes, and the MGI identifier behind the IBA transfers is resolved against Ensembl rather than assumed.}}

{{figure:plot_5.png|caption=Final annotation and population-genetics panel. Left: the evidence-code composition of the 8 ARL13A annotation rows against the 176 rows on ARL13B. Right: hemizygous ARL13A loss-of-function carriers in gnomAD v4 after excluding last-exon variants that escape nonsense-mediated decay.}}

### Forty-nine men carry a decay-competent loss-of-function allele with no gene product

ARL13A is ENSG00000174225 at chrX:100969708-100990831 on the plus strand, so males are hemizygous and one pLoF allele removes the gene product entirely. gnomAD v4 reports 1465 variants in ARL13A, of which 43 are observed predicted loss-of-function (stop gained, frameshift, splice acceptor, splice donor, start lost) with a total allele count of 332 and 160 hemizygous male carriers. Discounting variants in the last exon of the canonical 8-exon transcript ENST00000450049, which escape nonsense-mediated decay, removes 5 alleles accounting for 111 of the 160 hemizygotes, 109 of them from the single stop-gained X-100990672-C-T at allele frequency 1.9e-4. That leaves **49 hemizygous males across 19 distinct NMD-competent alleles** spread over exons 2, 3, 4, 5 and 7 plus five canonical splice-site variants, among them X-100988193-CT-C (frameshift, exon 7, 13 hemizygotes), X-100973674-A-G (splice acceptor, 6), X-100974171-CTG-C (frameshift, exon 3, 6) and X-100986896-C-T (stop gained, exon 5, 3). ARL13B, on chromosome 3, has 115 observed pLoF alleles and zero homozygotes. Population constraint agrees: ARL13A LOEUF 1.275, observed/expected LoF 0.839, pLI 0; ARL13B LOEUF 0.847.

Biallelic ARL13B loss causes Joubert syndrome. The contrast between 49 and 0 is the cleanest available argument that ARL13A performs no non-redundant ciliary function in humans. <i class="fa-solid fa-triangle-exclamation"></i> gnomAD is adult-biased and carries little phenotype information, so this excludes severe early-onset ciliopathy and does not exclude a tissue-restricted role. That limit bites here, because the expression data point to testis, and male fertility is the phenotype gnomAD would not record.

### Expression is testis-restricted and post-meiotic, and the protein-level claim fails its check

GTEx v8 across 54 tissues gives ARL13A (ENSG00000174225.14) testis 16.64 TPM, second-ranked tissue Skin_Not_Sun_Exposed_Suprapubic at 0.32 TPM, median tissue 0.13 TPM, a 125.6-fold testis-to-median ratio and a Yanai tau of 0.992. ARL13B (ENSG00000169379.15) peaks at Nerve_Tibial 13.88 TPM with median tissue 4.18, testis 7.49 and tau 0.629. HPA single-cell RNA for ARL13A is group-enriched in early spermatids (63.1 nCPM), late primary spermatocytes (38.5) and late spermatids (26.5); ARL13B peaks in rod photoreceptor cells (625.6 nCPM).

The RNA claim is therefore supported by two independent sources. The protein claim is not. The HPA JSON API returns ARL13A antibody HPA037378 with no Reliability (IH) and no Reliability (IF) field, while ARL13B antibody HPA048926 returns Reliability (IH) = Approved. An attempt to parse a per-antibody score from the HPA antibody HTML page failed, because the regex matched only the page legend, so no score is claimed anywhere in this report. HPA also lists overlapping sperm compartments (acrosome, mid piece, principal piece) for ARL13B, so cross-reactivity between two Arf-family paralogs is not excluded. A testis or spermatid expression statement is defensible. A sperm flagellum cellular component term for ARL13A is not.

The timing matters for a second reason. ARL13A sits on chromosome X, and peak mRNA in early spermatids places it among the genes that escape postmeiotic sex chromatin repression, the silent compartment established during meiosis and maintained into spermatids ([PMID: 22375025](https://pubmed.ncbi.nlm.nih.gov/22375025/)).

{{figure:plot_6.png|caption=GTEx v8 median TPM across 54 tissues for both paralogs, a source independent of the Human Protein Atlas. ARL13A transcription is confined to testis (16.64 TPM against a 0.13 TPM tissue median, tau = 0.992), while ARL13B is broadly expressed (tau = 0.629). The panel also records the HPA antibody reliability check, which returned no score for the ARL13A antibody.}}

### Where ARL13A survives, it is under purifying selection

Nei-Gojobori dN/dS with Jukes-Cantor correction, computed from Ensembl Compara codon alignments, gives for ARL13A a median of 0.315 over 21 human-ortholog pairs, range 0.098-0.431, bootstrap 95% CI of the median [0.308, 0.351], with 21/21 pairs below 0.5 and below 1. A one-sample Wilcoxon against the neutral expectation omega = 1 gives W = 0.0, p = 4.77e-07. ARL13B gives median 0.232, range 0.141-0.593, CI [0.218, 0.245], against omega = 1 W = 0.0, p = 1.35e-05. The paired contrast holds: ARL13A above ARL13B, n = 20, W = 156.0, p = 0.029, 1.39-fold.

Not one of 21 ortholog pairs approaches neutrality. This separates two processes that the lineage-specific losses had blurred together: ARL13A is repeatedly lost outright in whole clades, and where it survives it is maintained by selection. A protein under omega = 0.32 for 429 million years is doing something. The 1.39-fold elevation over ARL13B has an explanation that does not require decay, since genes escaping postmeiotic sex chromatin silencing carry higher rates of amino acid change, which Sin et al. interpret as a reproductive-fitness benefit ([PMID: 22375025](https://pubmed.ncbi.nlm.nih.gov/22375025/)). This restores no ciliary annotation. It argues that whatever ARL13A does is a testis function under real constraint, and that the function has not been identified.

{{figure:plot_7.png|caption=Test of the ARL13A reading frame against the pseudogene expectation. All 21 ortholog pairs sit below dN/dS 0.5 (median 0.315) and the one-sample Wilcoxon against omega = 1 gives p = 4.77e-07, combined with the GTEx tissue-specificity index and the HPA germ-cell stage profile that together support the postmeiotic sex chromatin escape explanation for the elevated substitution rate.}}

### The duplication is ancient and the losses are clade-patchy

The Ensembl Compara gene tree containing human ARL13A and ARL13B is rooted at Euteleostomi (TimeTree 429 Mya), with ARL13A protein-coding orthologs in *Danio rerio*, *Latimeria chalumnae* and *Xenopus tropicalis*, while the chondrichthyan *Callorhinchus milii* has ARL13B only. The duplication predates the radiation of bony vertebrates. Across a 37-species panel queried by Ensembl symbol lookup, ARL13A is annotated protein-coding in 14/37 and ARL13B in 33/37. The four ARL13B absences (meerkat, naked mole rat, Tasmanian devil, lamprey) put the annotation false-negative rate at about 11%, far below the 62% ARL13A absence rate.

The losses are patchy within clades. ARL13A is absent in all three canids sampled (dog, dingo, red fox) while present in all four felids sampled (cat, lion, leopard, tiger) and in ferret and panda. It is absent in lynx, American black bear, horse, elephant, rabbit, guinea pig, chinchilla, degu and naked mole rat, and in every marsupial, monotreme and sauropsid sampled (opossum, Tasmanian devil, koala, platypus, chicken, zebra finch, anole, saltwater crocodile). Across the full homology set, 36 species carry an ARL13B homolog with no ARL13A homolog in the gene tree. The cheetah premature termination codons, confirmed in a second reference genome and in resequenced individuals ([PMID: 39821281](https://pubmed.ncbi.nlm.nih.gov/39821281/)), are the recent end of a long-running pattern of ARL13A dispensability, and they are not an isolated data point.

### Human ARL13A is short for its own gene family, and the missing region is the one that carries the determinants

Gene biotype was resolved for all 376 Compara ortholog gene ids: 167/167 ARL13A and 209/209 ARL13B are protein_coding, with zero pseudogene or polymorphic_pseudogene calls. That result answers nothing, because Compara builds gene trees from protein-coding genes, so a genome whose ARL13A has already become a pseudogene is absent from the ortholog set rather than listed in it. The premature-stop fraction the seed hypothesis asks for needs a direct PTC scan of assembled genomes, which could not be run programmatically in this environment.

Reading-frame length is informative. ARL13A one-to-one orthologs (n = 150) have median 366 aa, IQR 258-415, range 140-550, CV 0.233; ARL13B orthologs (n = 180) have median 426 aa, IQR 407-430, range 166-571, CV 0.120. Frames shorter than 80% of their own clade median number 48/150 (32.0%) for ARL13A against 11/180 (6.1%) for ARL13B, Fisher OR 7.23, p = 7.95e-10, with a Levene test of equal length variance giving W = 67.5, p = 4.86e-15. The shortening is concentrated in primates: ARL13A primates n = 21, median 256 aa (IQR 256-282), against non-primates n = 129, median 375 aa (IQR 315-434), Mann-Whitney U = 504, p = 2.06e-06.

Aligning human Q5H913 (290 aa) to mouse Q9D416 (372 aa) gives 63.8% identity over the aligned human length, with the 82 mouse residues that have no human counterpart falling in four blocks after human residues 191 (+7), 227 (+21), 234 (+6) and 288 (+48). No gap lies within residues 1-190. The G domain is untouched, and the region human ARL13A has lost relative to its own mouse ortholog is the region that in ARL13B holds the coiled coil, the proline-rich extension and the RVxP motif. This places the determinant absences in the human protein specifically.

{{figure:plot_11.png|caption=Ortholog length analysis. All 82 residues absent from human ARL13A relative to mouse Arl13a lie at position 191 or later in the C-terminal third, in four gap blocks, while the G domain at 1-190 is complete. This places the determinant absences in the human protein specifically and not only clade-wide.}}

## Mechanistic model

The immediate molecular question is what Q5H913 does at the level of nucleotide binding, membrane attachment and compartment entry. Everything downstream of that, ciliogenesis, Shh transduction, receptor targeting and the Joubert syndrome phenotype, is ARL13B biology inherited by phylogenetic transfer.

```dot
digraph model {
  rankdir=LR;
  "ARL13 ancestor\n429 Mya" -> "ARL13B\nciliary GTPase";
  "ARL13 ancestor\n429 Mya" -> "ARL13A\nQ5H913";

  "ARL13B\nciliary GTPase" -> "TULP3 helix\nmoment 0.818";
  "ARL13B\nciliary GTPase" -> "RVxP CTS\nR358-P361";
  "ARL13B\nciliary GTPase" -> "C8 + C9\ndual palmitoyl";
  "TULP3 helix\nmoment 0.818" -> "Ciliary entry";
  "RVxP CTS\nR358-P361" -> "Ciliary entry";
  "C8 + C9\ndual palmitoyl" -> "Ciliary entry";
  "Ciliary entry" -> "ARL3 GEF\nR79 + C-helix" -> "Lipidated cargo\nrelease in cilium";

  "ARL13A\nQ5H913" -> "Helix degraded\nmoment 0.549";
  "ARL13A\nQ5H913" -> "RVxP absent\n0 of 95 long orthologs";
  "ARL13A\nQ5H913" -> "C8 only\nC9 lost in 49 percent";
  "ARL13A\nQ5H913" -> "switch I Cys52\n1 of 30 in family";
  "ARL13A\nQ5H913" -> "P-loop, DxxG, NKxD\nintact";

  "Helix degraded\nmoment 0.549" -> "No ciliary entry";
  "RVxP absent\n0 of 95 long orthologs" -> "No ciliary entry";
  "C8 only\nC9 lost in 49 percent" -> "Membrane anchor\nplausible";
  "Membrane anchor\nplausible" -> "No ciliary entry" [style=dashed];
  "switch I Cys52\n1 of 30 in family" -> "GTP bound,\nswitching uncoupled";
  "P-loop, DxxG, NKxD\nintact" -> "GTP bound,\nswitching uncoupled";
  "GTP bound,\nswitching uncoupled" -> "GO:0005525\nretained";
  "GTP bound,\nswitching uncoupled" -> "GO:0003924\nremovable";
  "No ciliary entry" -> "Ciliary GO terms\nwithdrawn";

  "ARL13A\nQ5H913" -> "Testis-restricted\ntau 0.992, spermatids";
  "Testis-restricted\ntau 0.992, spermatids" -> "Unidentified\nmale germ-line function" [style=dashed];
  "dN/dS 0.315\n21 of 21 pairs" -> "Unidentified\nmale germ-line function" [style=dashed];
}
```

The model says three things. ARL13A binds GTP and probably attaches to membranes through a single palmitate. It does not enter cilia, because the two determinants with experimental support for ciliary entry in ARL13B (the RVxP motif and the TULP3-binding helix) are absent or degraded in ARL13A, and the mono-palmitoyl anchor cannot substitute, since TULP3-dependent transport operates irrespective of palmitoylation. Whatever ARL13A does is under purifying selection in the species that keep it, is transcribed only in post-meiotic male germ cells, and has not been identified.

## Mechanistic scope

Direct gene-product activity tested here: guanine nucleotide binding (supported by intact P-loop, DxxG and NKxD), intrinsic GTP hydrolysis (argued against by the unique switch I substitution, with the glutamine loss uninformative), N-terminal S-palmitoylation (partly supported, C8 conserved), ciliary targeting (argued against on three independent determinants) and ARL3 nucleotide exchange (not excludable on R79 alone, with the supporting C-terminal helix architecture incomplete in the human protein).

Downstream phenotypes that belong to ARL13B and not to ARL13A: non-motile cilium assembly, protein localization to the cilium, the Shh response, photoreceptor outer segment formation and Joubert syndrome. Each appears in the ARL13A record only through IBA or IEA transfer.

Effects inferred only from loss of function: the cheetah premature termination codon association with azoospermia, and the absence of a reported human phenotype in 49 hemizygous pLoF carriers. Both are population-level observations, and neither places a molecular activity in the protein.

## Evidence matrix

| Citation | Evidence type | Stance | Claim tested | Finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 42636066](https://pubmed.ncbi.nlm.nih.gov/42636066/) | Mutant phenotype, direct assay | Supports | Is the RVxP valine required for ARL13B ciliary localization? | "Arl13bV358A encodes for enzymatically normal ARL13B that is undetectable in cilia" | Mouse kidney | High. Separates localization from enzymatic activity, which is the calibration the seed hypothesis asks for |
| [PMID: 42636066](https://pubmed.ncbi.nlm.nih.gov/42636066/) | Mutant phenotype | Qualifies | Which residue carries ARL3 GEF activity? | "Arl13bR79Q encodes for cilia-localized ARL13B lacking a residue critical for its ARL3 GEF activity" | Mouse kidney | High. R79 is retained in ARL13A (83.8% of orthologs), so GEF activity cannot be excluded on this residue |
| [PMID: 36652335](https://pubmed.ncbi.nlm.nih.gov/36652335/) | Direct assay, interaction | Supports | Does ARL13B reach cilia through a TULP3-bound amphipathic helix? | "An N-terminal amphipathic helix, preceding the GTPase domain of ARL13B, couples with the TULP3 tubby domain for ciliary trafficking, irrespective of palmitoylation" | Mammalian cells | High for ARL13B. The ARL13A comparison is computational |
| [PMID: 36652335](https://pubmed.ncbi.nlm.nih.gov/36652335/) | Direct assay | Supports | Is TULP3 required for ARL13B ciliary transport? | "we show that TULP3 is required for ciliary transport of the Joubert syndrome-linked palmitoylated GTPase ARL13B through a CLS" | Mammalian cells | High. Makes the helix a transport determinant whose loss is consequential |
| [PMID: 28848045](https://pubmed.ncbi.nlm.nih.gov/28848045/) | Mutant phenotype, in vivo | Supports calibration | Was the palmitoylation determinant experimentally tested? | "we found that ARL13b palmitoylation occurs in vivo in mouse kidneys and that it is required for trafficking to and function within cilia" | Mouse kidney | High. Establishes that this determinant is tested, so partial retention in ARL13A is interpretable |
| [PMID: 26551564](https://pubmed.ncbi.nlm.nih.gov/26551564/) | Direct assay, structural | Qualifies | What is ARL13B's demonstrated catalytic activity? | "the ciliary G-protein Arl13B mutated in Joubert syndrome is the GEF for Arl3 ... mediated by the G-domain plus an additional C-terminal helix" | In vitro, conserved across evolution | High. A trans activity that does not need ARL13B's own hydrolysis, consistent with ARL13B lacking the catalytic glutamine |
| [PMID: 27432890](https://pubmed.ncbi.nlm.nih.gov/27432890/) | Direct assay | Refutes the glutamine argument | Is an Arf-family GTPase lacking the catalytic glutamine hydrolysis-dead? | "GTP hydrolysis by Sar1, stimulated by the COPII-vesicle-localized GTPase-activating protein (GAP) Sec23, in turn causes Sar1 to dissociate from the membrane" | COPII, in vivo | High. Sar1 carries His79 at the ARF1 Q71 column and still hydrolyses GTP |
| [PMID: 11320243](https://pubmed.ncbi.nlm.nih.gov/11320243/) | Direct assay, mutagenesis | Supports | Is the switch I threonine required? | "mutants of Thr-35, an invariant residue necessary for the switch function" | Ras, in vitro | Medium for ARL13A. Tested in Ras, never in ARL13B, so the inference transfers by conserved mechanism |
| [PMID: 11320243](https://pubmed.ncbi.nlm.nih.gov/11320243/) | Direct assay | Supports | What does losing Thr-35 do? | "reduced affinity to Ras effector proteins without Thr-35 being involved in any interaction" | Ras, in vitro | Medium. Predicts ARL13A Cys52 uncouples nucleotide state from effector binding while leaving binding intact |
| [PMID: 30009987](https://pubmed.ncbi.nlm.nih.gov/30009987/) | Mutant phenotype, localization | Competing with the inherited annotations | Do the paralogs share function in vivo? | "arl13a and arl13b have evolved different roles and ... arl13a does not function in the zebrafish retina" | Zebrafish embryo and retina | Medium. The localization part uses overexpressed tagged protein, which is why no ciliary CC term is drawn from it |
| [PMID: 39821281](https://pubmed.ncbi.nlm.nih.gov/39821281/) | Structural/evolutionary, population genomics | Supports dispensability | Is ARL13A pseudogenised in cheetah? | Premature termination codons in ARL13A found in resequenced individuals and in a more recent reference genome; the affected genes are linked with sterility including azoospermia | *Acinonyx jubatus* | Medium. One species; this analysis places it in a 23/37 pattern of loss |
| [PMID: 22375025](https://pubmed.ncbi.nlm.nih.gov/22375025/) | Structural/evolutionary, expression | Qualifies | Why is ARL13A dN/dS elevated over ARL13B? | "Escape genes exhibit higher rates of amino acid changes compared with non-escape genes" | Human spermatids | Medium. Explains the 1.39-fold elevation without invoking decay |
| [PMID: 22375025](https://pubmed.ncbi.nlm.nih.gov/22375025/) | Expression | Supports | Are X-linked genes silenced in spermatids by default? | "sex chromosome inactivation established during meiosis is maintained into spermatids with the silent compartment postmeiotic sex chromatin (PMSC)" | Human testis | Medium. Identifies ARL13A as an escape gene given its early-spermatid peak |
| [PMID: 20231383](https://pubmed.ncbi.nlm.nih.gov/20231383/) | Mutant phenotype, localization | Orientation for ARL13B | What does ARL13B do at ciliary membranes? | ARL-13 associates with ciliary membranes via palmitoylation motifs; loss gives cilium morphology, ciliary transmembrane protein localization and IFT stability defects | *C. elegans*, mammalian cells | High for ARL13B. WBGene00021349 is one of the IBA sources transferred onto ARL13A |
| QuickGO, UniProtKB:Q5H913 | Database record | Supports the seed premise | What evidence do ARL13A's annotations carry? | 8 rows, 5 IBA, 3 IEA, 0 experimental; GO:0097730 cites Q3SXY8 (human ARL13B) in with/from | Human | High. Retrieved programmatically; `provenance/quickgo_ARL13A.csv` |
| gnomAD v4, ENSG00000174225 | Population genetics | Supports dispensability | Is complete ARL13A loss compatible with adult life? | 49 hemizygous males across 19 NMD-competent pLoF alleles; LOEUF 1.275; ARL13B 0 homozygotes, LOEUF 0.847 | Human population | High for the counts. Adult-biased cohort with little phenotype data, so male fertility is not assessed |
| GTEx v8 | Dataset | Qualifies | Is ARL13A testis-restricted? | Testis 16.64 TPM against a 0.13 TPM tissue median, tau 0.992; ARL13B tau 0.629 | 54 human tissues | High. Bulk RNA; does not address protein |
| Human Protein Atlas | Database record | Qualifies, downgraded | Does ARL13A protein sit in the sperm flagellum? | Antibody HPA037378 returned with no reliability score; overlapping sperm compartments listed for ARL13B | Human testis immunofluorescence | Low. Single antibody, paralog cross-reactivity not excluded |
| Ensembl Compara, 376 ortholog gene ids | Computational | Qualifies | Does ARL13A show pseudogenisation across vertebrates? | 167/167 and 209/209 protein_coding, 0 pseudogene calls; 48/150 ARL13A frames under 80% of clade median against 11/180 (Fisher p = 7.95e-10) | 37-species panel plus the full homology set | Medium. Biotype is uninformative by ascertainment; the length result is direct |
| RCSB search API | Database record | Qualifies | Is there an experimental structure to test the helix prediction? | ARL13B 2 entries (4M9Q, 5DI3); ARL13A HTTP 204, zero entries | Structure databases | High for the absence. Removes any structural test of ARL13A |

## GO curation implications

All items below are leads requiring curator verification.

| GO term | Aspect | Current evidence | Proposed action | Reason |
|---|---|---|---|---|
| GO:0097500 protein localization to non-motile cilium | BP | IBA | <i class="fa-solid fa-circle-xmark"></i> Remove | Transferred from ARL13B-type proteins; three ciliary targeting determinants fail in ARL13A |
| GO:1905515 non-motile cilium assembly | BP | IBA | <i class="fa-solid fa-circle-xmark"></i> Remove | Same transfer; 49 hemizygous human pLoF carriers with no reported ciliopathy |
| GO:0031514 motile cilium | CC | IBA | <i class="fa-solid fa-circle-xmark"></i> Remove | No ciliary targeting determinant retained; the sperm flagellum localization rests on one unscored antibody |
| GO:0060170 ciliary membrane | CC | IBA | <i class="fa-solid fa-circle-xmark"></i> Remove | RVxP absent in 0/95 long orthologs; TULP3 helix degraded clade-wide |
| GO:0097730 non-motile cilium | CC | IBA | <i class="fa-solid fa-circle-xmark"></i> Remove | With/from names human ARL13B (Q3SXY8), which documents the paralog transfer inside the record |
| GO:0097731 9+0 non-motile cilium | CC | IEA | <i class="fa-solid fa-circle-xmark"></i> Remove | Automatic keyword transfer with the same basis |
| GO:0003924 GTPase activity | MF | IEA (InterPro IPR006689) | <i class="fa-solid fa-circle-xmark"></i> Remove | Unique loss of the switch I threonine among 30 human family members; a domain match is the sole basis |
| GO:0005525 GTP binding | MF | IEA (InterPro IPR006689) | <i class="fa-solid fa-circle-check"></i> Retain | P-loop (G28, K34, T35), DxxG (D71, G74) and NKxD (N130, D133) intact and conserved above 85% across orthologs |

No new MF or BP term is proposed. The analysis cannot place any activity beyond guanine nucleotide binding in this paralog specifically, and proposing one would convert a conserved fold into a conserved function. A curator may consider a free-text comment recording testis-enriched, post-meiotic expression, which GTEx and HPA single-cell RNA support, without a cellular component term for the sperm flagellum.

## Conflicts and alternatives

The strongest conflict with the seed hypothesis is internal to it. The seed leads with the catalytic glutamine as the determinant that might decide the question, and the glutamine turns out to be absent from ARL13B as well, and from 10 other human Arf-family GTPases including two that hydrolyse GTP normally. Any argument built on it fails in both directions.

A second conflict concerns retained determinants. ARL13A keeps R79, the residue whose mutation produces a GEF-dead ARL13B, at 83.8% ortholog conservation. On that residue alone, ARL3 exchange activity cannot be excluded. The counterargument is architectural: the demonstrated GEF activity needs the G domain plus an additional C-terminal helix, and the C-terminal region is the part human ARL13A has lost relative to its own mouse ortholog. This is the single most testable open possibility in the report.

Paralog confusion appears twice. It appears in the GO record, where GO:0097730 on ARL13A cites Q3SXY8, human ARL13B. It appears again in the Human Protein Atlas, where ARL13A and ARL13B are assigned overlapping sperm compartments and the ARL13A assignment rests on one antibody with no reliability score returned by the API.

The zebrafish observation in the seed context is an alternative interpretation that this analysis does not adopt. Overexpressed tagged Arl13a localizing to a subset of cilia is not evidence of a ciliary function, and the same study reports that arl13a does not function in the zebrafish retina and that the paralogs have evolved different roles.

A database carry-over worth flagging: UniProt Q5H913 displays a 290 aa isoform cross-referenced to ENST00000450457, which Ensembl annotates with biotype nonsense_mediated_decay, while the Ensembl canonical and MANE transcript ENST00000450049 encodes 256 aa. All determinant positions examined (C8, C9, G28, K34, T35, C52, D71, G74, D75, R79, N130, D133) are identical in the 256, 250 and 290 aa forms, so no determinant call depends on which sequence a curator reads.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> No biochemistry exists for Q5H913. Every molecular statement in this report is a sequence-based or population-genetic inference, including the one term proposed for retention. The switch I argument for removing GO:0003924 rests on mutagenesis done in Ras, not in this family. The hydrophobic-moment comparison is a prediction with no structural support, since RCSB holds zero ARL13A entries, and the peak ARL13B window contains a proline incompatible with a continuous helix. gnomAD excludes severe early-onset ciliopathy in 49 hemizygous men and does not address male fertility, the phenotype the expression data predict. Ensembl symbol lookup can miss a gene that exists, so the 14/37 ARL13A presence rate is bounded by an estimated 11% annotation false-negative rate measured from the four ARL13B absences.

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| Does ARL13A bind GTP at all? | Sequence motifs only. No biochemistry exists for Q5H913 | GO:0005525 is the one term this report proposes to retain, and it rests entirely on motif conservation | A nucleotide binding assay on recombinant human ARL13A, with and without Mg2+ |
| Does ARL13A have ARL3 GEF activity? | R79 retained at 83.8%; the C-terminal helix region is absent from the human protein | The only ARL13B activity this analysis cannot exclude | In vitro mant-GTP exchange assay with purified ARL3 and recombinant ARL13A |
| What fraction of vertebrate genomes carry an ARL13A premature stop or frameshift? | Ensembl biotype gave 0 pseudogene calls across 376 gene ids, uninformative because Compara starts from protein-coding genes. Reading-frame length gave 48/150 frames under 80% of clade median | The seed hypothesis asks for this fraction directly, and it decides whether the cheetah PTC marks active decay | A direct PTC and frameshift scan of whole-genome assemblies against the ARL13A exon structure, which could not be run programmatically here |
| Is ARL13A protein present in human sperm? | HPA only, one antibody, no reliability score; GTEx and HPA single-cell confirm the RNA | Decides whether any CC term is assignable, and whether the male germ-line alternative has protein-level support | Mass spectrometry of fractionated human sperm, or a second validated antibody with a knockout control |
| Do the 49 hemizygous pLoF men have a fertility phenotype? | gnomAD allele and hemizygote counts; no phenotype data | gnomAD cannot record the one phenotype the expression data predict | Linkage of pLoF carriers to fertility records in a biobank cohort |
| Does ARL13A C52 bind nucleotide without switching? | Family census and the Ras Thr-35 literature | Decides whether GO:0003924 removal is measured or only predicted | Nucleotide-dependent effector pulldown with a C52T revertant as the control |
| Is the N-terminal helix prediction right? | Eisenberg hydrophobic moment across 330 orthologs; RCSB returned zero ARL13A structures | The helix is one of the three failing determinants | A TULP3 tubby-domain binding assay with the ARL13A N-terminal peptide against the ARL13B peptide |

## Discriminating tests and proposed follow-up

<i class="fa-solid fa-flask"></i> The single most efficient experiment is an in vitro ARL3 nucleotide exchange assay with recombinant human ARL13A. It tests the one determinant this analysis cannot settle, it targets the activity whose loss would close the question completely, and a positive result would overturn the recommendation to remove every MF term except GTP binding.

<i class="fa-solid fa-vial"></i> A TULP3 tubby-domain pulldown comparing the ARL13A and ARL13B N-terminal 45-residue peptides converts the hydrophobic-moment prediction into a measurement. A negative result for ARL13A would make the ciliary removal recommendation experimental rather than computational.

<i class="fa-solid fa-microscope"></i> Expressing ARL13A tagged at the C terminus in a ciliated human cell line alongside ARL13B, scored by ciliary enrichment ratio, tests the combined targeting prediction. The design must avoid the artifact the seed hypothesis warns about, since overexpression alone produces partial ciliary signal, so the readout needs a dose-matched ARL13B control and quantification rather than representative images.

<i class="fa-solid fa-dna"></i> A direct PTC and frameshift scan of vertebrate whole-genome assemblies against the ARL13A exon structure supplies the fraction the seed hypothesis asks for and settles whether the cheetah alleles sit in a clade of ongoing decay.

<i class="fa-solid fa-heart-pulse"></i> Biobank linkage of the 19 NMD-competent pLoF alleles to male fertility records tests the alternative hypothesis directly in humans, in the one phenotype domain gnomAD does not cover.

## Curation leads

All items are leads requiring curator verification.

**Candidate action change.** Remove the six ciliary terms (GO:0097500, GO:1905515, GO:0031514, GO:0060170, GO:0097730, GO:0097731) and MF GO:0003924, retain MF GO:0005525. Record in the review that the IBA transfers originate from mouse Arl13b (MGI:1915396), *C. elegans* arl-13 (WBGene00021349) and human ARL13B (Q3SXY8), and that GO:0097730 names the human paralog in its with/from field.

**Candidate references with exact snippets to verify.**

- [PMID: 42636066](https://pubmed.ncbi.nlm.nih.gov/42636066/): "Arl13bV358A encodes for enzymatically normal ARL13B that is undetectable in cilia" and "Arl13bR79Q encodes for cilia-localized ARL13B lacking a residue critical for its ARL3 GEF activity".
- [PMID: 36652335](https://pubmed.ncbi.nlm.nih.gov/36652335/): "An N-terminal amphipathic helix, preceding the GTPase domain of ARL13B, couples with the TULP3 tubby domain for ciliary trafficking, irrespective of palmitoylation".
- [PMID: 28848045](https://pubmed.ncbi.nlm.nih.gov/28848045/): "we found that ARL13b palmitoylation occurs in vivo in mouse kidneys and that it is required for trafficking to and function within cilia".
- [PMID: 26551564](https://pubmed.ncbi.nlm.nih.gov/26551564/): "The GEF activity of Arl13B is mediated by the G-domain plus an additional C-terminal helix".
- [PMID: 27432890](https://pubmed.ncbi.nlm.nih.gov/27432890/): "GTP hydrolysis by Sar1, stimulated by the COPII-vesicle-localized GTPase-activating protein (GAP) Sec23, in turn causes Sar1 to dissociate from the membrane".
- [PMID: 30009987](https://pubmed.ncbi.nlm.nih.gov/30009987/): "These results indicate that arl13a and arl13b have evolved different roles and that arl13a does not function in the zebrafish retina".
- [PMID: 11320243](https://pubmed.ncbi.nlm.nih.gov/11320243/): "mutants of Thr-35, an invariant residue necessary for the switch function".
- [PMID: 22375025](https://pubmed.ncbi.nlm.nih.gov/22375025/): "Escape genes exhibit higher rates of amino acid changes compared with non-escape genes".
- [PMID: 39821281](https://pubmed.ncbi.nlm.nih.gov/39821281/): "we find 22 of these PTCs in at least one resequenced individual, four of which (DEFB116, ARL13A, CFAP119, and NT5DC4) are also found in a more recent reference genome".

**Suggested questions for the curator.** Should the GO_Central IBA set for this PANTHER family be revisited, given that ARL13A sits in a separate subfamily and that one transfer cites the human paralog directly? Does the review want to record the UniProt displayed isoform sitting on an Ensembl nonsense_mediated_decay transcript, which changes no determinant call?

**Suggested experiments.** The ARL3 exchange assay and the TULP3 peptide pulldown, in that order.

## Evidence base and methods

Sequence work used UniProt REST FASTA retrieval and a pure-numpy Needleman-Wunsch global aligner with BLOSUM62 and affine gaps (open -11, extend -1), because Biopython is absent from the executor. Determinant positions were mapped from ARF1 (P84077) or ARL13B (Q3SXY8) into ARL13A (Q5H913) through that alignment, and every named ARL13A residue was read back from the UniProt sequence. Ortholog sequences came from Ensembl REST `/homology/symbol/human/{sym}` restricted to `ortholog_one2one`. dN/dS used Nei-Gojobori (1986) counting with Jukes-Cantor correction over Compara codon alignments, implemented from scratch, tested against omega = 1 by one-sample Wilcoxon with a 20000-draw bootstrap CI on the median. Hydrophobic moment used the Eisenberg normalized consensus scale over sliding 11-residue windows at 100 degrees per residue. Gene biotype came from batched Ensembl POST `/lookup/id`; length statistics used one-to-one ortholog protein sequences with clade medians from the Compara taxonomy. GO annotations came from QuickGO REST, variant counts from gnomAD v4, expression from the GTEx v2 API (`datasetId=gtex_v8`) and the HPA `search_download.php` JSON endpoint, and structure availability from the RCSB search API.

Resources that could not be accessed programmatically are stated as such, and nothing is claimed from them: the HPA per-antibody reliability score could not be parsed from the antibody HTML page, the gnomAD LOFTEE GraphQL fields returned an error so exon position was taken from Ensembl instead, IMPC returned no informative phenotype for either gene, and a genome-wide PTC scan was not runnable here.

Artifacts in `provenance/`: `plot_1.png`, `plot_2.png`, `plot_3.png`, `plot_4.png`, `plot_5.png`, `plot_6.png`, `plot_7.png`, `plot_11.png`, `arl13a_determinant_analysis.py`, `arf_family_census_and_helix.py`, `gtex_hpa_and_selection_test.py`, `determinant_conservation.csv`, `dnds_ng86.csv`, `arl13a_gene_status.csv`, `ensembl_orthologs_full.csv`, `arf_family_gmotif_census.csv`, `nterm_amphipathic_moment.csv`, `quickgo_ARL13A.csv`, `quickgo_ARL13B.csv`, `gnomad_plof_exonaware.csv`, `gnomad_plof_hemizygous.csv`, `impc_phenotypes.csv`, `gtex_median_tpm.csv`, `hpa_ARL13A.json`, `hpa_ARL13B.json`, `ortholog_biotypes.csv`, `arl13a_length_by_clade.csv`, `human_vs_mouse_arl13a_gaps.csv`.

**Two corrections made during the analysis, recorded for transparency.** First, in the ortholog-length work I generated three figures in succession whose titles their own computed output contradicted: one asserted that surviving ARL13A frames are uniformly full length, when 48/150 are not, and two mis-stated where the human-mouse deficit sits. The figures were regenerated against the numbers and the superseded files deleted rather than left in `provenance/`, so only `plot_11.png` states that result and it states it as the output shows it. Second, an early mouse Arl13a lookup used accession Q8BGS4, which is HTR1A. The correct accession is Q9D416, and every mouse residue reported here (C8, W9, E52, the 372 aa length and the 82-residue gap set) comes from Q9D416.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist arf family gmotif census](openscientist_artifacts/provenance_arf_family_gmotif_census.csv)
- [OpenScientist arl13a gene status](openscientist_artifacts/provenance_arl13a_gene_status.csv)
- [OpenScientist arl13a length by clade](openscientist_artifacts/provenance_arl13a_length_by_clade.csv)
- [OpenScientist biotypes](openscientist_artifacts/provenance_biotypes.json)
- [OpenScientist determinant conservation](openscientist_artifacts/provenance_determinant_conservation.csv)
- [OpenScientist dnds ng86](openscientist_artifacts/provenance_dnds_ng86.csv)
- [OpenScientist ensembl orthologs full](openscientist_artifacts/provenance_ensembl_orthologs_full.csv)
- [OpenScientist gnomad plof exonaware](openscientist_artifacts/provenance_gnomad_plof_exonaware.csv)
- [OpenScientist gnomad plof hemizygous](openscientist_artifacts/provenance_gnomad_plof_hemizygous.csv)
- [OpenScientist gnomad plof loftee](openscientist_artifacts/provenance_gnomad_plof_loftee.csv)
- [OpenScientist gnomad plof variants](openscientist_artifacts/provenance_gnomad_plof_variants.csv)
- [OpenScientist gtex median tpm](openscientist_artifacts/provenance_gtex_median_tpm.csv)
- [OpenScientist hpa ARL13A](openscientist_artifacts/provenance_hpa_ARL13A.json)
- [OpenScientist hpa ARL13B](openscientist_artifacts/provenance_hpa_ARL13B.json)
- [OpenScientist human vs mouse arl13a gaps](openscientist_artifacts/provenance_human_vs_mouse_arl13a_gaps.csv)
- [OpenScientist nterm amphipathic moment](openscientist_artifacts/provenance_nterm_amphipathic_moment.csv)
- [OpenScientist ortholog biotypes](openscientist_artifacts/provenance_ortholog_biotypes.csv)
- [OpenScientist ortholog ids](openscientist_artifacts/provenance_ortholog_ids.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 11](openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist quickgo ARL13A](openscientist_artifacts/provenance_quickgo_ARL13A.csv)
- [OpenScientist quickgo ARL13B](openscientist_artifacts/provenance_quickgo_ARL13B.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.9.1.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.