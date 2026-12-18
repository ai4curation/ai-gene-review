# ING1 review notes

Reviewed ING1 as the ING1/ING2-side PHD-finger chromatin reader in PTHR10333.
The core retained call is nuclear H3K4me3 reader activity in a Sin3-type HDAC
complex, coupled to chromatin organization and transcriptional control.

Falcon/perplexity deep research was unavailable in this checkout because only
the claude_code provider was installed, so this review was built manually from
the cached UniProt, GOA, PMID, Reactome and PAINT records plus the generated
PTHR10333 phylogenetic slices.

Key curation decisions:

- Bare `GO:0005515` protein binding was removed per the repository protein
  binding policy.
- PANTHER root rows for nucleus, chromatin organization and H3K4me3 reader
  activity were accepted; the root PAINT placement is broad but matches the
  conserved PHD-finger ING chromatin-reader role.
- Sin3-type complex and positive regulation of DNA-templated transcription were
  accepted on the ING1/ING2 branch.
- ComplexPortal projections that derive from SAP30 or FAM60A rather than ING1
  evidence were marked as over-annotated.
