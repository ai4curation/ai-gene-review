# BFD1 notes

- `just deep-research-falcon TOXGM BFD1 --fallback perplexity-lite` failed
  because the checkout only exposed the `claude_code` deep-research provider;
  these notes therefore record a manual literature review rather than a
  provider-authored `BFD1-deep-research-*.md` file.
- `just fetch-gene TOXGM BFD1` seeded 10 GOA rows: four direct UniProtKB rows
  from Waldman et al. 2020, four TreeGrafter/inter-ontology transcription rows,
  and one duplicate nucleus IEA from UniProtKB-SubCell plus TreeGrafter.
- Waldman et al. named and characterized BFD1 as a Myb-like transcription
  factor required for bradyzoite differentiation in culture and in mice, and
  sufficient to drive differentiation when conditionally expressed
  [source: PMID:31955846 "Through Cas9-mediated screening and single-cell profiling, we identify a Myb-like transcription factor (BFD1) necessary for differentiation in cell culture and in mice."].
- The same paper showed the core molecular mechanism: BFD1 has tandem
  SANT/Myb-like DNA-binding domains, complements a BFD1 knockout only when the
  Myb domains are intact, accumulates in the nucleus under alkaline stress, and
  binds promoters of stage-specific genes
  [source: PMID:31955846 "Consistent with its function as a transcription factor, BFD1 binds the promoters of many stage-specific genes and represents a counterpoint to the ApiAP2 factors that dominate our current view of parasite gene regulation."].
- Waldman et al. also corrected the TGME49_200385 model now represented by the
  UniProt BFD1 entry: cDNA sequencing changed the predicted frame after ToxoDB
  v42 exon 5, yielding a 2,415 aa protein with two tandem SANT/Myb-like domains
  [source: PMID:31955846 "Updated gene model and protein sequence of TGME49_200385. Sequencing of cDNA confirmed changes to the gene model after the 5th exon annotated on ToxoDB v. 42, which change the reading frame of the latter third of the protein."].
- Licon et al. 2023 identified BFD2 as a downstream BFD1 target and an upstream
  translational activator of BFD1, defining a positive-feedback loop rather than
  a second core molecular activity for BFD1
  [source: PMID:37081202 "The reciprocal effects on BFD2 transcription and BFD1 translation outline a positive feedback loop that enforces the chronic-stage gene-expression programme."].
- Dey et al. 2024 refined the translational half of that circuit, showing that
  the BFD1 5'-leader confers stress-induced preferential translation and that
  BFD2/ROCY1 is required for cap-independent translation through binding the
  BFD1 5'-leader [source: PMID:39542243 "we determined that a trans-acting RNA-binding protein called BFD2/ROCY1 is necessary for the cap-independent translation of BFD1 through its binding to the 5'-leader."].
- `just paint-losses TOXGM BFD1` reported that S8GIB3 is not a leaf in the
  local PTHR45614 tree, with no IRD or IKR loss to check. The local
  `PTHR45614-paint.tsv` table does carry nuclear, cis-regulatory DNA-binding,
  RNA polymerase II-specific transcription-factor activity and transcriptional
  regulation IBD rows on the broad Myb node `PTN002240331`, so the missing
  TOXGM IBA rows are a PAINT/TreeGrafter terminal coverage question rather than
  evidence against the current TreeGrafter calls.
