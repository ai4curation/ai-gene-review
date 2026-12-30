# AlphaFold structural evidence

`ai_gene_review.alphafold` fetches an AlphaFold Database (AFDB) model by UniProt
accession and reports how confidently that model places the gene's curated
sequence features. It is the first two steps of the workflow in
[`projects/ALPHAFOLD.md`](https://github.com/ai4curation/ai-gene-review/blob/main/projects/ALPHAFOLD.md):
fetch the model, extract review-relevant features. Comparing against GO terms and
representing structural evidence in review YAML are still open.

## What it does and does not claim

pLDDT is the model's confidence in its own coordinates. It is **not** evidence for
or against a function, and this tooling never proposes an annotation action:

- A **confident** region corroborates nothing on its own. It only means the model
  is worth looking at where the claim sits.
- A **low-confidence** region is a prompt to re-read the claim's own evidence, not
  a reason to touch the annotation. AFDB itself treats very low pLDDT (< 50) as a
  possible marker of disorder, and genuinely disordered regions carry real
  functions — SLiMs, phase-separation drivers, cleaved propeptides.

So a report is an input to a review, in the same bracket as a bioinformatics
`RESULTS.md`, and the same caveat is written into every report it emits.

## Commands

```bash
just afdb-fetch human PTEN         # download prediction record + PDB into .cache/alphafold/
just afdb-cache-status human PTEN  # is it cached already? (never fetches)
just afdb-report human PTEN        # read the cache, print a YAML report
just afdb-report human PTEN --output /tmp/PTEN-afdb.yaml
```

`afdb-fetch` is the only step that uses the network. Everything else reads the
cache, so a report is reproducible offline once the model is downloaded. Models
are large and immutable per AFDB version, so the cache lives in the git-ignored
`.cache/alphafold/<ACCESSION>/` and is **never** committed beside the gene.

## Two ways to name the protein

Each command takes **either** a gene folder **or** a bare UniProt accession:

```bash
just afdb-fetch human PTEN   # gene folder: the accession comes from PTEN-uniprot.txt
just afdb-fetch P9WIE5       # bare accession: no folder under genes/ needed
```

For the gene form the accession is read from the folder's cached UniProt record,
so run `just fetch-gene <organism> <gene>` first. For the accession form there is
no such record, so `afdb-fetch` caches the UniProt flat file next to the model
(`.cache/alphafold/<ACC>/<ACC>-uniprot.txt`) and `afdb-report` reads it from there;
`afdb-cache-status` reports both files, since the model alone is not enough to run
a report. The two records are independent — the gene form reads the folder's
copy, the accession form the cached one, and neither falls back to the other, so
`just afdb-report P60484` reports no cached record even though `genes/human/PTEN/`
holds one. They can drift, too: `just fetch-gene` refreshes the folder's copy and
`--refresh` only the cached one. For a protein that has a folder, name it as a
gene folder, so the report is read from the record the review was written against.

The accession form exists for the proteins a **rule** review covers. An ARBA or
UniRule condition set names UniProt accessions, and most of its members have no
gene folder here — creating one per member to look at a structure would be
backwards. Pass the canonical accession: AFDB keys on it, so `P60484-2` is
rejected with the accession to use instead (which isoform the model was actually
built on is a report caveat, not something the argument can state).

## What a report contains

- `mean_plddt` and `band_fractions` over AFDB's four bands (very high ≥ 90,
  confident ≥ 70, low ≥ 50, very low < 50).
- `ordered_spans` / `low_confidence_spans`: maximal runs at or above, and below,
  the confident cutoff, at least 5 residues long, so a three-residue dip reads as
  a loop rather than as a low-confidence region. The low-confidence spans are
  deliberately not called *disordered*: each carries the band its mean falls in,
  and only `very_low` (< 50) is the band AFDB offers as a disorder proxy.
- `feature_confidence`: every UniProt `ACT_SITE`, `BINDING`, `SITE`, `DNA_BIND`,
  `ZN_FING`, `DOMAIN`, `MOTIF`, `COILED`, `TRANSMEM`, `INTRAMEM`, `SIGNAL`,
  `TRANSIT` and `REGION` feature, with the model's mean and minimum pLDDT over it
  and a verdict of `well_ordered`, `partly_ordered`, `likely_disordered` or
  `out_of_range`. A feature running past the end of the model also carries
  `clipped: true` with `assessed_start`/`assessed_end`, the part the model
  actually covers and the only part the pLDDT values describe.
- `sequence_matches_uniprot`, plus `caveats` — the standing one above, a fragment
  or sequence-version mismatch (told apart by whether the model sequence is a
  prefix of the record's, since AFDB's F1 fragment starts at residue 1 while an
  updated UniProt sequence does not), and a note when the record has a cleaved
  N-terminal segment (signal, transit, propeptide), which models poorly by
  construction and says nothing about the mature protein.

Positions are 1-based and inclusive throughout, matching UniProt feature
numbering, so a span can be quoted straight into a review.

## Worked example

`just afdb-report human PTEN` (AFDB v6, 403 residues, mean pLDDT 83.03) separates
PTEN exactly where the literature does: two low-confidence spans at 282-313 and
352-403, both with means in the `very_low` band, the second being the known
disordered C-terminal regulatory tail, against `very_high` coverage of 46-281. The phosphatase domain (UniProt `DOMAIN` 14-185)
comes out `well_ordered` at mean 95.2, and the catalytic Cys124 `ACT_SITE` sits in
that confident core — which is the shape of result that makes the check worth
running on a gene whose catalytic claim is contested.

`just afdb-report P9WIE5` is the accession form on a rule member: *M. tuberculosis*
KatG, catalase-peroxidase, which has no folder under `genes/`. AFDB v6 models all
740 residues at mean pLDDT 96.06, with one `very_low` span at 1-23 and `very_high`
coverage of 24-740. All four curated catalytic features — the Arg104 transition-state
stabiliser and His108 proton acceptor that `HAMAP-Rule:MF_01961` asserts, the His270
axial heme ligand, and the Trp321 radical intermediate — come out `well_ordered`.
Which is the limit restated: the model places the rule's features confidently, and
says nothing about whether the rule should assert them.

## Using it in a gene review

Report the model under a gene's `-bioinformatics/` folder if you want to cite it
(`file:<species>/<GENE>/<GENE>-bioinformatics/RESULTS.md`), summarising what the
model shows and where. Do not write the AFDB report YAML into the gene folder as a
review artifact: there is no schema slot for structural evidence yet, which is the
remaining decision on the project page.

## Limits

- Only the PDB form is parsed, so the model must be contiguous from residue 1 and
  built from the 20 standard residues; anything else raises rather than
  mis-indexing. AFDB fragments proteins longer than 2,700 residues, and only the
  first fragment is read.
- **AFDB does not always model the canonical sequence.** `Q09666` (AHNAK) comes
  back as `AF-Q09666-2-F1`, 149 residues of isoform 2, against a 5,890-residue
  record — which is why the mismatch caveat is keyed on whether the model sequence
  is a *prefix* of the record's rather than on length. Where it is not, the feature
  positions below belong to the other sequence and the report says so; for that
  entry every feature of the canonical protein reads `out_of_range`.
- Nothing here infers a fold, an active site or a transmembrane helix from
  coordinates. Those claims come from UniProt features or signature matches; this
  module only says how confidently the model places them.
- Predicted complexes, PAE and AlphaMissense annotations are fetched by neither
  command yet.
