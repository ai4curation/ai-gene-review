# GLT6D1 review notes

Reviewed as the orphan human SF27 member of PTHR10462.

- `just fetch-gene human GLT6D1` seeded 6 GOA rows, all electronic or PAINT
  inferences.
- UniProt only supports a putative GT6-family single-pass membrane protein,
  records that the common 276-residue product stops at a polymorphic stop codon
  that is rarely read through to a longer protein, and warns that the displayed
  short product could be pseudogene-derived.
- No human donor, acceptor, glycan product or Golgi localization evidence was
  found in the seeded local record, so the glycosyltransferase, carbohydrate
  process, Golgi and vesicle rows are left `UNDECIDED`.
- The generic `GO:0016020` membrane row is retained because the sequence has a
  predicted transmembrane anchor and no more precise compartment is established.

No production GO-CAM in `gocams/index.tsv` names `Q7Z4J2`, and the reviewed
evidence does not justify a GLT6D1-specific module.
