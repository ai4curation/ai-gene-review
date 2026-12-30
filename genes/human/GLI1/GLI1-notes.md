# GLI1 curation notes

`just deep-research human GLI1 --provider perplexity` was unavailable in this checkout: the
configured provider list contained only `claude_code`, and the `agentapi` executable needed for
that provider was not installed. This review therefore uses the fetched UniProt/GOA records, the
cached PTHR45718 family review, Reactome records, and primary PMID caches.

GLI1 is the vertebrate amplifying GLI activator in Hedgehog signalling. SUFUH can inhibit
transcriptional activation by GLI-1 [source: PMID:10559945 "Functionally, SUFUH inhibits transcriptional activation by GLI-1"], and GLI1 binds DNA in a sequence-specific fashion
[source: PMID:2105456 "the GLI gene product has a predominantly nuclear localization and binds DNA in a sequence-specific fashion"]. The core molecular claim is RNA polymerase II-specific
DNA-binding transcription activator activity in the nucleus, and the core process is the terminal
transcriptional effector branch of smoothened signalling.

The many cytoplasmic, ciliary-tip and ciliary-base annotations describe pathway staging compartments:
GLI1 can be sequestered by SUFU in the cytoplasm [source: Reactome:R-HSA-5610723 "sequester the full-length protein in the cytoplasm in the absence of Hh signal"] and moved through the primary
cilium during Hedgehog signalling [source: Reactome:R-HSA-5635860 "Activation of the Hh pathway causes the GLI:SUFU complex to concentrate in the primary cilium"], while its own transcriptional activity
is nuclear.

Bare `GO:0005515` protein-binding rows were not retained as-is. SUFU, ITCH, VHL, RPS6KB1 and ZIC1
interactions are biologically relevant, as with the NUMB:ITCH complex that recruits GLI1 for ITCH
ubiquitination [source: Reactome:R-HSA-5635861 "GLI1 is recruited to the NUMB:ITCH complex through a direct interaction with both proteins"], but the bare term hides the functional meaning and several
other rows come from high-throughput interactome screens with no evidence in the cached paper for a
GLI1-specific molecular activity.

Several GLI1 biological-process rows from cancer or overexpression studies were kept non-core or
marked over-annotated. Keratinocyte proliferation and Wnt suppression are real GLI1 outputs
[source: PMID:17035233 "Gli1 is involved in transcriptional regulation of sFRP-1"], but DNA replication
and cardiomyocyte G1/S transition overstate what is visible in the cached evidence.
