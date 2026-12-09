# IXOSC B7PXE3 / spas notes

- `just fetch-gene IXOSC B7PXE3` created the reviewed UniProtKB/Swiss-Prot
  entry, the GOA snapshot, and the seeded review for the Ixodes scapularis
  Spastin ortholog.
- `just deep-research-openai IXOSC B7PXE3 --fallback perplexity-lite` could not
  run because the OpenAI provider was unavailable and the fallback Perplexity
  provider was also unavailable in this runtime. The review therefore uses a
  manual synthesis of the reviewed UniProt record, PANTHER family data, the GOA
  rows, PAINT annotations, and the generated PANTHER tree extract.
- The B7PXE3 UniProt record has no Spastin-specific Ixodes literature PMIDs.
  Its functional statements are HAMAP MF_03021 homology inferences; the
  strongest tick-facing evidence is the Spastin-specific PANTHER subfamily
  assignment plus PAINT placement of microtubule severing ATPase activity on
  PTN000553602 without PAINT losses on the B7PXE3 lineage.
- The core molecular function is ATP-dependent microtubule severing. ATP
  binding and hexamerization are true mechanistic properties, while generic ATP
  hydrolysis is less informative than GO:0008568 microtubule severing ATPase
  activity.
- Membrane, centrosome, spindle, and microtubule-cytoskeleton annotations are
  defensible as localizations of Spastin-family proteins, but the exact
  membrane and mitotic contexts are not directly established in I. scapularis.
- GO:0021955 central nervous system neuron axonogenesis is a PAINT
  over-propagation candidate: PTN000553604 is a Bilateria Spastin node, but the
  IBD is seeded only by zebrafish Spastin from the deuterostome branch; the tick
  member is on the protostome branch. Ortholog neuronal phenotypes would
  establish necessity or downstream consequence rather than direct
  axonogenesis work by the Spastin hexamer, and this tick review found no
  target-specific evidence for a CNS neuron axonogenesis context.
- GO:0007626 locomotory behavior, GO:0045773 positive regulation of axon
  extension, GO:0048468 cell development, and GO:0048513 animal organ
  development are retained as over-annotation calls rather than as core
  functions because they represent organismal or developmental consequences
  inferred from other animals rather than direct work done by tick Spastin.
