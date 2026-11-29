# GLI1 curation notes

`just deep-research human GLI1 --provider perplexity` was unavailable in this checkout: the
configured provider list contained only `claude_code`, and the `agentapi` executable needed for
that provider was not installed. This review therefore uses the fetched UniProt/GOA records, the
cached PTHR45718 family review, Reactome records, and primary PMID caches.

GLI1 is the vertebrate amplifying GLI activator in Hedgehog signalling. The core molecular claim is
RNA polymerase II-specific DNA-binding transcription activator activity in the nucleus, and the core
process is the terminal transcriptional effector branch of smoothened signalling.

The many cytoplasmic, ciliary-tip and ciliary-base annotations describe pathway staging compartments:
GLI1 is transported, sequestered, phosphorylated or released outside the nucleus, while its own
transcriptional activity is nuclear. Rows at the exact `cytosol` grain were left unresolved where
the local Reactome or HPA cache did not state that compartment specifically.

Bare `GO:0005515` protein-binding rows were not retained as-is. SUFU, ITCH, VHL, RPS6KB1 and ZIC1
interactions are biologically relevant but the bare term hides the functional meaning and several
other rows come from high-throughput interactome screens with no evidence in the cached paper for a
GLI1-specific molecular activity.

Several GLI1 biological-process rows from cancer or overexpression studies were kept non-core or
marked over-annotated. Keratinocyte proliferation and Wnt suppression are real GLI1 outputs, but
DNA replication, cardiomyocyte G1/S transition and prostate/liver/spermatid development overstate
what is visible in the cached evidence.
