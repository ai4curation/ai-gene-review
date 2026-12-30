# ABT1 manual review notes

## Research status

- Falcon deep research was not available in the retained Rosalind runtime for this worktree, and a Perplexity-lite fallback also failed before returning a report. I therefore reviewed the fetched UniProt record, GOA rows, PAINT node slice, the cached yeast Esf2 primary papers, and every PMID cache cited by ABT1 GOA.
- No production GO-CAM in `gocams/index.tsv` names UniProtKB:Q9ULW3 / ABT1, and PTHR12311 contains only the one ABT1/Esf2 subfamily with one human member, so a module review is not applicable.

## Core conserved biology

ABT1 belongs to the single-subfamily PTHR12311 ABT1/Esf2 family. The human UniProt record carries `PTHR12311:SF7` and InterPro records for `ABT1/ESF2_RRM`, `ABT1_C`, `ESF2-like_CC`, and the RBD superfamily.

The best experimental characterization is in budding yeast. Hoang et al. show that Esf2 is nucleolar, stably associates with the 5' ETS and U3 snoRNA within 90S preribosomes/SSU processomes, and is needed for SSU processome assembly/compaction and early A0-A2 pre-rRNA cleavages [source: PMID:15964808 "Esf2p was stably associated with the 5' external transcribed spacer (ETS) and the box C+D snoRNA U3"]. Granneman et al. then identified Esf2 as a direct Dbp8 partner that stimulates Dbp8 ATPase activity and binds pre-rRNAs [source: PMID:16772403 "We show that Esf2 can bind to pre-rRNAs"].

In the ABT1 `ABT1-phylo.yaml` slice, all six PAINT IBD rows sit at `PTN000267771`, the eukaryotic root. `GO:0003723` has seeds on both root branches (`SGD:S000005337` and `UniProtKB:Q57W53`); the nucleolus and SSU-processome/cleavage rows are yeast-seeded but still descend through a no-duplication path in a single PANTHER subfamily. I kept `GO:0034462` and `GO:0003723` as core, and kept the three early-cleavage rows as non-core consequences because Esf2/ABT1 is the assembly/RNA cofactor rather than an endonuclease.

## Transcription annotations

Oda et al. is UniProt's source for the human ABT1 cDNA and its abstract reports that mouse mABT1 is nuclear, binds TBP, and enhances basal transcription in a reconstituted system and reporter assays [source: PMID:10648625 "mABT1 significantly enhanced transcription from an adenovirus major late promoter in a reconstituted cell-free system"]. The cached paper is abstract-only, so the review requests the full text to determine which assays used hABT1 versus mABT1. I kept the transcription coactivator / Pol II process / positive-regulation rows as non-core mammalian evidence, marked the Ensembl transcription-regulator-complex transfer over-annotated, and treated `GO:0006355` as too general once the more specific positive-regulation row is retained.

## Protein-binding rows

GOA has 18 separate `GO:0005515` IPI rows for ABT1, and the review preserves them one-to-one because they differ by PMID and/or WITH/FROM partner:

- `PMID:19299493`: IGHMBP2, from a focused SMARD1/nmd modifier paper whose abstract says IGHMBP2 associates physically with ABT1.
- `PMID:25416956`: seven partners from the 2014 CCSB proteome-scale human Y2H map.
- `PMID:32296183`: eight partners from the 2020 HuRI Y2H reference map.
- `PMID:32814053`: HTT from a neurodegenerative-disease Y2H interactome screen.
- `PMID:33961781`: TSPYL2 from BioPlex AP-MS.

All 18 rows remain bare `GO:0005515` and are therefore removed by the protein-binding policy rather than because the interactions are contradicted.
