# GLIS3 curation notes

`just deep-research human GLIS3 --provider perplexity` was unavailable; the checkout only had the
`claude_code` provider and no `agentapi` executable. The review therefore uses the fetched
UniProt/GOA records, the GLI/GLIS PANTHER family review, and the primary PMID caches.

GLIS3 is a GLIS zinc-finger transcription factor, not a Hedgehog effector. The core function is
sequence-specific recognition of regulatory DNA in the nucleus with context-dependent activation
and repression of RNA polymerase II transcription: the original GLIS3 paper states that GLIS3
can function as both a repressor and activator [source: PMID:14500813 "GLIS3 can function as a repressor and activator of transcription"].

The two GLIS3 papers in the GOA rows separate the evidence cleanly: PMID:14500813 establishes the
new GLIS3 protein and its repressor/activator outputs, while PMID:18263616 maps nuclear
localization, zinc-finger-dependent DNA binding, and the C-terminal activation domain in greater
detail [source: PMID:18263616 "We show that Glis3 functions as a potent inducer of (Glis-BS)-dependent transcription"]. The older abstract is enough for the signed
activation/repression rows but not for more specific developmental annotations, none of which were
present in GOA for this split.
