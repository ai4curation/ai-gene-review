# PAX5 review notes

## Deep research attempts

- 2026-12-01: Online deep-research generation was unavailable in this worktree: Perplexity was not exposed by the local `deep-research-client`, and the only advertised provider, Claude Code, failed because that provider was not logged in.

## Curation notes

- 2026-12-01: PAX5 was reviewed as the B-lineage member of the unreviewed PTHR45636 split with PAX2 and PAX8.
- `just paint-losses human PAX5` reported no IRD or IKR losses along the PAX5 lineage.
- The review kept the conserved paired-domain DNA binding, RNA polymerase II transcription-factor and B-cell differentiation functions, then removed all bare `GO:0005515` IPI rows under the protein-binding policy while preserving one entry for every PPI row from PMID:32296183.
- The PAX-family `nervous system development` IBA was retained as non-core because the PAX2/5/8 PAINT node includes mouse Pax5 as an experimental seed, while `sensory organ development` was marked `MARK_AS_OVER_ANNOTATED` because the same node lacks a Pax5 seed for that term.
