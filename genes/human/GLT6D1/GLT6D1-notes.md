# GLT6D1 review notes

Reviewed as the orphan human SF27 member of PTHR10462.

- `just fetch-gene human GLT6D1` seeded 6 GOA rows, all electronic or PAINT
  inferences.
- UniProt only supports a putative GT6-family single-pass membrane protein,
  records that the common 276-residue product stops at a polymorphic stop codon
  that is rarely read through to a longer protein, and warns that the displayed
  short product could be pseudogene-derived.
- The projected substrate-binding span is AAN at positions 173..175, whereas
  the matching ABO GT-A metal-coordinating motif is DVD; the common short
  product therefore lacks both aspartates of the donor-binding DXD span.
- PMID:19218399 analyses GT6m7 among the human GT6 pseudogene sequences, and
  UniProt cites that paper for the GLT6D1 pseudogene caution; PMID:19897590
  supports transcript expression in gingiva, leukocytes and testis but does
  not identify a retained catalytic reaction.
- No human donor, acceptor, glycan product or Golgi localization evidence was
  found in the seeded local record or in these two papers. The root
  glycosyltransferase IBA should be pruned at the GLT6D1 leaf because of the
  DXD-to-AAN loss, the InterPro2GO catalytic rows are marked
  `MARK_AS_OVER_ANNOTATED`, the Golgi row is retained as non-core based on a
  broader set of three PAINT seeds with a qualifier-scope source defect, and
  the root vesicle IBA is marked over-annotated because its sole seed is rat
  A3galt2.
- The generic `GO:0016020` membrane row is retained because the sequence has a
  predicted transmembrane anchor and no more precise compartment is established.

No production GO-CAM in `gocams/index.tsv` names `Q7Z4J2`, and the reviewed
evidence does not justify a GLT6D1-specific module.
