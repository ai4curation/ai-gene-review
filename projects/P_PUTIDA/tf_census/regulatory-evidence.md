# Experimental regulatory evidence

Each reviewed regulator can have a `GENE-regulatory-evidence.yaml` companion to its
gene-review YAML. These records preserve supported regulator–target relationships
without turning expression-module membership into direct regulation or creating
a gene-specific GO term. This pilot format is defined by the LinkML schema
[regulatory-evidence.schema.yaml](regulatory-evidence.schema.yaml).

The first four reviews and their results are tracked in the
[carbon-utilization batch](../batches/tf_carbon_utilization_01.md).

## Interpretation

- `regulator` identifies the KT2440 reference accession, locus and taxon.
- `target.type` distinguishes promoter, gene, operon, mRNA and ncRNA assertions. For a promoter,
  optional `locus` anchors the associated gene; it does not encode binding-site coordinates.
  Leave the locus absent when only the published promoter name is securely resolved.
- `regulatory_level` distinguishes transcription, translation and RNA stability.
  Use `gene_expression` with a `gene` or `operon` target when an expression reporter establishes
  an effect but cannot resolve transcriptional versus post-transcriptional control.
  This is independent of `directness`: unresolved binding does not by itself qualify
  the regulatory level. Do not describe such an assay as promoter activation.
  An `operon` target requires evidence for the measured transcriptional unit;
  a single gene's reporter does not establish the response of every operon member.
  Older records without this field retain their transcription meaning. RNA targets
  require an explicit level: translation acts on mRNA, and RNA stability acts on
  mRNA or ncRNA. A sigma-factor promoter assertion is transcriptional; an Hfq RNA
  assertion is not a DNA-binding claim.
- `effect` records activation, repression or unknown sign under the stated condition.
  `stabilizes` and `destabilizes` record increased and decreased RNA lifetime,
  respectively, and are restricted to the `rna_stability` level.
- `directness: direct` requires binding evidence and a functional regulatory effect
  supporting that target at the stated level (DNA binding for transcription, RNA
  binding for post-transcriptional effects). Binding alone or differential expression alone is insufficient.
  `unresolved` preserves supported regulation without claiming physical directness;
  `indirect` requires an argument for an intervening mechanism.
- `experimental_strain` retains native strain, derivative and heterologous-host context.
  The reference accession alone does not imply that every experiment was in KT2440.
- `evidence` records primary publication, assay and short exact support. Its reference
  must also be declared in the gene review, and its quotation must match the cached
  source through the shared reference validator. A `source_url` records access provenance;
  it does not waive a missing quotation. When only an abstract is cached, quote that
  abstract and record inaccessible figure/full-text details in the notes.
- If the primary full text is independently accessible while its protected cache
  remains abstract-only, a verified short primary quotation may be preserved in a
  declared local source-analysis file. Set `reference_id` to that file,
  `primary_reference_id` to the paper's PMID/DOI, and `source_url` to the primary
  text. Both references must be declared in the gene review. LinkML requires the
  primary pointer and URL even for standalone evidence snippets; the semantic
  validator checks declarations and the exact local quotation. This does not
  license citing provider synthesis as experimental evidence or certify that a
  local excerpt reproduces the primary paper: manual source checking remains
  necessary. These are two locations for one paper, not independent evidence.
- `pathway_context` records how transcriptional control regulates a pathway. An optional
  GO `process` identifies the process being regulated, **not an involved_in annotation**
  on the regulator. A name and mechanism suffice when a suitable term is unestablished.

One promoter assay does not establish separate direct contacts with every downstream
operon gene. Missing relationships are not negative assertions, and these sidecars
are evidence-supported subsets rather than complete regulons. Multiple rows citing
one paper do not become independent studies. Effector binding and growth-condition
responses remain distinguished in the gene review and evidence notes.

## Validation and maintenance

From the repository root:

These project validation commands require the `dev` dependency group (`uv sync --group dev`).
The schema deliberately restricts regulator identity to KT2440 for this pilot;
reuse in another organism requires an explicit schema generalization.

```bash
uv run linkml-validate \
  -s projects/P_PUTIDA/tf_census/regulatory-evidence.schema.yaml \
  -C RegulatoryEvidence genes/PSEPK/BenR/BenR-regulatory-evidence.yaml
uv run python projects/P_PUTIDA/validate_regulatory_evidence.py \
  genes/PSEPK/{BenR,hexR,ptxS,cbrB}/*-regulatory-evidence.yaml
uv run pytest -q tests/test_putida_regulatory_evidence.py
```

For a standalone snippet, select its class rather than the complete record:

```bash
uv run linkml-validate \
  -s projects/P_PUTIDA/tf_census/regulatory-evidence.schema.yaml \
  -C RegulatoryRelationship relationship.yaml
```

Other snippet classes are `RegulatorIdentity`, `RegulatoryTarget`,
`RegulatoryEvidenceItem`, `PathwayContext`, and `RegulatoryProcessTerm`.
LinkML validation checks each snippet's structure; the project validator below
also needs a complete record and its adjacent gene review to check cross-file links.

The project validator uses LinkML for structure and checks unique assertion IDs, accession/locus/taxon joins,
known target loci, declared references and PMID cache presence. It does not certify
experimental interpretation, which still requires manual source inspection. It also
checks every quotation with the shared reference validator, failing on missing,
unmatched or unchecked sources without baseline exemptions. `just validate PSEPK GENE`
runs the sidecar validator when the companion file exists. `just validate-quotes`
includes this file kind in its default scope, so the existing whole-repository CI
quote gate checks it even when only a source file changes. Add a gene history record
for changes to either artifact. No automatic conversion to GO
annotation extensions or GO-CAM edges is performed.
