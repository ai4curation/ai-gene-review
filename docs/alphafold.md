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
- `membrane_placement`: every `TRANSMEM` and `INTRAMEM` segment read against the
  ordered blocks rather than by confidence alone — see below.
- `disulfide_placement`: every UniProt `DISULFID` pairing, placed by the model's
  own **coordinates** rather than by confidence — see below.
- `sequence_matches_uniprot`, plus `caveats` — the standing one above, a fragment
  or sequence-version mismatch (told apart by whether the model sequence is a
  prefix of the record's, since AFDB's F1 fragment starts at residue 1 while an
  updated UniProt sequence does not), and a note when the record has a cleaved
  N-terminal segment (signal, transit, propeptide), which models poorly by
  construction and says nothing about the mature protein.

Positions are 1-based and inclusive throughout, matching UniProt feature
numbering, so a span can be quoted straight into a review.

## Membrane segments: anchor, or helix inside a folded domain

A `TRANSMEM` row's pLDDT is the one figure a membrane claim cannot be read from. A
genuine anchor and a helix the model packed into a folded domain both come out
`well_ordered`, and in the
[rule-review pilot](https://github.com/ai4curation/ai-gene-review/blob/main/projects/ALPHAFOLD/rule-review-pilot.md)
the mispredicted one scored **higher** (97.1 against 92.4). What separates them is
where the segment sits in the model's own block decomposition, so each membrane
segment gets a `membrane_placement` row saying that, beside its
`feature_confidence` row:

| `context` | Criterion | What the model did |
|---|---|---|
| `own_ordered_block` | the longer ordered flank inside the block is < 40 residues | placed the segment apart from any folded body — what an anchor looks like |
| `shared_ordered_block` | two or more annotated membrane segments belong to the block, each overlapping it more than any other | placed them together, as it would a polytopic membrane domain |
| `within_larger_block` | the only segment in a block, with ≥ 40 ordered residues on the longer side | placed the segment inside a block big enough to fold |
| `not_in_ordered_block` | no ordered block covers the segment | is not confident enough there to place it at all |
| `out_of_range` | — | does not reach the segment |

Each row carries the block (`block_start`/`block_end`), its ordered residues on
each side of the segment (`ordered_before`/`ordered_after`), `segments_in_block`
and `segments_in_entry`, `linker_before`/`linker_after`, and a `comment` stating
the reading. `segments_in_block` counts the segments the block *holds* — the ones
it overlaps more than any other block does — so a segment edging a residue or two
across the boundary is not counted twice. A segment the model covers only part of
carries `clipped: true` with `assessed_start`/`assessed_end`, as a
`feature_confidence` row does, and its pLDDT and flanks are then measured over the
covered part alone, which the `comment` says. The 40-residue threshold is smaller
than the smallest domains in SCOP or CATH, so the call errs towards reading a block
as folded; the **longer** flank decides, because a side too short to fold says
nothing about the other one.

`linker_before`/`linker_after` are not adjacency. Both span lists need a run of
five residues, so a stretch crossing the cutoff every few residues yields no span
at all and a block can abut such a stretch with the real linker further out —
O27227's C-terminal block starts at 204 behind a seven-residue blip at pLDDT 74,
with the 43.8 linker at 169-183 beyond it. The flag therefore asks whether, moving
outwards from the block, a low-confidence span comes **before** any ordered block
long enough to fold.

The Mtr cohort is the worked case, and the five members separate exactly as the
rule review argued from sequence:

| Accession | `TRANSMEM` | pLDDT | `context` | Block | before/after | Linker |
|---|---|---:|---|---|---|---|
| O27227 | 219-237 | 92.42 | `own_ordered_block` | 204-238 | 15 / 1 | before |
| Q58261 | 221-241 | 91.93 | `own_ordered_block` | 187-241 | 34 / 0 | before |
| O27134 | 102-118 | 97.14 | `within_larger_block` | 4-170 | 98 / 52 | after |
| D9PXT1 | 22-38 | 98.47 | `within_larger_block` | 5-171 | 17 / 133 | after |
| D3E0P6 | 39-58 | 98.47 | `within_larger_block` | 1-173 | 38 / 115 | after |

The `Linker` column says where a low-confidence span lies, not which class the
segment is in — `context` does that. The trio's `after` is a short disordered
C-terminal tail, nothing like O27227's 43.8-pLDDT interdomain linker, and the
`own_ordered_block` comment's "separates the block from the rest of the protein"
can likewise fire on a terminal tail with nothing beyond it.

D9PXT1 is why the longer flank decides: its helix sits 17 residues in, which a rule
keyed on the near side would read as an N-terminal anchor, and the 133 ordered
residues beyond it are what say otherwise. Q58261 is the tightest call in the
cohort, at 34 residues against the 40-residue threshold — every other member is
decided by a margin of 50 residues or more, so this is the one row a future change
to the threshold would move. Known single-pass anchors read the other way as
controls — ERBB2 `TRANSMEM` 653-675 (block 660-679), TREM2 175-195 (174-198)
and glycophorin A 92-114 (90-117) all come out `own_ordered_block` with a linker on
both sides.

Four limits, all of which the `comment` states where they apply:

- **`within_larger_block` is not a claim that the segment is mispredicted.** A
  signal-anchored protein with one large ordered ectodomain reads the same way. It
  says the model placed the segment inside a foldable block, and that confidence
  there is no help — read the segment's own evidence.
- **`own_ordered_block` is not a claim of an anchor on a polytopic protein.**
  Confidence dips between helices, so a transporter's blocks split and some helices
  land alone: four of A0A085G8L6's ten do. `segments_in_entry` is what says the row
  belongs to a set and must be read with the others.
- **A shared block hides the interior reading.** `shared_ordered_block` is tested
  before the flanks, so a two-segment protein with a large folded body reads as a
  membrane domain and its `comment` never mentions the flanks — which the row
  still carries, so read `ordered_before`/`ordered_after` yourself when a protein
  has few segments and a lot of soluble sequence.
- **The feature may be the rule's own assertion.** Six of the eleven rule-pilot
  members draw their `TRANSMEM` rows from the HAMAP rule under review, so reading
  the model there as a check on the rule is circular. The report prints the
  feature's `evidence` tag, and this is a caveat to read it against — only the
  segment's *placement* is independent, never its existence.

## Disulfide pairings

`DISULFID` is deliberately **not** in the feature set above. UniProt writes a bond
as the range between its two cysteines, so averaging pLDDT over it scores the
intervening loop and says nothing about the pairing. What a model can answer is
geometric — are the two sulfurs at bonding distance — so each pairing gets its own
row read from the coordinates: the Sγ–Sγ distance, the Cα–Cα distance, the lower
of the two cysteines' pLDDT, and a verdict.

| Verdict | Criterion | What it means |
|---|---|---|
| `bonded` | Sγ–Sγ ≤ 2.5 Å | The model forms the bond (canonical S–S is 2.03–2.05 Å) |
| `adjacent` | Sγ–Sγ ≤ 4.5 Å | The sulfurs face each other but the bond is not drawn, as a reduced pair sits |
| `separated` | beyond that | The model does not form the pairing |
| `unpaired` | one side annotated | UniProt's form for an interchain bond; a monomer model has no partner chain |
| `out_of_range` | — | The model does not cover both positions |
| `not_a_cysteine` | — | The model's residue there is not a Cys, so it is built on another sequence |

Two readings need care, and both are why the row carries a `comment` as well as a
verdict:

- **`bonded` is the weakest kind of corroboration.** AlphaFold reproduces the
  pairings it is confident of, and the structures these bonds were curated from
  are in its training data, so a formed bond is not independent evidence. The
  report says so in a caveat whenever it emits any pairing row.
- **`separated` is only interesting when the model is sure of the geometry.** The
  comment distinguishes a separation at high pLDDT (worth taking back to the
  bond's own evidence) from one at low pLDDT (which says little), and the report
  adds a caveat naming the pairings in the first group.

An **alternative connectivity** — UniProt's `/note="Alternate"`, where an entry
lists several mutually exclusive pairings over the same cysteines — is marked
`alternate: true`, kept out of that caveat, and its comment says that a model
forming one of the set and not the others is expected. ENDOU is the case that
showed this: six of its fourteen rows are alternates, and all six read `separated`
against whichever connectivity the model actually built.

An `unpaired` row carries `nearest_cysteine` and `nearest_sg_distance` instead of
a pair distance, which is the one thing a monomer can say about an interchain
bond: whether it leaves that cysteine free. Read the distance, not the partner's
identity — the nearest cysteine may itself already be bonded elsewhere.

If the model file carries no Sγ atom, the fallback is the Cα–Cα distance, which a
disulfide spans at about 3.8–6.8 Å. That can only report `adjacent` (compatible
with the backbone) or `separated`, never `bonded`: the bond is not in the file.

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

`just afdb-report human ARTN` is the pairing case. Artemin is a secreted
cystine-knot growth factor, and its three intrachain bonds all come out `bonded`
at canonical geometry in a very-high-confidence region: 123–188 at Sγ–Sγ 2.04 Å
(Cα–Cα 5.45), 150–216 at 2.03 Å (5.67), 154–218 at 2.03 Å (5.73), each with both
cysteines above pLDDT 96. The fourth row is the interchain Cys187, which the
monomer cannot form; its nearest modelled sulfur is 7.62 Å away, so the model
leaves it free, which is what an interchain assignment predicts. This is also the
shape of the limit: the knot was read off PDB 6Q2S, which AlphaFold trained on.

Across twelve disulfide-rich human entries (151 pairings) the spread was 141
`bonded`, 7 `separated`, 2 `unpaired` and 1 `adjacent` — and six of the seven
separations were ENDOU alternates. The one pairing the check actually flags is
PROS1 161–171, an EGF-like bond asserted from `PROSITE-ProRule:PRU00076` rather
than from a structure, which the model leaves 5.73 Å open with both cysteines at
pLDDT 89. That ratio is the honest summary: the check is quiet almost everywhere,
and where it is not, the row is usually a rule-derived pairing rather than a
curated one.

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
  module only says how confidently, with what pairing geometry, or in which
  confidence block the model places them — the block decomposition is not a
  topology prediction and does not say which side of a membrane anything is on.
  Disulfides are the only coordinate-level check: an active site's
  **geometry** — whether the catalytic residues are positioned to react, which is
  the check every pseudoenzyme case in the pilot needed — is still open.
- Predicted complexes, PAE and AlphaMissense annotations are fetched by neither
  command yet.
