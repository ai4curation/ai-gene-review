# MAPK10 curation notes

- 2026-11-29: `just deep-research human MAPK10 --provider perplexity` could not run because
  the checkout only exposes the `claude_code` deep-research provider and `agentapi` is not
  installed. I therefore curated this review from the cached UniProt record, GOA rows,
  PTHR24055 PAINT rows, Reactome records and the primary publication caches.
- `just paint-losses human MAPK10` reported no IRD or IKR losses on the MAPK10 lineage. The
  PTHR24055 family review is fungal-scoped, so this human split cites the cached
  `PTHR24055-paint.tsv` evidence for the conserved MAPK and JNK nodes and leaves the
  family review unchanged.
- MAPK10/JNK3 is a JNK MAP kinase, not a MAP kinase kinase. The p493F12 cloning paper
  describes a MAPK-family kinase expressed in neurons and reports that p493F12
  autophosphorylates Thr and Tyr as expected for a MAPK [source: PMID:7826642 "Molecular characterization of the 3F12 cDNA revealed it to be a member of the MAP kinase family"] [source: PMID:7826642 "p493F12 kinase autophosphorylates both threonine and tyrosine residues, as expected for a MAP kinase"], so the ProtInc `GO:0004708` row was removed.
- Direct human JNK3 substrate evidence in the cached GOA set is sparse compared with
  JNK1/JNK2, but the JNK isoform panel found JNK3 has JUN kinase activity
  [source: PMID:8654373 "The protein kinase activity of these JNK isoforms was measured using the transcription factors ATF2, Elk-1 and members of the Jun family as substrates"],
  and the clock study assayed all three JNK isoforms on BMAL1 in vitro [source: PMID:22441692 "preactivated JNK1, JNK2 or JNK3 phosphorylated glutathione S -transferase (GST)-BMAL1"]. I kept the mouse-based light-response and circadian rows as non-core
  reflections of neuron-enriched JNK3 biology rather than as core function.
- MAPK10 has human UniProt subcellular text for cytoplasm, nucleus, mitochondrion and
  lipid-anchored membrane localization. The exact cytosolic and nucleoplasmic JNK
  locations are the core signaling sites; mitochondrial and membrane rows were kept as
  non-core, isoform/location-specific annotations rather than used as core function
  locations.
