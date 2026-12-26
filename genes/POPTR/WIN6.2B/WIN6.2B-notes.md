# WIN6.2B notes

Re-review, December 2026 (second look; the earlier review had no history record).

## The gene model problem

The substantive finding of this re-review. P29031's sequence comes from the CDS filed for
*gwin6.2b* in the genomic clone X59995, `join(507..963,1136..1187,1465..1867)`, which
translates exactly to the 303-residue entry. The second of those introns, 1188..1464,
**begins TA** — not the GT of a spliceosomal intron, nor the AT of the rare U12 class.
Extending exon 2 to the next GT donor, at 1286, gives a 336-residue protein that is
335/336 identical to A0A2K1Z7S7 (POPTR_009G142000), the full-length model at the
corresponding locus of the reference genome, and restores the second conserved catalytic
glutamate and the substrate-binding serine that the entry lacks.

Recorded in the review as a `SUSPECTED` `TRUNCATED_GENE_MODEL`, not CONFIRMED: no cDNA
for this gene was examined, and sequence alone cannot exclude a non-canonical intron.
Everything is reproducible from `WIN6.2B-bioinformatics/` (the ENA record is committed
there, and `analyze.py` asserts the filed translation residue by residue before
re-splicing).

The consequence for curation is narrow but important: the activity annotations are about
the gene product and stay as they are, but **no residue-level claim about this protein
may be read off P29031's sequence**. Read naively, the entry looks like a GH19 protein
missing its second catalytic glutamate — exactly the pattern that elsewhere in this family
marks a genuine pseudoenzyme (At2g43600). It is not one.

## What else the second look changed

- GOA has gained two IBA rows (`GO:0004568`, `GO:0050832`); the ARBA `GO:0050832` row is
  gone, so it is kept as a retired row with its review.
- `GO:0008061` chitin binding: KEEP_AS_NON_CORE → ACCEPT, for consistency with the other
  three reviews in this batch. Substrate engagement by a dedicated hevein domain is part
  of how a chitinase works on insoluble chitin, not a peripheral property.
- `GO:0016998`: ACCEPT → KEEP_AS_NON_CORE, same consistency argument from the other side.
- `GO:0005975`: kept at KEEP_AS_NON_CORE, with a corrected reason. GO does not place
  chitin catabolism under carbohydrate metabolic process, so the row is not redundant with
  the chitin term as the old reason claimed; but it is still true of the chemistry, and
  `GO:0000272`, which GO does place under it, is kept elsewhere in this batch, so faulting
  it as an over-annotation (as a draft of this re-review did) would be incoherent.
- `GO:0004568`: MODIFY to endochitinase activity dropped on both the InterPro and the new
  IBA row. InterPro2GO maps both GH19 signatures to `GO:0004568`, and the PAINT node's term
  stops there too, so the deeper term would rest on the EC line, which has its own accepted
  row.
- The quotes taken from `WIN6.2B-deep-research-openai.md` were replaced. That file is a
  short curation-advice note with no primary data about this protein; it is retained
  verbatim, and its nature is recorded in its `reference_review`.

## Open

Whether the tandem chromosome-9 *win6* genes are redundant copies or differently
regulated paralogs is unknown, and so is which of them the wound response actually uses.
No poplar WIN protein has been purified, assayed or localised; the localisation signals
conflict in the same way as for WIN8 (acidic charge versus a C-terminal extension of the
tobacco vacuolar-sorting kind).
