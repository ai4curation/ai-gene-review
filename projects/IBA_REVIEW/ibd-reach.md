---
title: "How Far an IBD Reaches Past Its Evidence"
autolink_gene_symbols: false
---

# How far an IBD reaches past its evidence

[← back to the findings page](../IBA_REVIEW.md)

**Bottom line:** every gain IBD in the cached PANTHER trees records how many leaves sit below
the annotated node and how many steps separate that node from its seeds' most recent common
ancestor. Those two numbers bound how far a term travels beyond the evidence that placed it.
Across 1,415 families, 8,737 gain IBDs have a resolvable seed MRCA and 3,263 rest on a single
seed; 333 of those sit 10 or more steps above that seed on a node covering 100 or more leaves.
Depth is not error — an ancestral catalytic activity belongs at a deep node — so the measure is
only diagnostic once the aspect is taken into account. Restricted to cellular component, where a
compartment claim cannot be inherited the way catalysis can, **68 single-seed IBDs reach 100 or
more leaves**, and the oldest PAINT vintage is three times over-represented among them. That set
is a reading list, not a verdict list.

## What reach measures

`just phylo-family <PTHR>` writes `<PTHR>-tree-nodes.yaml`, in which each assertion carries
`seeds_resolved`, `seed_mrca_steps_below_node`, and the node's own `leaves` and `species`. An IBD
with one seed 19 steps below a 232-leaf node says: one experiment anchors a term that 232
proteins now inherit. Reach is the product of those two facts, and it is already committed for
every family we have fetched — no new data was needed to compute any number on this page.

## What it is not

A deep placement is exactly what a PAINT curator should make when a function is genuinely
ancestral, and a short seed list is not weak support. `GO:0008137` NADH dehydrogenase asserted at
LUCA from one seed is a reasonable reading of a real enzyme's history, and the project's own rule
is that challenging an IBD means arguing with the node placement rather than counting donors (see
[What the count is for](../IBA_REVIEW.md#what-the-count-is-for-a-pointer-not-a-verdict)). Reach
therefore sorts a worklist; it settles nothing. Each row still needs the node, the seed's own
evidence and the recipient clades read before anything is asserted about it.

The aspect is what makes the measure worth reading at all. Of the 3,263 single-seed IBDs, 1,504
are process, 781 function and 978 component. For function, depth is often the point. For
component it rarely is: a protein's compartment is a property of its targeting signals and its
partners, both of which turn over far faster than a fold, so a compartment asserted many steps
above its only seed is asserting something the evidence did not test.

## The oldest snapshots carry the most reach

| Cellular-component gain IBDs | n | from the 2017-02-28 snapshot |
|---|---:|---:|
| all | 2,811 | 251 (8.9%) |
| single-seed | 978 | 150 (15.3%) |
| single-seed, 10+ steps and 100+ leaves | 68 | 21 (30.9%) |

The gradient is the finding: the deeper and wider the single-seed compartment claims, the more
of them come from the earliest PAINT vintage in the corpus. That is consistent with placements
made before the family trees were as finely resolved as they now are, and it gives a cheap
priority order for re-review. The median single-seed compartment IBD reaches 9 steps and 26
leaves, so the flagged set is roughly twice the median depth and an order of magnitude wider.

The terms in the flagged set are mostly the generic compartments that
[pattern 13](../IBA_REVIEW.md#13-generic-mutually-exclusive-compartment-over-propagation)
already warns about: cytosol (10 rows), nucleus (6), nucleolus (3), cytoplasm (3), mitochondrion
(3). The full list is in [`ibd-reach-candidates.yaml`](ibd-reach-candidates.yaml).

## Case study: one contested peroxisome claim on 232 proteins

The widest-reaching row this project has actually opened is `GO:0005778` peroxisomal membrane in
the HMG-CoA reductase family, eighth by leaves among the 68:

> [source: file:interpro/panther/PTHR10572/PTHR10572-tree-nodes.yaml "PTN000060347 GO:0005778 IBD: PAINT node PTN000060347 is a speciation node at Eukaryota, with 232 leaves in 93 species and 13 subfamilies. Seeds: 1 of 1 resolved to leaves of this tree. The single seed leaf PTN002471655 is 19 steps below the PAINT node."]

Everything that makes this case costly is in those three sentences. The node is a speciation node
at **Eukaryota**, so every eukaryotic member of the family inherits the term. It was placed on the
**2017-02-28** snapshot, the oldest vintage in the corpus. And it rests on **one** seed, 19 steps
down — far enough that the seed and the recipients are separated by most of eukaryotic history.

What the reach measure cannot tell you, and what matters most, is that the seed's own annotation
is contested in its own species: the mammalian reductase is overwhelmingly an ER-membrane enzyme,
and its peroxisomal pool has been argued both ways for two decades. So the family-wide claim is
not merely broad, it is broad *and* anchored on the weakest point of a single organism's evidence.
A cross-species panel is what exposes it: reviewing the family in one species would have found an
arguable annotation, while reviewing ten found a plant clade, an ecdysozoan clade and a nematode
clade that each place the enzyme on a different membrane. The pending revision in
ai4curation/ai-gene-review#8997 records that as PAINT change requests against this node rather
than as ten separate gene-level removals, which is the only fix that scales: a term placed once at
Eukaryota has to be corrected once at Eukaryota.

Note that reach alone would not have ranked this row first, or even in the top five. It is
ordinary-looking by the numbers and serious only once the seed is read. That is the honest summary
of what this measure does: it shortens the list from 2,811 to 68, and a curator does the rest.

## Running it

```bash
python projects/IBA_REVIEW/ibd_reach.py                  # the tables on this page
python projects/IBA_REVIEW/ibd_reach.py --aspect C       # the flagged compartment list
python projects/IBA_REVIEW/ibd_reach.py --candidates     # rewrite the YAML candidate list
```

Coverage follows whatever `just phylo-family` has fetched, so the counts grow as families are
added; they were computed over the 1,453 tree extracts present on 2027-01-02. Assertions whose
seeds do not resolve to leaves of the cached tree are skipped, since without a seed MRCA there is
no distance to measure, and PAINT losses are excluded because this measures gains only.
