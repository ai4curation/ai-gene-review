# FOXO6 notes

## Annotation review synthesis

Human FOXO6 is sparsely characterized compared with FOXO1, FOXO3, and FOXO4.
The strongest local evidence for the core function is therefore the combination
of the conserved FOXO forkhead DNA-binding domain in UniProt and the PTHR45767
PAINT assertion at `PANTHER:PTN002908599`. The PAINT node is ancestral, but
human FOXO6 remains inside the seeded bilaterian clade for the three conserved
FOXO transcription-factor terms: `GO:0000978`, `GO:0000981`, and `GO:0006357`.

The only seeded primary paper is PMID:23714368, whose abstract reports that
human FOXO6 induces C-myc expression and physically interacts with HNF4A in
gastric cancer cells. That is enough to refine the IntAct `GO:0005515` row to
`GO:0140297` DNA-binding transcription factor binding, and to support the
ARBA/logical transcriptional activation rows.

Several rows depend on mouse Foxo6 (`UniProtKB:Q70KY4`). The phylogenetic
extract places mouse Foxo6 as the nearest one-to-one ortholog of human FOXO6
with 93% identity over 445 aligned columns, so the mouse transfers for the
core transcription-factor activity, Pol II transcription regulation, and
nuclear/cytoplasmic localization are sound. The memory and dendritic-spine
rows likely trace to mouse hippocampal literature that was not cached in this
workspace, so I left those behavior-level transfers `UNDECIDED` rather than
accepting them from the annotation alone.

I also left the ARBA `GO:0008013` beta-catenin binding row `UNDECIDED`.
FOXO1, FOXO3, and FOXO4 have direct beta-catenin-binding annotations in this
family, but no cached FOXO6-specific evidence demonstrated that the interaction
is conserved in FOXO6.
