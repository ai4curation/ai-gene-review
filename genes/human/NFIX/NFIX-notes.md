# NFIX review notes

- The automated deep-research provider was unavailable in this worktree because the external client was not logged in. I therefore reviewed NFIX manually from UniProt, the seeded GOA rows, the existing NFIA review, PTHR11492 PAINT rows, and cached primary literature.
- PMID:7937100 functionally compared human NFI-X splice isoforms with NFI/CTF. The paper supports NFIX as a DNA-binding transcription factor whose isoforms can either activate an NFI-dependent enhancer or interfere with NFI-dependent transcriptional activation in a cell-type-specific way.
- PMID:19706729 independently supports NFIX as a bidirectional promoter regulator: NFIX1 enhanced CYP3A4 promoter-driven luciferase while NFIX1 and NFIX2 reduced CYP3A7 promoter-driven luciferase.
- PMID:21953450 supports the STAT3 interaction row at the biology level: it reports that NFI-X3 and STAT3 form a complex on the YKL-40 promoter and activate transcription. The other generic protein-binding rows are removed under the bare-protein-binding policy.
- UniProt's disease curation and PMID:20178747/PMID:23964093 place NFIX in paralog-defining Malan/Marshall-Smith syndrome, embryonic-to-fetal myogenesis, and neural stem-cell quiescence contexts. Those are broader developmental outputs of the same NFI transcription-factor activity rather than separate core molecular functions.
- The old TAS row to `GO:0006366` was refined to `GO:0006357`, because the evidence supports regulatory involvement in Pol II-dependent transcription rather than participation in the basal transcription reaction.
