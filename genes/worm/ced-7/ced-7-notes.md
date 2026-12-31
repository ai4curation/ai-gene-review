# ced-7 notes

## Deep research status (2026-10-05)

No provider deep-research file exists for this gene. Providers were unavailable in this environment (see the ced-1 and ced-6 notes). The synthesis below was made by hand from cached publications, with inline quotes.

## Identity

- UniProtKB:P34358, ABCA-family ABC transporter, the orthologue of ABCA1 [source: PMID:17205124 "MEGF10 function can be modulated by the ATP binding cassette transporter ABCA1, ortholog to CED-7"].
- PANTHER PTHR19229:SF271 (ABC TRANSPORTER CED-7). UniProt and PANTHER's own classification agree.
- Plasma membrane, broad embryonic expression [source: PMID:9635425 "the CED-7 protein has sequence similarity to ABC transporters, is broadly expressed during embryogenesis, and is localized to the plasma membrane"].

## Function

- Acts in both cells [source: PMID:9635425 "Mosaic analysis revealed that ced-7 functions in both dying cells and engulfing cells during the engulfment process"].
- Needed for CED-1 clustering [source: PMID:11163239 "CED-1 failed to cluster around cell corpses in mutants defective in the engulfment gene ced-7"].
- Needed for actin reorganization [source: PMID:15744306 "CED-1, CED-6 and CED-7 are required for actin reorganization around the apoptotic cell corpse"].
- PS efflux and vesicles [source: PMID:22727702 "CED-7 and TTR-52 may promote the efflux of PS from apoptotic cells through the generation of extracellular PS vesicles"].
- Phagocyte PS exposure [source: PMID:22727702 "Phagocytic cells also express exPS, which is dependent on the activity of CED-7, TTR-52, and TTR-52-interacting phagocyte receptor CED-1"].
- The transported substrate has not been established biochemically.

## Over-annotation patterns (same as ced-1, ced-6)

- Wnt-paper IGIs (spindle, left/right, DTC) are marked over-annotated.
- The CED-8 and CSP-1 papers use ced-7 as a clearance-defective background [source: PMID:23505386 "we used mutations (e.g., ced-1(e1735), ced-6(n2095) or ced-7(n1996)) that cause defects in cell-corpse engulfment and result in the persistence of many embryonic cell corpses into larval stages"].
- `GO:0005319` lipid carrier activity (IBA, PTN000442469): the bind-and-deliver definition fits soluble lipid-transfer proteins, not ABC transporters. It is marked over-annotated with a TERM_SCOPING_PROBLEM propagation review; node placement is not disputed.

Round 6 of projects/INVOLVED_IN_PRECOMPOSITION.md (2026-11-10): the two GO:1902742 MODIFY replacements and the three GOA GO:1904747 rows (previously KEEP_AS_NON_CORE, now MODIFY) now use GO:0043065 positive regulation of apoptotic process instead of the precomposed GO:1904747 positive regulation of apoptotic process involved in development, with `decomposed_into.context_dropped`. The sign correction (the gene promotes death from the engulfing cell rather than taking part in the dying cell's program) is unchanged; only the developmental context is dropped. Earlier mentions of GO:1904747 above are superseded.

Round 7 of projects/INVOLVED_IN_PRECOMPOSITION.md (2026-11-18) supersedes the round-6 paragraph above: a MODIFY's replacement must be a claim the review would accept, and this gene's pro-death role is non-core. The three GOA GO:1904747 rows are KEEP_AS_NON_CORE again, and the two GO:1902742 rows are MARK_AS_OVER_ANNOTATED, with no replacement. The sign correction (regulation from the engulfing cell, not participation) is unchanged.
