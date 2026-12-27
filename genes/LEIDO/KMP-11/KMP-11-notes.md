# KMP-11 - Leishmania donovani - curation notes

## Scope

- UniProt Q36736 is the reviewed KM11_LEIDO entry for L. donovani KMP-11.
- `just fetch-gene LEIDO KMP-11` seeded five GOA rows: one UniProtKB-SubCell
  cytoskeleton row, two InterPro2GO host-process rows, and two UniProt ISS rows
  transferred from T. cruzi KMP-11/Q9U6Z1.
- `just deep-research-falcon LEIDO KMP-11 --fallback perplexity-lite` could not
  run on 2026-12-07 because only the `claude_code` provider was configured in
  this runtime. The manual fallback is in `KMP-11-deep-research-manual.md`.

## Evidence

- PMID:7826346 is abstract-only in the local cache. It directly identifies
  L. donovani KMP-11 as an abundant cell-surface membrane protein present in
  promastigotes and amastigotes.
- PMID:7826347 is abstract-only locally, despite a PMC link. Its abstract
  reports the translated L. donovani KMP-11 sequence, predicts a strongly
  amphipathic helix-loop-helix protein, and verifies lipid-bilayer association
  by liposome carboxyfluorescein release.
- PMID:7927770 is abstract-only locally. It shows that purified KMP-11
  stimulates primed host T cells only when KMP-11-pulsed or L. donovani-infected
  macrophages are available for antigen presentation.
- PMID:39482488 is cached with full text. It reports KMP-11 at the L. donovani
  surface, KMP-11 oligomers bridging L. donovani and macrophage membranes,
  macrophage-membrane cholesterol quenching and fluidity changes, and impaired
  macrophage attachment and invasion by KMP-11 knockout parasites.
- PMID:10668791 is the abstract-only T. cruzi donor evidence behind the
  UniProt ISS rows. It verifies T. cruzi KMP-11 cytoskeletal localization, but
  not cytoskeleton organization as a biological process.

## Annotation decisions

- Keep the `GO:0005856` cytoskeleton and `GO:0015630` microtubule cytoskeleton
  rows as non-core because a cytoskeletal location is curated for Q36736 and
  supported in the T. cruzi donor, but direct L. donovani work emphasizes the
  parasite surface membrane.
- Leave `GO:0007010` cytoskeleton organization undecided. The T. cruzi donor
  evidence supports localization, and the process claim remains unverified.
- Remove the InterPro2GO `GO:0006952` defense response and `GO:0008284`
  positive regulation of cell population proliferation rows. Antigen
  presentation of a parasite protein to primed host T cells is not execution of
  a defense response or proliferation program by KMP-11.
- Add `GO:0005886` plasma membrane from the direct promastigote
  cell-surface-membrane evidence.
- Add `GO:0046718` symbiont entry into host cell from the 2024 KMP-11 knockout
  and complementation study.

## PANTHER

- Q36736 has Pfam PF03037, InterPro IPR004132, and Gene3D Apolipoprotein
  cross-references, but no PANTHER entry. No candidate PAINT request is
  recorded because there is no current PANTHER family or PTN node to correct.
