# Phylogenetic extracts: the tree and alignment behind an IBA

An IBA row in a GOA file carries a PANTHER node id and a list of seed genes. The PAINT
curator who placed the term on that node worked from more: the family tree with its
speciation, duplication and horizontal-transfer events, the experimental annotations
painted on its leaves, and the family alignment. A review that argues with the
placement needs the same view. Two derived files provide it.

| File | Written by | Covers |
|---|---|---|
| `genes/<org>/<GENE>/<GENE>-phylo.yaml` | `just phylo <org> <GENE>` | every IBA row of one gene |
| `interpro/panther/<PTHR>/<PTHR>-tree-nodes.yaml` | `just phylo-family <PTHR>` | every node of a family's PAINT slice |

Both are derived files, like `GENE-goa.tsv`: do not edit them, regenerate them.

## Source data

`just fetch-panther-release` downloads three things once into the git-ignored
`.cache/panther_release/PANTHER19.0.sqlite` (about 1.3 GB, a few minutes):

- PANTHER's TreeGrafter data bundle `PANTHER19.0_data.tar.gz`: every family tree
  (`Tree_MSF/<PTHR>.tree`, Newick with events, taxa and branch lengths), every family
  alignment (`Tree_MSF/<PTHR>.AN.fasta`) and the node table that maps tree nodes to
  persistent `PTN` ids and subfamilies.
- `PANTHER19.0_fasta.tgz`: the full-length sequence of every leaf.
- UniProt's Arabidopsis reference proteome with ordered locus names, because GOA writes
  Arabidopsis seeds as `AGI_LocusCode:AT5G16440`, which the trees do not carry.

The live PANTHER `treeinfo` and `familymsa` services return the same data one family at a
time but time out on many families, so nothing here calls them. The extract records the
release and the bundle's `Last-Modified` date.

Without that database `just phylo` cannot write an extract, and an overruled IBA row then
keeps its `missing_tree_evidence` warning. The warning is advisory, so a review made where
the release cannot be fetched (no network, no room for 1.3 GB) is not blocked: say in the
gene's notes file that the tree was not read, and leave the row for a re-read where the
database is. Do not quote a tree fact from memory or from another gene's extract instead.
Extracts already committed can be read and quoted without the database; it is needed only
to write or refresh one.

## What the gene extract says

For each family tree the gene's rows sit in:

- **`target`** is the gene's leaf, with its subfamily, its full length and how many of its
  residues are in the family alignment. `same_as_uniprot_file` says whether PANTHER's
  sequence equals the one in `GENE-uniprot.txt`; when it is false, positions below are in
  PANTHER's sequence, not the current UniProt one.
- **`lineage`** lists every node from the family root down to the gene: event, taxon,
  branch length and the number of leaves below. A speciation node has a `taxon`. A
  duplication or transfer node has `after` (the nearest speciation above it) and `before`
  (the first speciation on each branch below it).
- **`nodes`** describes each PAINT node the rows cite: how many leaves, species and
  subfamilies it covers, and the branches directly below it.
- **`seeds`** lists every seed the rows cite. `relation` is read from the event where
  the seed and the gene join: `ORTHOLOG` at a speciation, `PARALOG` at a duplication,
  `XENOLOG` at a horizontal transfer. `duplications_between` and `transfers_between` count
  the events on the way: an ortholog with neither between is one-to-one, one with
  duplications between is an ortholog of a whole group of later paralogs, and one with a
  horizontal-transfer node between is counted apart (see Limits). `identity` is over the
  alignment columns both proteins occupy;
  `covers_target` and `covers_seed` are those columns as a share of each full-length
  protein. `seed_regions_without_target` and `target_regions_without_seed` are stretches
  of 30 or more aligned residues that the other protein lacks, in the protein's own
  numbering.
- **`rows`** has one entry per IBA row:
  - `steps`, `duplications_on_path`, `transfers_on_path`, `path_length`: the path from the
    PAINT node down to the gene.
  - `seed_mrca`, `seed_mrca_steps_below_node`, `seed_branches`: where the seeds' own common
    ancestor is. When it is the PAINT node, the seeds bracket the node. When it is below
    the node, all the seeds sit in one branch and the curator placed the term above the
    evidence.
  - `seeds_resolved`, `seeds_unresolved`: how many of the row's seed tokens were found
    among the leaves of this tree. `seed_leaves` is given only when two tokens name the
    same leaf (a gene id and an accession), and is the number of distinct leaves.
  - `target_in_seed_clade`: whether the gene lies inside the clade the seeds span. When
    the seeds bracket the node (`seed_mrca_steps_below_node: 0`) that clade is everything
    below the node, so this is true of every gene the row reaches and says nothing more;
    `seeds_on_target_branch` then says how many seeds share the gene's own branch.
  - `orthologs`, `one_to_one_orthologs`, `paralogs`, `xenologs`: how the seeds other than
    the gene itself are related to it. `orthologs_across_transfers`, given when it is not
    zero, counts the orthologs with a horizontal-transfer node between them and the gene;
    they are never counted as one-to-one, and the summary names them apart.
  - `self_seed`: the gene's own experimental annotation is among the seeds.
  - `paint_losses_on_path`: IRD or IKR rows for the same term between the node and the
    gene, from the family's PAINT slice. A non-empty list means the cached IBA is stale.
  - `summary`: the same facts as one line of prose, for quoting.
- **`residue_sites`** appears when the family review curates residue sites. Each site's
  anchor positions are carried through the alignment to the gene: `RETAINED`,
  `SUBSTITUTED` or `ABSENT`. A position is not carried over when the anchor's PANTHER
  sequence does not hold the expected residue (`ANCHOR_MISMATCH`), when the anchor
  residue lies in a stretch PANTHER left out of the alignment (`NOT_ALIGNED`), or when it
  cannot be tied to one column (`AMBIGUOUS`). A loss the family alignment reports is
  checked against a second alignment before it is asserted, and becomes `DISPUTED` when
  the two disagree (see below).

#### A loss is only asserted when two alignments agree

The family alignment is one alignment, and on a protein whose domain order PANTHER has
mis-modelled it is the wrong one. Human SMG1 is the clear case: PANTHER aligns its
~1,165-residue C-terminal insertion against the kinase domain of the other PIKKs, so the
extract read all five of its catalytic residues as substituted, for a kinase whose
activity is established and whose own notes give the intact `2335-DRHLDN-2340` loop.

So whenever the family alignment says `SUBSTITUTED` or `ABSENT`, a pairwise alignment of
the same two PANTHER sequences is consulted (local, BLOSUM62, BLAST's gap costs — no
sequence is fetched, so this stays offline). If that puts a residue the site accepts at
the anchor position, the position becomes:

```yaml
    - {anchor_position: 2870, anchor_residue: D, expected: [D], role: general-base ...,
       target_residue: E, target_position: 3491, status: DISPUTED,
       family_alignment_status: SUBSTITUTED, pairwise_residue: D,
       pairwise_position: 2335, pairwise_identity: 0.667}
```

and the site's `summary` says so, so a quoted summary carries the disagreement with it:

> in the PANTHER 19.0 family alignment SMG1 has E3491 at anchor UniProtKB:Q13315 D2870
> (disputed). A pairwise alignment of the same two sequences instead puts D2335 at D2870
> (identity 0.67 in a 21-residue window), so the two alignments disagree and the
> substitution is not established for SMG1.

`DISPUTED` does not say the residue is retained; it says the extract cannot tell you that
it is lost. Resolve it from evidence of its own — a curated feature, a structure, the
paper — and say in the review which alignment you followed and why. A retained residue is
never cross-checked: another alignment agreeing makes it no more true, and the positions
that cannot be read at all are reported as such whatever any alignment says.

The disagreement is reported whatever the local identity, because a poor local alignment
does not mean the pairwise reading is the wrong one; the identity is recorded so a reader
can weigh it. Over the committed extracts this marks 9 of 162 reported losses, in 5 genes
(SMG1's five, the TM6 proton acceptor of ATP2C1, ATP2C2 and PMR1, and the charge-relay
acid of worm abhd-11.1).

Rows that cannot be placed (a node the release does not know, or no node at all) are
listed under `unplaced_rows` with the reason.

### Numbering

PANTHER's alignment rows hold only the residues in the family model's match columns;
inserted stretches are dropped. Counting along a row therefore does not give a position
in the protein. The extract lays each row back onto the full-length sequence and reports
positions in the protein's own numbering. Where a residue could sit on either side of a
dropped stretch, the position is marked uncertain (`target_position_uncertain`), and an
anchor residue in that state is not used at all.

## Using it in a review

A `REMOVE` or `MARK_AS_OVER_ANNOTATED` on an IBA row argues with a node placement. Before
making one:

1. Run `just phylo <org> <GENE>` (and `just paint-losses <org> <GENE>`).
2. Read the row. The questions it answers:
   - Is the gene inside the clade the seeds span, or did PAINT extend the term past them?
   - Is any seed a one-to-one ortholog, or are they all paralogs across a duplication?
   - How many duplications lie between the node and the gene?
   - How similar is the gene to the nearest seed, and does either lack a region the
     other has?
   - Has PAINT already removed the term on this path?
3. Quote the row's `summary` in `supported_by`: the sentence that names the term, and
   every sentence that stands against the verdict (below).

```yaml
    supported_by:
    - reference_id: file:human/CIRBP/CIRBP-phylo.yaml
      supporting_text: >-
        GO:0000398 (mRNA splicing, via spliceosome): PAINT node PTN000391532 is a
        speciation node at Eukaryota, with 373 leaves in 84 species and 21 subfamilies.
```

Start the quote at the term id: the check looks for the row's own term in it. The quote
is checked verbatim against the file like any other `file:` quote, so it must come from
the current extract. If the tree does not support the verdict, reconsider the
verdict rather than leaving the quote out.

**Quote what stands against the verdict, and answer it.** A verdict that overrules the row
can be right although the summary says that the gene is itself a seed of the node, that it
is inside the clade the seeds span, that seeds share its own branch below the node, or
(for a row overruled as `WRONG_ORTHOLOG_OR_PARALOG`) that every seed is an ortholog by the
tree. But a review that quotes the sentences on either side of such a statement, and says
only what suits the verdict, has argued from a selected slice of the tree. Quote the
sentence and say in `reason` why the verdict holds in spite of it: the function diverged
after a duplication further down, the review rejects the gene's own experimental
annotation, the objection is to the term and not to the transfer, the family placement is
itself in dispute. "Branch" names two different things in a deep tree, the branch
directly below the PAINT node and the gene's own small clade many steps down, so name the
node meant. `just validate` warns when such a sentence is left out
(`tree_evidence_adverse_unquoted`).

List the extract under the review's top-level `references`, as for any other file a review
cites (`id: file:<org>/<GENE>/<GENE>-phylo.yaml`).

A residue argument ("lacks the catalytic residues") goes in
`propagation_review.residue_claims`; `residue_sites` gives the positions to put there, with
`method: MSA` and `alignment_release: "PANTHER 19.0"`. A `DISPUTED` position is not such a
position: it says the extract cannot establish the loss, so a claim built on it is a claim
built on an alignment this file itself contradicts.

In a family review, a node assessment of `TOO_DEEP`, `WRONG_NODE`, `NEEDS_PRUNING`,
`LOSS_CONTRADICTED` or `LOSS_TOO_BROAD` quotes the node's `summary` from
`<PTHR>-tree-nodes.yaml` in the same way.

## Checks

| Check | Where | Fires when |
|---|---|---|
| `missing_tree_evidence` | `just validate` (warning) | an IBA row that is still in the gene's GOA file is overruled without a quote from the gene's own extract |
| `tree_evidence_other_row` | `just validate` (warning) | the extract is quoted, but no quote names the row's term |
| `tree_evidence_adverse_unquoted` | `just validate` (warning) | the row is quoted, but not the sentence of its summary that stands against the verdict: the gene is itself a seed, is inside the seed clade, shares its branch below the node with seeds, or, under a `WRONG_ORTHOLOG_OR_PARALOG` claim, every seed is an ortholog |
| `kept_under_paint_loss` | `just validate` (warning) | an IBA row is kept (`ACCEPT`, `KEEP_AS_NON_CORE`, `MODIFY`, `TOO_GENERAL`) although the extract says PAINT has removed the term on the path to the gene and not asserted it again below, and the row does not quote that sentence |
| `missing_residue_evidence` | `just validate` (warning) | a propagated row is overruled as `PSEUDO_OR_SUBACTIVITY_LOSS` with neither `residue_claims` nor `residue_claims_not_applicable` |
| `NODE_TREE_EVIDENCE` | `just validate-families` (UNRESOLVED) | a node assessment disputes a placement without quoting a tree listing |
| `CORRESPONDENCE` | `just validate-families` (FAIL or UNRESOLVED) | a residue claim's anchor and target positions are not opposite each other in a pairwise alignment of the two sequences. FAIL when the local alignment is credible and the discrepancy is more than a short gap explains; UNRESOLVED, with the same numbers, when it is not |
| `CONTROL_CORRESPONDENCE` | `just validate-families` (FAIL or UNRESOLVED) | a residue site's control declares a position that is not where the site's own positions align in that protein. UNRESOLVED when the alignment cannot place the site there at all, or when it places it elsewhere but the window around the anchor residue is too poorly aligned to vouch for that. Pre-existing cases are listed in `conf/residue_control_baseline.yaml` |
| `CONTROL_SITE_RESIDUES` | `just validate-families` (FAIL) | a control reporting the site position by position (`site_residues`) names a position the site does not declare, states a residue that is not there, or fails what its kind claims: a positive control must carry every position it reports, a negative control must lose at least one |
| `CONTROL_SITE_COVERAGE` | `just validate-families` (UNRESOLVED) | the positions a positive control does not declare, read off the alignment, disagree with the site or cannot be placed. Never a failure: one alignment cannot condemn a curated control |
| `CONTROL_SITE_ABSENT` | `just validate-families` (FAIL or UNRESOLVED) | a negative control says its region is absent (`site_absent`) but the alignment places the site there: FAIL when it carries the site, UNRESOLVED when the region is present with other residues |
| `CONTROL_CLAIM` | `just validate-families` (FAIL) | a control's statement cannot be read: a positive control claiming its region is absent, or `site_absent` beside a declared position |

The six checks down to `NODE_TREE_EVIDENCE` are advisory: they mark verdicts made without
the tree, or without facing part of it, not verdicts that are wrong. The two that read the
extract say nothing for a gene that has none. A review row whose IBA has since been
withdrawn from GOA is not asked for a quote: the extract describes the rows of the current
GOA file and has none for it.

The rest read sequences rather than verdicts, so a failure there is a statement
contradicted by data: `CORRESPONDENCE` on a residue claim, and `CONTROL_CORRESPONDENCE`,
`CONTROL_SITE_RESIDUES`, `CONTROL_SITE_ABSENT` and `CONTROL_CLAIM` on a residue site's
controls. Each falls back to UNRESOLVED wherever the alignment cannot settle the question, which
over the committed corpus is where nearly every disagreement sits: 12,522 claim checks
pass, none fail, and 94 are unresolved. On the family side three control disagreements do
survive the credibility gate, and those are the entries in
`conf/residue_control_baseline.yaml`. `CONTROL_SITE_COVERAGE` is the exception among
them and is advisory by construction: it reports positions no curator declared, read off
one alignment, which is never enough to condemn a curated control.

`projects/IBA_REVIEW/tree_evidence.py` joins every reviewed IBA row with its tree
facts and lists the rows where the two pull apart
(see [the IBA project](https://github.com/ai4curation/ai-gene-review/blob/main/projects/IBA_REVIEW.md)).
Run with `--residue-backlog`, it lists every row in the corpus that raises
`missing_residue_evidence` (`projects/IBA_REVIEW/residue-evidence-backlog.yaml`).

## Limits

- The tree is PANTHER's reconciliation, which can be wrong. A horizontal-transfer node
  says one of its branches was transferred, not which one, so transfers on a path are
  counted rather than interpreted.
- `ORTHOLOG` and `PARALOG` are read from one event. Two proteins joined at a speciation
  can still have many duplications between them; `duplications_between` says so. They
  can also have a horizontal-transfer node between them, in which case the tree does not
  say that they descend from the same gene of their common ancestor by vertical descent
  alone. Such a pair is reported as an ortholog across horizontal-transfer nodes and is
  not one-to-one, however few duplications lie between. An "ortholog" in an extract is
  therefore never by itself a refutation of a review that disputes the family or
  subfamily a gene was placed in: the relation is read from that placement.
- The facts are per row, that is per node and term, not per node. Two rows of one gene
  can sit on the same PAINT node with different seeds, because each term has its own
  seed list. Yeast DUG2 is the clearest case: at `PTN001336067` DUG2 is itself a seed and
  inside the seed clade for `GO:0008233`, and neither for `GO:0006508`. Both statements
  are true, and a reason must quote the sentences of its own row.
- Identity and coverage are over the family model's columns. A domain the family model
  does not cover is invisible to both.
- Sequences are those of the PANTHER 19.0 build. Check `same_as_uniprot_file` before
  citing a position or a coverage figure: the summary gives coverage as a share of
  PANTHER's sequence. Equal lengths do not stand in for the flag (SCHPO ags1 has 2,410
  residues in both sequences and they differ).
- PAINT losses on the path (`paint_losses_on_path`, and so `kept_under_paint_loss` and
  the count of stale rows) are read from the family's local PAINT slice
  (`<PTHR>-paint.tsv`). A family without a slice has `paint_slice: false` and no loss
  information at all: an empty list there would mean "no loss", so none is written.
- The gene extract describes the seeds of the cached GOA row, which is a snapshot. PAINT
  may have changed the seed list since: on about one row in eight the family's current
  PAINT slice lists different seeds. `<PTHR>-tree-nodes.yaml` describes the seeds of the
  slice, so compare the two when a verdict turns on a single seed.
- Genes outside the PANTHER reference proteomes are not leaves, so they have no
  placement; their rows are reported with the node description only.
- The loss cross-check reads the release's own sequences, so it cannot see a site whose
  *anchor* sequence PANTHER does not share with the family review. PTHR46118 is the known
  case: PANTHER's Q8NFV4 is 315 residues with Glu156, UniProt's is 306 with Asp156, and the
  site is pinned to the UniProt one. Yeast EAT1 and IMO32 keep the charge-relay acid there
  by UniProt's own `ACT_SITE` features (Asp139, Glu176), but both alignments of the release
  sequences report it substituted, so neither the extract nor the cross-check shows it. A
  check comparing a site's pinned anchor sequence with the release's would catch this
  class; `family_residue_validator` reports version drift against UniProt, not against
  PANTHER.
