# AlphaFold confidence features

`just afdb <ACCESSION>...` looks UniProt accessions up in the
[AlphaFold Database](https://alphafold.ebi.ac.uk/) and reports the review-relevant
part of each prediction: the entry metadata, and the spans derived from its
per-residue pLDDT track.

This implements the first two steps of the workflow in
[`projects/ALPHAFOLD.md`](https://github.com/ai4curation/ai-gene-review/blob/main/projects/ALPHAFOLD.md)
— fetch the model by UniProt accession, and extract features. Comparing those
features with the GO terms, and deciding how structural evidence should be
represented in review YAML, are still open.

## What it reports, and what that is worth

```bash
just afdb Q9H6L5                                    # to stdout, as YAML
just afdb Q9H6L5 -o genes/human/RETREG1/RETREG1-bioinformatics/afdb.yaml
just afdb P38113 --min-span-length 10 --disorder-threshold 50
```

Per accession:

| Field | Meaning |
|---|---|
| `entry.global_plddt`, `entry.band_fractions` | AFDB's own whole-model confidence and band split |
| `entry.is_complex` | whether AFDB holds a **quaternary** prediction for this accession |
| `entry.model_version`, `entry.model_created_date` | which AFDB model the numbers came from |
| `features.confident_spans` | runs of at least `--min-span-length` residues at or above the threshold |
| `features.disordered_spans` | runs of at least `--min-span-length` residues below it |
| `features.n_terminal_disorder`, `features.c_terminal_disorder` | how many residues of each terminus are frayed |
| `features.banded_spans` | the whole track partitioned into same-band spans, unfiltered |

The bands are AFDB's: pLDDT above 90 is very high, 70–90 confident, 50–70 low,
below 50 very low. A very-low region in a monomer prediction usually means
intrinsic disorder rather than a wrong fold.

**The two filtered span lists are not a partition.** `--min-span-length` drops
short spans; it does not bridge short gaps. So a stretch that oscillates across
the threshold every few residues appears in *neither* list — RETREG1 residues
120–135 below are an example. `banded_spans` is the unfiltered view, and
`confident_fraction` is computed per residue, so use those when coverage
matters. Reading "absent from `disordered_spans`" as "confidently folded" is the
one way to misread this output.

**A pLDDT profile is structural context, not evidence for a GO term.** It records
how confident the predictor was, which is a statement about the prediction and
not about the protein's function. Do not cite it as `supported_by` for an
annotation action on its own. Where it is useful is as corroboration or as a
flag: a claimed globular catalytic domain that AFDB models at pLDDT 40
throughout deserves a second look, and a receptor whose only confident stretches
are two membrane-spanning hairpins is consistent with a membrane-shaping role
rather than a soluble enzymatic one.

Three things the tool deliberately does **not** do:

- **No transmembrane, pocket or active-site detection.** Those need the
  coordinates plus a hydrophobicity or geometry analysis; the confidence track
  cannot locate them. Use the UniProt `FT TRANSMEM`/`FT BINDING` features and
  the [sequence-read skill](https://github.com/ai4curation/ai-gene-review/tree/main/src/ai_gene_review/sequence_read)
  for that.
- **No predicted complexes.** `is_complex` reports only whether AFDB has a
  quaternary prediction; the tool does not fetch or analyse it, so it says
  nothing about who the partners are.
- **No GO comparison.** Nothing here reads a gene review or proposes an action.

## Worked example: RETREG1 (FAM134B)

The ER-phagy receptor is a good illustration of what the profile does and does
not settle (`just afdb Q9H6L5`, model `AF-Q9H6L5-F1` v6, global pLDDT 59.66):

```yaml
features:
  mean_plddt: 59.67
  confident_fraction: 0.2877
  n_terminal_disorder: 26
  c_terminal_disorder: 28
  confident_spans:
    - {start: 95, end: 108, length: 14, mean_plddt: 77.86, min_plddt: 72.19}
    - {start: 175, end: 184, length: 10, mean_plddt: 75.86, min_plddt: 71.5}
    - {start: 192, end: 203, length: 12, mean_plddt: 75.56, min_plddt: 71.31}
    - {start: 205, end: 225, length: 21, mean_plddt: 74.17, min_plddt: 70.0}
    - {start: 240, end: 254, length: 15, mean_plddt: 77.87, min_plddt: 70.75}
    - {start: 256, end: 270, length: 15, mean_plddt: 77.5, min_plddt: 71.38}
    - {start: 407, end: 427, length: 21, mean_plddt: 80.25, min_plddt: 72.62}
    - {start: 457, end: 469, length: 13, mean_plddt: 78.44, min_plddt: 71.62}
  disordered_spans:
    - {start: 1, end: 26, length: 26, mean_plddt: 50.34, min_plddt: 40.41}
    - {start: 28, end: 40, length: 13, mean_plddt: 66.12, min_plddt: 55.38}
    - {start: 45, end: 91, length: 47, mean_plddt: 60.14, min_plddt: 53.84}
    - {start: 109, end: 119, length: 11, mean_plddt: 63.12, min_plddt: 56.41}
    - {start: 136, end: 170, length: 35, mean_plddt: 56.04, min_plddt: 42.47}
    - {start: 185, end: 191, length: 7, mean_plddt: 67.29, min_plddt: 64.75}
    - {start: 229, end: 239, length: 11, mean_plddt: 65.41, min_plddt: 56.31}
    - {start: 271, end: 402, length: 132, mean_plddt: 45.87, min_plddt: 32.41}
    - {start: 428, end: 456, length: 29, mean_plddt: 50.03, min_plddt: 30.56}
    - {start: 470, end: 497, length: 28, mean_plddt: 47.99, min_plddt: 33.88}
```

Only 29% of the protein is modelled at or above pLDDT 70. Six of the eight
confident stretches fall between residues 95 and 270, and the single largest
feature of the profile is the 132-residue disordered stretch at 271–402.

Lining that up with what UniProt already records for Q9H6L5 is where the
corroboration lies, and it cuts both ways:

- The reticulon homology domain (`FT REGION 84..233`, from PMID:26040720) covers
  four of the confident spans. The profile agrees that something is folded
  there — though only in the 70–90 band, never above 90.
- MobiDB-lite's disorder calls (1–51, 319–365, 377–396, 436–455, 468–497) all
  sit inside AFDB's low-confidence stretches. Two independent methods agreeing
  is worth more than either alone.
- The LIR motif (`FT MOTIF 453..458`) sits inside the disordered span 428–456,
  which is what a short linear ATG8-binding motif should look like.
- Two of the four predicted transmembrane helices (`FT TRANSMEM 60..80` and
  `119..139`, both `ECO:0000255`) fall in regions AFDB does **not** model
  confidently. So the profile corroborates the domain but not the full topology
  — an honest disagreement to note rather than resolve.

Note that residues 120–135 oscillate across the threshold and so appear in
neither filtered list; `banded_spans` is where they show up.

What none of this does is identify the hairpins as transmembrane, locate the LIR
motif, or say that the protein binds ATG8. Those came from the UniProt features
and the literature, and the structural profile only agrees or disagrees with
them.

## Python API

```python
from ai_gene_review.etl.alphafold import fetch_confidence_profile

profile = fetch_confidence_profile("Q9H6L5", min_span_length=10)
profile.entry.global_plddt          # 59.66
profile.confident_fraction          # 0.2877
profile.disordered_spans            # [ConfidenceSpan(...), ...]
profile.to_dict()                   # YAML/JSON-ready mapping
```

The span helpers (`banded_spans`, `spans_below`, `spans_at_or_above`) take any
pLDDT sequence, so a bioinformatics script with its own confidence track can
reuse them. `load_entry` and `load_plddt` read saved AFDB documents, which is how
the tests run offline.

## Caching and offline use

Both AFDB documents are cached under `.cache/alphafold/` (git-ignored); pass
`--cache-dir` to put them elsewhere or `--refresh` to re-fetch. The tool reads
AFDB's small confidence document rather than the model coordinates, so a lookup
costs a few kilobytes rather than a few hundred.

AFDB's static file host returns HTTP 403 to requests without a `User-Agent`, so
the module always sets one. The integration tests replay recorded VCR cassettes
(`tests/cassettes/test_alphafold/`), so the test suite needs no network.
