# GLIS1 curation notes

`just deep-research human GLIS1 --provider perplexity` was unavailable for the same reason as GLI1:
only `claude_code` was configured and `agentapi` was missing. This review was built from the fetched
UniProt/GOA records, PTHR45718 family review, and cached PMID records.

GLIS1 shares the GLI-type zinc-finger DNA-binding architecture but is not a Hedgehog effector:
the GLIS3 zinc-finger domain paper notes that GLIS1 and GLIS3 have 93% sequence identity across
their zinc-finger domains [PMID:14500813, "exhibit 93% identity with those of GLIS1"]. Its review
keeps the inherited RNA polymerase II DNA-binding transcription-factor rows and the
orthology-supported positive/negative RNA polymerase II transcription rows, while leaving Hedgehog
biology out of the core function.

The GLIS1 `GO:0001228` row was left unresolved. The incoming row cites the GLIS3 domain-analysis
paper, which supports GLIS-family DNA binding but not a signed human GLIS1 transcription-activation
claim on its own. PMID:21654807 shows that Glis1 promotes reprogramming pathways [PMID:21654807,
"DNA microarray analyses show that Glis1 promotes multiple pro-reprogramming pathways"], but that
does not directly assay a GLIS1-bound Pol II regulatory site.

Two HPA cellular-component rows were left undecided because the exact `nucleoplasm` and
`nuclear body` claims are not visible in the local HPA source behind `GO_REF:0000052`; UniProt only
supports the broader nucleus location by similarity to mouse.
