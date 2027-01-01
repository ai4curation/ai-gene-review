# E. coli iModulons from PRECISE-1K

Use this adapter to see which *E. coli* iModulons a gene belongs to, which modules name its
product as regulator, and in which samples those modules are most active. It reads
PRECISE-1K ([Lamoureux et al. 2023](https://doi.org/10.1093/nar/gkad750), PMID:37713610;
1,035 RNA-seq samples, 201 iModulons) from a pinned copy of the iModulonDB dashboard export.

## Quick start

```bash
export IMODULONDB_CACHE_DIR=~/.cache/aigr-imodulondb   # optional; share one cache across checkouts
just fetch-imodulondb ECOLI                              # once: ~25 MB, every file checksummed
just compare-imodulondb ECOLI yrhB --offline --top-activities 5 --output-dir /tmp/aigr-imodulondb
```

The report is written to
`/tmp/aigr-imodulondb/genes/ECOLI/yrhB/yrhB-imodulondb-comparison.md`, with a JSON
companion beside it. Keep `--output-dir` outside the repository unless you mean to commit
the report.

The organism can be given as `ECOLI`, `e_coli`, `precise1k` or `NCBITaxon:511145`. The gene
can be a UniProt accession (`P46857`), a b-number (`b3446`) or a gene name or synonym
(`yrhB`, `ntrC`). An ambiguous name fails and asks for an accession or b-number.

## What the report contains

- **Identity.** The accession, the b-numbers it was matched on, and the gene review read for
  context. Accessions come from the UniProt file beside each review under `genes/ECOLI/`
  (its `OrderedLocusNames` are the b-numbers). A gene with no review is reported under its
  b-number, using the gene name from the source table.
- **Regulator assignments.** Modules whose regulator expression names the gene's product,
  matched on gene names and UniProt synonyms (so `glnG` and `ntrC` both find the NtrC
  modules). The report shows which regulator name matched. The full member list, threshold and the authors' reference-regulon statistics
  are shown for each.
- **Memberships.** Each module the gene belongs to, with its weight and the module's
  published threshold, kept separate from the regulator assignments.
- **Activities** (with `--top-activities N`). For each module the gene belongs to, the N
  samples with the highest and the N with the lowest activity, joined to the sample table
  columns listed under `sample_fields` in the configuration (study, condition, strain,
  carbon and nitrogen source, supplement and others).
- **Evidence basis.** For every module, `assay_recorded` if a curated assay record exists
  (below), otherwise `expression_association_only`.

For example, YrhB (P46857, b3446) belongs to *Nitrogen* (module 88; weight 0.171, threshold
0.061) and *NtrC-3* (module 152; weight 0.063, threshold 0.053). The two highest *Nitrogen*
activities are the wild-type glutamine samples `p1k_00031` and `p1k_00032` from the Nac/NtrC
study. That points to nitrogen-source comparisons worth reading. It is not evidence of what
YrhB does.

## Reading the results

- Membership is co-variation across the sampled conditions. It does not show that a
  regulator binds a promoter, the sign of regulation, or that a gene takes part in a process.
- The sign of a weight or activity is set by the decomposition, not by biology.
- Activities are in the model's own units. Compare a sample with the control of its own
  study and strain. Samples come from several strains (MG1655, BW25113, W3110 and
  engineered derivatives), named in each activity row.
- Source b-numbers are MG1655 loci. Reviews under `genes/ECOLI/` use the K-12 taxon
  (NCBITaxon:83333), the parent of MG1655 (NCBITaxon:511145), and are joined on that basis.
- No GO annotations are generated. See the
  [project page](https://github.com/ai4curation/ai-gene-review/blob/main/projects/IMODULONS.md)
  for when expression evidence can support a GO assertion.

## Recording assays on a module

When a paper tests an iModulon experimentally, record what was tested in
`src/ai_gene_review/data/imodulon_assays/e_coli_precise1k.yaml`. The format is defined by the
LinkML schema `src/ai_gene_review/schema/imodulon_assay.yaml`:

```yaml
dataset: e_coli/precise1k
records:
  - module_id: '88'            # the source `k` column
    module_name: Nitrogen      # must match the source name
    assay_unit: PROMOTER       # GENE_SET, PROMOTER or INDIVIDUAL_GENE
    tested_loci: [b1988]       # b-numbers; required unless GENE_SET
    host: E. coli K-12 MG1655
    measured_outcome: reporter expression on glutamine vs ammonium
    reference_id: PMID:...
    supporting_text: "verbatim quote from the paper"
```

Choose `assay_unit` by what the experiment can distinguish:

| Unit | Example | What it can support |
|---|---|---|
| `GENE_SET` | several module genes moved together into another host | a collective capability, not a role for one member |
| `PROMOTER` | reporter fusion, ChIP, in vitro binding to one regulatory region | regulation of that transcription unit |
| `INDIVIDUAL_GENE` | a single deletion, a purified enzyme | a role for that gene |

Quote `module_id` (`'88'`, not `88`). `just validate-imodulon-assays` checks the file
against the schema. On every run the importer also applies the schema, and rejects a record
whose module ID and name do not match the dataset or whose loci are not b-numbers.
`just validate-quotes` checks each `supporting_text` against the cited paper.

## Source and reproducibility

| Item | Value |
|---|---|
| Source | [SBRG/modulytics `organisms/e_coli/precise1k`](https://github.com/SBRG/modulytics/tree/01af982cb604eef842df4209abe39b033d9067d5/organisms/e_coli/precise1k) |
| Commit | `01af982cb604eef842df4209abe39b033d9067d5` |
| Configuration | `src/ai_gene_review/data/imodulondb_organisms.yaml` |
| Pinned checksums | `iM_table.csv`, `M.csv`, `M_thresholds.csv`, `A.csv`, `sample_table.csv`, `dataset_meta.csv` |

Every download is cached by URL with its SHA-256. A pinned file whose checksum differs, or a
cache entry that has been altered, stops the run. With `--offline` nothing is downloaded,
and a missing file is an error. On each load the importer checks each module's published gene
table against the named `M.csv` column and the module's own threshold, and checks that the
activity matrix rows and sample IDs match the module and sample tables. Nothing large is
committed; the shared cache holds the matrices.

The dashboard export is released under an MIT notice in the SBRG/modulytics repository.
Record the commit and notice before redistributing any part of it.

## Tests

`tests/test_imodulondb_precise1k.py` runs offline on `tests/input/imodulondb/precise1k_mini`,
a subset of the pinned files' rows and columns with values unchanged (modules 88 and 152
with all their members, and the Nac/NtrC samples). One test marked `integration` loads the full pinned dataset:

```bash
uv run pytest tests/test_imodulondb_precise1k.py
uv run pytest -m integration tests/test_imodulondb_precise1k.py
```

The KT2440 adapter shares this code; see [iModulonDB integration](imodulondb_integration.md).
